# Runs the repo's KEVIntegrator.jl (copy; only the SQLite UUID in Project.toml corrected) locally.
using KEVIntegrator, JSON3, SQLite, Dates
const DBInterface = SQLite.DBInterface
const K = KEVIntegrator
sample = ARGS[1]; realfeed = ARGS[2]; tmp = ARGS[3]

println("== 1. line 77 expression on a CISA-shaped JSON3 document")
data = JSON3.read(read(sample, String))
println("typeof(first(data.vulnerabilities)) = ", typeof(first(data.vulnerabilities)), "  <: Dict? ", first(data.vulnerabilities) isa Dict)
try
    entries = [K.KEVEntry(d) for d in data.vulnerabilities]
    println("parsed ", length(entries))
catch e
    println("ERROR: ", sprint(showerror, e)[1:min(end, 200)])
end

println("== 2. same entries converted to Dict{String,Any} first (control)")
dicts = [Dict{String,Any}(String(k) => v for (k, v) in d) for d in data.vulnerabilities]
entries = [K.KEVEntry(d) for d in dicts]
for e in entries; println("  ", e.cve_id, " ", e.date_added, " ransomware=", e.known_ransomware); end

println("== 3. get_new_entries, no db file")
db1 = joinpath(tmp, "absent.db")
r = K.get_new_entries(entries, db1)
println("returned ", length(r), " of ", length(entries), "; db file created? ", isfile(db1))

println("== 4. get_new_entries, db with kev_state table, last_seen_cve = CVE-2026-9999")
db2 = joinpath(tmp, "state.db"); isfile(db2) && rm(db2)
db = SQLite.DB(db2)
DBInterface.execute(db, "CREATE TABLE kev_state (key TEXT PRIMARY KEY, value TEXT)")
DBInterface.execute(db, "INSERT INTO kev_state VALUES ('last_seen_cve','CVE-2026-9999')")
try
    r = K.get_new_entries(entries, db2)
    println("returned: ", [e.cve_id for e in r])
catch e
    println("ERROR: ", sprint(showerror, e)[1:min(end, 300)])
end

println("== 5. get_new_entries, db file exists but has no kev_state table")
db3 = joinpath(tmp, "empty.db"); isfile(db3) && rm(db3); SQLite.DB(db3)
try
    r = K.get_new_entries(entries, db3); println("returned ", length(r))
catch e
    println("ERROR: ", sprint(showerror, e)[1:min(end, 200)])
end

println("== 6. parse the real CISA feed (2026.12.09) the same way as step 2")
real = JSON3.read(read(realfeed, String))
rd = [Dict{String,Any}(String(k) => v for (k, v) in d) for d in real.vulnerabilities]
try
    re = [K.KEVEntry(d) for d in rd]
    println("parsed ", length(re), " entries; known_ransomware=true: ", count(e -> e.known_ransomware, re))
catch e
    println("ERROR: ", sprint(showerror, e)[1:min(end, 200)])
end

println("== 7. circuit breaker")
cb = K.CircuitBreaker()
for i in 1:3; cb.failures["x"] = get(cb.failures, "x", 0) + 1; cb.last_failure["x"] = now(); println("  after failure $i: is_open = ", K.is_open(cb, "x")); end
cb.last_failure["x"] = now() - Minute(61); println("  61 min later: is_open = ", K.is_open(cb, "x"))
