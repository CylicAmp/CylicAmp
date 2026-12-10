"""Shared harness for driving security/api against a private PostgreSQL 16.

The repo is read-only; nothing here edits it.  Two harness workarounds are
needed before the package can be imported at all (both are findings):
  1. SQLAlchemy 2.1 maps postgresql:// to psycopg (v3); requirements.txt
     installs psycopg2 only, and auth_postgres rejects postgresql+psycopg2://.
     -> PYTHONPATH carries a psycopg3 install (extra_psycopg3).
  2. models.py declares each indexed column twice (Column(index=True) plus an
     explicit Index with the same default name), so Base.metadata.create_all at
     import fails on a fresh database with DuplicateTable.
     -> precreate_schema() builds the tables from a standalone copy of
        models.py with the duplicate explicit Index objects dropped; the
        module's own create_all then sees the tables and skips them.
"""
import os
import sys
import importlib.util

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
REPO = "/home/user/CylicAmp"
DBNAME = os.environ.get("SECAPI_DB", "secapi")
DB_URL = f"postgresql://tester@127.0.0.1:55432/{DBNAME}"

os.environ.setdefault("DATABASE_URL", DB_URL)
os.environ.setdefault("JWT_SECRET", "local-test-only-local-test-only-0123456789")
os.environ["PYTHONDONTWRITEBYTECODE"] = "1"
sys.dont_write_bytecode = True
for p in (os.path.join(ROOT, "extra_psycopg3"), REPO):
    if p not in sys.path:
        sys.path.insert(0, p)

import warnings
warnings.filterwarnings("ignore")

from sqlalchemy import create_engine, text


def reset_db():
    eng = create_engine(os.environ["DATABASE_URL"])
    with eng.begin() as c:
        c.execute(text("DROP SCHEMA public CASCADE"))
        c.execute(text("CREATE SCHEMA public"))
    eng.dispose()


def precreate_schema():
    spec = importlib.util.spec_from_file_location(
        "models_standalone", os.path.join(REPO, "security/api/models.py"))
    m = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(m)
    for t in m.Base.metadata.tables.values():
        names = {}
        for ix in list(t.indexes):
            names.setdefault(ix.name, []).append(ix)
        for name, ixs in names.items():
            if len(ixs) > 1:
                keep = next((i for i in ixs if i.unique), ixs[0])
                for ix in ixs:
                    if ix is not keep:
                        t.indexes.discard(ix)
    eng = create_engine(os.environ["DATABASE_URL"])
    m.Base.metadata.create_all(eng)
    eng.dispose()


def load(fresh=True):
    if fresh:
        reset_db()
        precreate_schema()
    import security.api as api
    from security.api import auth_postgres, routes, models, proof_of_work, proof_of_work_client
    return api, auth_postgres, routes, models, proof_of_work, proof_of_work_client


def make_app(api):
    from fastapi import FastAPI
    app = FastAPI()
    app.include_router(api.auth_router)
    app.include_router(api.pow_router)
    return app


def add_user(ap, models, username, password, roles=(), disabled=False):
    db = ap.SessionLocal()
    try:
        u = models.User(username=username, hashed_password=ap.get_password_hash(password),
                        disabled=disabled)
        db.add(u)
        db.flush()
        for r in roles:
            role = db.query(models.Role).filter_by(name=r).first()
            if role is None:
                role = models.Role(name=r)
                db.add(role)
                db.flush()
            db.add(models.UserRole(user_id=u.id, role_id=role.id))
        db.commit()
        return u.id
    finally:
        db.close()


RESULTS = []


def check(name, cond, detail=""):
    RESULTS.append((name, bool(cond), detail))
    print(f"[{'PASS' if cond else 'FAIL'}] {name}" + (f" :: {detail}" if detail else ""))
    return bool(cond)
