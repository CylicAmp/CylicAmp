using KEVIntegrator, JSON3, HTTP
const K = KEVIntegrator
for (name, url) in (("cisa_json", K.CISA_JSON_URL), ("github", K.GITHUB_MIRROR))
    try
        resp = HTTP.get(url; timeout=15)
        println(name, ": HTTP status ", resp.status, " bytes ", length(resp.body))
        data = JSON3.read(resp.body)
        println(name, ": vulnerabilities = ", length(data.vulnerabilities))
        [KEVEntry(d) for d in data.vulnerabilities]
        println(name, ": parsed OK")
    catch e
        println(name, ": exception inside the try body = ", typeof(e))
    end
end
