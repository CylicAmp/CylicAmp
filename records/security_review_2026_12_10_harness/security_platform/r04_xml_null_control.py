"""Null control: swap the hardened parser for plain, unhardened xml.etree.ElementTree.fromstring
and run the repo's three XML tests unchanged."""
import sys, asyncio, inspect, xml.etree.ElementTree as ET
sys.path.insert(0, "/home/user/CylicAmp/other_projects/security_platform")
import enhanced_security_platform_real_connectors as m
import test_xml_parsers as t

m.safe_fromstring = ET.fromstring          # remove the DTD/entity protection entirely
results = {}
for name in ["test_xxe_payload_is_defused", "test_malformed_port_handling", "test_billion_laughs_dos_protection"]:
    fn = getattr(t, name)
    try:
        # pytest.raises inside works without pytest runner
        asyncio.run(fn())
        results[name] = "PASS"
    except BaseException as e:
        results[name] = f"FAIL {type(e).__name__}: {e}"
for k, v in results.items(): print(f"unprotected ET.fromstring -> {k}: {v}")

# what the unprotected parser actually did on the billion-laughs payload
lol = t.test_billion_laughs_dos_protection.__code__.co_consts
try:
    m.NmapXmlParser()._parse_sync("""<?xml version="1.0"?>
<!DOCTYPE lolz [<!ENTITY lol "lol"><!ENTITY lol1 "&lol;&lol;&lol;&lol;&lol;&lol;&lol;&lol;&lol;&lol;">
<!ENTITY lol2 "&lol1;&lol1;&lol1;&lol1;&lol1;&lol1;&lol1;&lol1;&lol1;&lol1;">
<!ENTITY lol3 "&lol2;&lol2;&lol2;&lol2;&lol2;&lol2;&lol2;&lol2;&lol2;&lol2;">]>
<nmaprun><host><ports><port portid="&lol3;"></port></ports></host></nmaprun>""")
except Exception as e:
    print("unprotected parser on the test's lol3 payload raised", type(e).__name__, str(e)[:60], "...")
    print("  (the entities WERE expanded; the ValueError comes from int() on the 3000-char portid)")
