using KEVIntegrator, JSON3, HTTP
const K = KEVIntegrator
println("HTTP ", pkgversion(HTTP))
for (name, url) in (("cisa_json", K.CISA_JSON_URL), ("github", K.GITHUB_MIRROR))
    try
        resp = HTTP.get(url; timeout=15)
        print(name, ": status ", resp.status, " bytes ", length(resp.body))
        data = JSON3.read(resp.body)
        print(" vulns ", length(data.vulnerabilities))
        [KEVEntry(d) for d in data.vulnerabilities]
        println(" parsed OK")
    catch e
        println(" -> ", typeof(e), ": ", sprint(showerror, e)[1:min(70,end)])
    end
end
for i in 1:4
    try
        es, meta = get_kev_catalog(); println("live call $i: OK ", length(es))
    catch e
        println("live call $i: ", sprint(showerror, e), " | failures=", K.CB.failures, " open=", (K.is_open(K.CB, "cisa_json"), K.is_open(K.CB, "github")))
    end
end
