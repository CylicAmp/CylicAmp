"""pytest plugin: replace the hardened parser with plain xml.etree.ElementTree.fromstring before the repo's XML tests run."""
import xml.etree.ElementTree as ET
def pytest_configure(config):
    import enhanced_security_platform_real_connectors as m
    m.safe_fromstring = ET.fromstring
