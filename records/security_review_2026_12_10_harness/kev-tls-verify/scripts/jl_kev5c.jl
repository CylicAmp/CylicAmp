using KEVIntegrator, JSON3, HTTP
const K = KEVIntegrator
println("HTTP version: ", pkgversion(HTTP))
try
    resp = HTTP.get(K.CISA_JSON_URL; timeout=15)
    println("status ", resp.status)
catch e
    println(sprint(showerror, e)[1:min(600,end)])
end
try
    resp = HTTP.get(K.CISA_JSON_URL)
    println("no-timeout: status ", resp.status, " ", length(resp.body))
catch e
    println("no-timeout: ", sprint(showerror, e)[1:min(300,end)])
end
