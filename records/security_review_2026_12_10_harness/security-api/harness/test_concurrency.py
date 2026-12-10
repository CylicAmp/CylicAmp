"""Concurrent refresh-token rotation on PostgreSQL: N threads present the same
refresh token at once, each with its own Session (as N workers would)."""
import threading
from collections import Counter
import common
from fastapi import HTTPException

api, ap, routes, models, pow_, powc = common.load()
uid = common.add_user(ap, models, "racer", "racer-pw")

N, TRIALS = 16, 10
tally = Counter()
winners_per_trial = []
for trial in range(TRIALS):
    db = ap.SessionLocal()
    tok, jti, fam = ap.create_refresh_token(uid, "racer", [], db=db)
    db.close()
    bar = threading.Barrier(N)
    out = []
    lock = threading.Lock()

    def worker():
        s = ap.SessionLocal()
        bar.wait()
        try:
            a, r, f = ap.rotate_refresh_token(tok, uid, s)
            res = ("ok", r)
        except HTTPException as e:
            res = ("401", e.detail)
        except Exception as e:
            res = ("err", f"{type(e).__name__}: {e}")
        finally:
            s.close()
        with lock:
            out.append(res)

    ts = [threading.Thread(target=worker) for _ in range(N)]
    [t.start() for t in ts]
    [t.join() for t in ts]
    wins = [x for x in out if x[0] == "ok"]
    winners_per_trial.append(len(wins))
    for k, d in out:
        tally[(k, d if k != "ok" else "rotated")] += 1
    # is the winner's new token usable after the race?
    if wins:
        s = ap.SessionLocal()
        try:
            ap.rotate_refresh_token(wins[0][1], uid, s)
            tally[("winner-token-after-race", "usable")] += 1
        except HTTPException as e:
            tally[("winner-token-after-race", e.detail)] += 1
        s.close()

print("winners per trial:", winners_per_trial)
for k, v in sorted(tally.items()):
    print(f"  {v:4d}  {k}")
common.check("exactly one rotation succeeds per race", all(w == 1 for w in winners_per_trial), winners_per_trial)
