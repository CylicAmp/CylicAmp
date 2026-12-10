"""Independent re-check harness for security/api (second reviewer).

Postgres 16 private cluster on 127.0.0.1:55433, user tester (trust auth).
Each script gets a FRESH UTF8 database named by SECAPI_DB.
Because the package cannot import against a fresh DB (duplicate index names,
finding F01) the schema is pre-created from models.py with the duplicate
non-unique explicit Index objects removed; the package's own create_all then
skips existing tables.  SQLAlchemy 2.1.10 maps postgresql:// to psycopg3, so
a private psycopg3 install (recheck/pg3) is put on sys.path (finding F14).
"""
import os, sys, importlib.util, warnings
warnings.filterwarnings("ignore")
HERE = os.path.dirname(os.path.abspath(__file__))
REPO = "/home/user/CylicAmp"
DB = os.environ.get("SECAPI_DB", "rc_default")
os.environ.setdefault("DATABASE_URL", f"postgresql://tester@127.0.0.1:55433/{DB}")
os.environ.setdefault("JWT_SECRET", "local-test-only-local-test-only-ABCDEFGH")
sys.dont_write_bytecode = True
for p in (os.path.join(HERE, "pg3"), REPO):
    if p not in sys.path:
        sys.path.insert(0, p)

from sqlalchemy import create_engine, text


def fresh_db():
    eng = create_engine("postgresql+psycopg2://tester@127.0.0.1:55433/postgres", isolation_level="AUTOCOMMIT")
    with eng.connect() as c:
        c.execute(text(f'DROP DATABASE IF EXISTS "{DB}" WITH (FORCE)'))
        c.execute(text(f"CREATE DATABASE \"{DB}\" ENCODING 'UTF8' TEMPLATE template0"))
    eng.dispose()
    spec = importlib.util.spec_from_file_location("models_copy", os.path.join(REPO, "security/api/models.py"))
    m = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(m)
    for t in m.Base.metadata.tables.values():
        seen = {}
        for ix in list(t.indexes):
            seen.setdefault(ix.name, []).append(ix)
        for name, ixs in seen.items():
            if len(ixs) > 1:
                keep = [i for i in ixs if i.unique] or ixs[:1]
                for ix in ixs:
                    if ix is not keep[0]:
                        t.indexes.discard(ix)
    eng = create_engine(os.environ["DATABASE_URL"])
    m.Base.metadata.create_all(eng)
    eng.dispose()


def load():
    fresh_db()
    import security.api as api
    from security.api import auth_postgres as ap, models, routes, proof_of_work as pw, proof_of_work_client as pc
    return api, ap, models, routes, pw, pc


def app_for(api):
    from fastapi import FastAPI
    a = FastAPI()
    a.include_router(api.auth_router)
    a.include_router(api.pow_router)
    return a


def add_user(ap, models, name, pw, roles=(), disabled=False):
    db = ap.SessionLocal()
    try:
        u = models.User(username=name, hashed_password=ap.get_password_hash(pw), disabled=disabled)
        db.add(u); db.flush()
        for r in roles:
            role = db.query(models.Role).filter_by(name=r).first()
            if role is None:
                role = models.Role(name=r); db.add(role); db.flush()
            db.add(models.UserRole(user_id=u.id, role_id=role.id))
        db.commit()
        return u.id
    finally:
        db.close()
