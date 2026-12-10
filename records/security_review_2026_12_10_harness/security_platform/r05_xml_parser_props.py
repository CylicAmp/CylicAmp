import sys, xml.etree.ElementTree as ET
sys.path.insert(0, "/home/user/CylicAmp/other_projects/security_platform")
import enhanced_security_platform_real_connectors as m
def tryp(label, f, x):
    try:
        r = f(x); print(f"{label}: OK -> {r}")
    except Exception as e:
        print(f"{label}: {type(e).__module__}.{type(e).__name__}: {str(e)[:90]}")

print("== protection (hardened parser) ==")
cases = {
 "XXE file": '<!DOCTYPE a [<!ENTITY x SYSTEM "file:///etc/passwd">]><a>&x;</a>',
 "external DTD": '<!DOCTYPE a SYSTEM "http://127.0.0.1:9/x.dtd"><a/>',
 "param entity": '<!DOCTYPE a [<!ENTITY % p SYSTEM "http://127.0.0.1:9/p">%p;]><a/>',
 "billion laughs lol9": '<!DOCTYPE l [<!ENTITY a "aaaaaaaaaa">' + "".join(f'<!ENTITY {chr(98+i)} "{("&"+chr(97+i)+";")*10}">' for i in range(8)) + ']><r>&i;</r>',
 "undefined entity, no DTD": '<a>&x;</a>',
}
for k, v in cases.items():
    tryp(k, m.safe_fromstring, v)

print("== 'Drop-in replacement for ET.fromstring' ==")
for label, x in [("truncated doc", "<nmaprun><host>"), ("empty", "")]:
    tryp("  safe_fromstring " + label, m.safe_fromstring, x)
    tryp("  ET.fromstring   " + label, ET.fromstring, x)
try:
    m.safe_fromstring("<nmaprun><host>")
except ET.ParseError:
    print("  'except ET.ParseError' catches truncated input: yes")
except Exception as e:
    print("  'except ET.ParseError' catches truncated input: NO, escapes as", type(e).__name__)

latin = '<?xml version="1.0" encoding="ISO-8859-1"?><nmaprun><host><address addr="1.2.3.4" addrtype="ipv4"/><ports><port protocol="tcp" portid="80"><state state="open"/><service name="http" product="Café Server"/></port></ports></host></nmaprun>'
print("  str input declaring ISO-8859-1, product attr:")
print("    safe_fromstring ->", repr(m.safe_fromstring(latin).find(".//service").get("product")))
print("    ET.fromstring   ->", repr(ET.fromstring(latin).find(".//service").get("product")))
print("    NmapXmlParser   ->", repr(m.NmapXmlParser()._parse_sync(latin)[0].service_product))
u16 = '<?xml version="1.0" encoding="UTF-16"?><nmaprun/>'
tryp("  safe_fromstring str declaring UTF-16", m.safe_fromstring, u16)
tryp("  ET.fromstring   str declaring UTF-16", lambda s: ET.fromstring(s).tag, u16)
ns = '<r xmlns="urn:x"><c/></r>'
tryp("  safe_fromstring namespaced root tag", lambda s: m.safe_fromstring(s).tag, ns)
tryp("  ET.fromstring   namespaced root tag", lambda s: ET.fromstring(s).tag, ns)
