using KEVIntegrator, JSON3, SQLite
const DBInterface = SQLite.DBInterface
load(p) = [KEVEntry(Dict{String,Any}(String(k) => v for (k, v) in pairs(d))) for d in JSON3.read(read(p)).vulnerabilities]
old = load(ARGS[1]); cur = load(ARGS[2]); dbp = ARGS[3]
isfile(dbp) && rm(dbp)
db = SQLite.DB(dbp); DBInterface.execute(db, "CREATE TABLE kev_state (key TEXT PRIMARY KEY, value TEXT)")
DBInterface.execute(db, "INSERT INTO kev_state VALUES ('last_seen_cve','CVE-0000-0000')")
getstate() = (rows = [r.value for r in DBInterface.execute(db, "SELECT value FROM kev_state WHERE key='last_seen_cve'")]; isempty(rows) ? nothing : rows[1])
r0 = get_new_entries(old, dbp)
println("run 0 (older catalog, seeded CVE-0000-0000): reported ", length(r0), " of ", length(old), "; stored last_seen = ", getstate())
truth = setdiff(Set(e.cve_id for e in cur), Set(e.cve_id for e in old))
println("true new entries in current catalog: ", sort(collect(truth)))
r1 = get_new_entries(cur, dbp); ids1 = Set(e.cve_id for e in r1)
println("run 1 (current catalog): reported ", length(r1), "; missed ", sort(collect(setdiff(truth, ids1))), "; old entries reported as new: ", length(setdiff(ids1, truth)), "; stored last_seen = ", getstate())
r2 = get_new_entries(cur, dbp)
println("run 2 (same catalog again): reported ", length(r2), " (0 expected); stored last_seen = ", getstate())
println("string order check: \"CVE-2026-131530\" > \"CVE-2026-9999\" is ", "CVE-2026-131530" > "CVE-2026-9999")
