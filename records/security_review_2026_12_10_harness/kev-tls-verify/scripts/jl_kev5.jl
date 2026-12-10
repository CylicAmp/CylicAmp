using KEVIntegrator, JSON3, HTTP
const K = KEVIntegrator
path = ARGS[1]
data = JSON3.read(read(path))
v1 = first(data.vulnerabilities)
println("typeof(first(vulns)) = ", typeof(v1).name.name, " ; <: Dict? ", v1 isa Dict, " ; <: AbstractDict? ", v1 isa AbstractDict)
try
    KEVEntry(v1); println("KEVEntry(JSON3.Object) OK")
catch e
    println("KEVEntry(JSON3.Object) -> ", typeof(e), ": ", sprint(showerror, e)[1:min(120,end)])
end
# control: convert to Dict{String,Any}
n_ok = 0; n_err = 0
for d in data.vulnerabilities
    dd = Dict{String,Any}(String(k) => v for (k, v) in pairs(d))
    try; KEVEntry(dd); global n_ok += 1; catch e; global n_err += 1; end
end
println("control Dict{String,Any}: parsed ", n_ok, " errors ", n_err, " of ", length(data.vulnerabilities))
# live: call the real get_kev_catalog against the live sources
for i in 1:4
    try
        es, meta = get_kev_catalog()
        println("live call $i: OK ", length(es), " entries ", meta)
    catch e
        println("live call $i: ", sprint(showerror, e)[1:min(100,end)], " | failures=", K.CB.failures, " open(cisa_json)=", K.is_open(K.CB, "cisa_json"), " open(github)=", K.is_open(K.CB, "github"))
    end
end
