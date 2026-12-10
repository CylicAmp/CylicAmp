using KEVIntegrator, JSON3, SQLite
const DBInterface = SQLite.DBInterface
path, tmp = ARGS[1], ARGS[2]
data = JSON3.read(read(path))
entries = [KEVEntry(Dict{String,Any}(String(k) => v for (k, v) in pairs(d))) for d in data.vulnerabilities][1:3]
println("entries: ", length(entries))
# (a) no db file
p = joinpath(tmp, "none.db")
r = get_new_entries(entries, p)
println("(a) no db: returned ", length(r), " of ", length(entries), "; db created? ", isfile(p))
r = get_new_entries(entries, p)
println("(a) second run: returned ", length(r), "; db created? ", isfile(p))
# (b) db with table and a row
p = joinpath(tmp, "with_table.db")
db = SQLite.DB(p); DBInterface.execute(db, "CREATE TABLE kev_state (key TEXT PRIMARY KEY, value TEXT)")
DBInterface.execute(db, "INSERT INTO kev_state VALUES ('last_seen_cve','CVE-2000-0001')")
try; r = get_new_entries(entries, p); println("(b) returned ", length(r)); catch e; println("(b) table+row: ", sprint(showerror, e)[1:min(90,end)]); end
# (b2) db with table, no row
p = joinpath(tmp, "with_table_norow.db")
db = SQLite.DB(p); DBInterface.execute(db, "CREATE TABLE kev_state (key TEXT PRIMARY KEY, value TEXT)")
try; r = get_new_entries(entries, p); println("(b2) returned ", length(r)); catch e; println("(b2) table, no row: ", sprint(showerror, e)[1:min(90,end)]); end
# (c) db file without table
p = joinpath(tmp, "empty.db")
db = SQLite.DB(p); DBInterface.execute(db, "CREATE TABLE other (x)")
try; r = get_new_entries(entries, p); println("(c) returned ", length(r)); catch e; println("(c) no table: ", sprint(showerror, e)[1:min(90,end)]); end
