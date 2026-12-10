# Real Julia run of get_new_entries (copy with ONLY the line-118 first(result,nothing) call replaced).
using KEVIntegrator, JSON3, SQLite
const K = KEVIntegrator
load(f) = [K.KEVEntry(Dict{String,Any}(String(k) => v for (k, v) in d)) for d in JSON3.read(read(f, String)).vulnerabilities]
today = load(ARGS[1]); yday = load(ARGS[2]); dbp = ARGS[3]
isfile(dbp) && rm(dbp)
db = SQLite.DB(dbp)
SQLite.DBInterface.execute(db, "CREATE TABLE kev_state (key TEXT PRIMARY KEY, value TEXT)")
stored = sort(yday, by = e -> e.date_added)[end].cve_id
SQLite.DBInterface.execute(db, "INSERT INTO kev_state VALUES ('last_seen_cve', ?)", [stored])
truly_new = sort(collect(setdiff(Set(e.cve_id for e in today), Set(e.cve_id for e in yday))))
println("real new entries 12-08 -> 12-09: ", truly_new)
println("stored last_seen_cve before the run: ", stored)
got = Set(e.cve_id for e in K.get_new_entries(today, dbp))
println("run 1 on the 12-09 catalog: reported ", length(got), " as new")
println("  real new ones reported: ", [c for c in truly_new if c in got])
println("  real new ones missed:   ", [c for c in truly_new if !(c in got)])
println("  old entries reported as new: ", count(c -> !(c in truly_new), got))
got2 = K.get_new_entries(today, dbp)
println("run 2 on the SAME catalog: reported ", length(got2), " as new (0 expected)")
