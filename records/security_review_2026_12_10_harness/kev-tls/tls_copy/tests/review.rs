// Review tests for a COPY of other_projects/tls_pipeline (src/ copied unmodified).
// Naming: control_* tests should pass; defect_* tests assert the property the code's
// name/docs/spec promise, and FAIL when the code does not keep it.

use std::sync::Arc;

use rcgen::{CertificateParams, Ia5String, KeyPair, SanType};
use ring::digest::{digest, SHA256};
use rustls::client::danger::{HandshakeSignatureValid, ServerCertVerified, ServerCertVerifier};
use rustls::pki_types::{CertificateDer, PrivateKeyDer, ServerName, UnixTime};
use rustls::server::danger::ClientCertVerifier;
use rustls::{ClientConfig, ClientConnection, DigitallySignedStruct, ServerConfig, ServerConnection, SignatureScheme};

use tls_pipeline::cert_policy::StrictClientPolicy;
use tls_pipeline::frame::{extract_precision_delta, transduce, TransducerVersion};
use tls_pipeline::identity::canonicalize_identity;

// ── helpers ──────────────────────────────────────────────────────────────────

fn fp(der: &[u8]) -> [u8; 32] {
    let mut o = [0u8; 32];
    o.copy_from_slice(digest(&SHA256, der).as_ref());
    o
}

struct Made {
    der: CertificateDer<'static>,
    key: PrivateKeyDer<'static>,
}

fn make_cert(sans: Vec<SanType>, nb: (i32, u8, u8), na: (i32, u8, u8)) -> Made {
    let kp = KeyPair::generate().unwrap();
    let mut p = CertificateParams::new(Vec::<String>::new()).unwrap();
    p.subject_alt_names = sans;
    p.not_before = rcgen::date_time_ymd(nb.0, nb.1, nb.2);
    p.not_after = rcgen::date_time_ymd(na.0, na.1, na.2);
    let c = p.self_signed(&kp).unwrap();
    Made { der: c.der().clone(), key: PrivateKeyDer::Pkcs8(kp.serialize_der().into()) }
}

fn dns(s: &str) -> SanType { SanType::DnsName(Ia5String::try_from(s.to_string()).unwrap()) }
fn uri(s: &str) -> SanType { SanType::URI(Ia5String::try_from(s.to_string()).unwrap()) }

fn policy_for(m: &Made, allowed: &[&str]) -> StrictClientPolicy {
    StrictClientPolicy {
        allowed_sans: allowed.iter().map(|s| s.to_string()).collect(),
        pinned_fingerprints: vec![fp(m.der.as_ref())],
    }
}

#[derive(Debug)]
struct NoServerVerify;
impl ServerCertVerifier for NoServerVerify {
    fn verify_server_cert(&self, _: &CertificateDer<'_>, _: &[CertificateDer<'_>], _: &ServerName<'_>, _: &[u8], _: UnixTime)
        -> Result<ServerCertVerified, rustls::Error> { Ok(ServerCertVerified::assertion()) }
    fn verify_tls12_signature(&self, m: &[u8], c: &CertificateDer<'_>, d: &DigitallySignedStruct)
        -> Result<HandshakeSignatureValid, rustls::Error> {
        rustls::crypto::verify_tls12_signature(m, c, d, &rustls::crypto::ring::default_provider().signature_verification_algorithms)
    }
    fn verify_tls13_signature(&self, m: &[u8], c: &CertificateDer<'_>, d: &DigitallySignedStruct)
        -> Result<HandshakeSignatureValid, rustls::Error> {
        rustls::crypto::verify_tls13_signature(m, c, d, &rustls::crypto::ring::default_provider().signature_verification_algorithms)
    }
    fn supported_verify_schemes(&self) -> Vec<SignatureScheme> {
        rustls::crypto::ring::default_provider().signature_verification_algorithms.supported_schemes()
    }
}

/// Full in-memory TLS 1.3 handshake: rustls server using StrictClientPolicy as its
/// client-cert verifier, rustls client presenting `client`. Ok(()) = server accepted.
fn handshake(client: &Made, policy: StrictClientPolicy) -> Result<(), rustls::Error> {
    let srv = make_cert(vec![dns("server.example.com")], (2020, 1, 1), (2090, 1, 1));
    let scfg = ServerConfig::builder()
        .with_client_cert_verifier(Arc::new(policy))
        .with_single_cert(vec![srv.der.clone()], srv.key.clone_key())
        .unwrap();
    let ccfg = ClientConfig::builder()
        .dangerous()
        .with_custom_certificate_verifier(Arc::new(NoServerVerify))
        .with_client_auth_cert(vec![client.der.clone()], client.key.clone_key())
        .unwrap();
    let mut c = ClientConnection::new(Arc::new(ccfg), ServerName::try_from("server.example.com").unwrap()).unwrap();
    let mut s = ServerConnection::new(Arc::new(scfg)).unwrap();
    for _ in 0..16 {
        let mut buf = Vec::new();
        while c.wants_write() { c.write_tls(&mut buf).unwrap(); }
        let mut sl = &buf[..];
        while !sl.is_empty() { s.read_tls(&mut sl).unwrap(); }
        s.process_new_packets()?;
        let mut buf = Vec::new();
        while s.wants_write() { s.write_tls(&mut buf).unwrap(); }
        let mut sl = &buf[..];
        while !sl.is_empty() { c.read_tls(&mut sl).unwrap(); }
        c.process_new_packets()?;
        if !s.is_handshaking() && !c.is_handshaking() {
            assert!(s.peer_certificates().is_some());
            return Ok(());
        }
    }
    Err(rustls::Error::General("handshake did not finish".into()))
}

// ── cert_policy ──────────────────────────────────────────────────────────────

#[test]
fn control_pinned_cert_with_allowed_san_is_accepted() {
    let m = make_cert(vec![dns("client.example.com")], (2020, 1, 1), (2090, 1, 1));
    let p = policy_for(&m, &["client.example.com"]);
    assert!(p.verify_client_cert(&m.der, &[], UnixTime::now()).is_ok());
    assert!(handshake(&m, policy_for(&m, &["client.example.com"])).is_ok());
}

#[test]
fn control_pinned_cert_with_other_san_is_rejected_in_handshake() {
    let m = make_cert(vec![dns("client.example.com")], (2020, 1, 1), (2090, 1, 1));
    let r = handshake(&m, policy_for(&m, &["other.example.com"]));
    println!("handshake result: {r:?}");
    assert!(r.is_err());
}

#[test]
fn control_unpinned_cert_with_allowed_san_is_rejected() {
    let m = make_cert(vec![dns("client.example.com")], (2020, 1, 1), (2090, 1, 1));
    let p = StrictClientPolicy { allowed_sans: vec!["client.example.com".into()], pinned_fingerprints: vec![[7u8; 32]] };
    assert!(p.verify_client_cert(&m.der, &[], UnixTime::now()).is_err());
}

#[test]
fn defect_expired_pinned_cert_is_rejected() {
    // valid 2000-01-01 .. 2001-01-01, verified "now" (2026)
    let m = make_cert(vec![dns("client.example.com")], (2000, 1, 1), (2001, 1, 1));
    let r = policy_for(&m, &["client.example.com"]).verify_client_cert(&m.der, &[], UnixTime::now());
    println!("verify_client_cert on a cert that expired 2001-01-01: {:?}", r.as_ref().map(|_| "Ok(ClientCertVerified)"));
    assert!(r.is_err(), "StrictClientPolicy accepted an expired certificate");
}

#[test]
fn defect_expired_pinned_cert_is_rejected_in_real_handshake() {
    let m = make_cert(vec![dns("client.example.com")], (2000, 1, 1), (2001, 1, 1));
    let r = handshake(&m, policy_for(&m, &["client.example.com"]));
    println!("full TLS 1.3 handshake with an expired client cert: {r:?}");
    assert!(r.is_err(), "mTLS handshake completed with an expired client certificate");
}

#[test]
fn defect_not_yet_valid_pinned_cert_is_rejected() {
    let m = make_cert(vec![dns("client.example.com")], (2090, 1, 1), (2091, 1, 1));
    let r = policy_for(&m, &["client.example.com"]).verify_client_cert(&m.der, &[], UnixTime::now());
    println!("verify_client_cert on a cert valid only from 2090: {:?}", r.as_ref().map(|_| "Ok(ClientCertVerified)"));
    assert!(r.is_err(), "StrictClientPolicy accepted a not-yet-valid certificate");
}

#[test]
fn defect_dns_san_compared_case_insensitively() {
    // RFC 6125 6.4.1 / RFC 4343: DNS names compare case-insensitively.
    let m = make_cert(vec![dns("Client.Example.COM")], (2020, 1, 1), (2090, 1, 1));
    let r = policy_for(&m, &["client.example.com"]).verify_client_cert(&m.der, &[], UnixTime::now());
    println!("DNS SAN Client.Example.COM vs allowed client.example.com: {:?}", r.as_ref().map(|_| "Ok"));
    assert!(r.is_ok(), "DNS SAN differing only in case was rejected");
}

#[test]
fn defect_uri_san_does_not_satisfy_dns_allowlist_entry() {
    // The cert has NO dNSName; its only SAN is a URI whose text equals the allowed host name.
    let m = make_cert(vec![uri("client.example.com")], (2020, 1, 1), (2090, 1, 1));
    let r = policy_for(&m, &["client.example.com"]).verify_client_cert(&m.der, &[], UnixTime::now());
    println!("URI SAN 'client.example.com' vs allowed host 'client.example.com': {:?}", r.as_ref().map(|_| "Ok"));
    assert!(r.is_err(), "a URI SAN satisfied an entry meant as a DNS name (SAN types are not distinguished)");
}

#[test]
fn defect_debug_leak_test_can_detect_raw_bytes() {
    // The repo test policy_debug_does_not_leak_fingerprints checks
    //   dbg.contains("pinned_count: 2") && !dbg.contains("000000000000")
    // Rust's Debug for [u8; 32] prints "[0, 0, 0, ...]", so a Debug impl that ALSO prints the
    // raw fingerprints passes that test.
    #[derive(Debug)]
    #[allow(dead_code)]
    struct Leaky { allowed_sans: Vec<String>, pinned_count: usize, pinned_fingerprints: Vec<[u8; 32]> }
    let dbg = format!("{:?}", Leaky { allowed_sans: vec!["example.com".into()], pinned_count: 2, pinned_fingerprints: vec![[0u8; 32], [1u8; 32]] });
    println!("leaky Debug output: {dbg}");
    let repo_test_passes = dbg.contains("pinned_count: 2") && !dbg.contains("000000000000");
    assert!(!repo_test_passes, "the repo's leak test passes a Debug impl that prints every fingerprint byte");
}

// ── identity (JCS, RFC 8785) ─────────────────────────────────────────────────

#[test]
fn control_plain_serde_json_already_sorts_keys() {
    // identity.rs fix #1 says serde_json "does NOT sort object keys". Without serde_json's
    // preserve_order feature (not enabled in this crate's Cargo.lock), Map is a BTreeMap.
    let v: serde_json::Value = serde_json::from_slice(br#"{"z": 1, "a": 2, "m": {"y": 0, "b": 1}}"#).unwrap();
    let out = serde_json::to_vec(&v).unwrap();
    println!("plain serde_json::to_vec: {}", String::from_utf8_lossy(&out));
    assert_eq!(out, br#"{"a":2,"m":{"b":1,"y":0},"z":1}"#);
}

#[test]
fn defect_rfc8785_section_3_2_4_example() {
    let input = br#"{
       "numbers": [333333333.33333329, 1E30, 4.50, 2e-3, 0.000000000000000000000000001],
       "string": "\u20ac$\u000F\u000aA'\u0042\u0022\u005c\\\"\/",
       "literals": [null, true, false]
     }"#;
    // RFC 8785 section 3.2.4 expected bytes, extracted verbatim from the RFC text
    let hex_expected = "7b226c69746572616c73223a5b6e756c6c2c747275652c66616c73655d2c226e756d62657273223a5b3333333333333333332e333333333333332c31652b33302c342e352c302e3030322c31652d32375d2c22737472696e67223a22e282ac245c75303030665c6e4127425c225c5c5c5c5c222f227d";
    let expected = hex::decode(hex_expected).unwrap();
    let got = canonicalize_identity(input).unwrap();
    println!("RFC 8785 expected: {}", String::from_utf8_lossy(&expected));
    println!("canonicalize got : {}", String::from_utf8_lossy(&got));
    assert_eq!(String::from_utf8_lossy(&got), String::from_utf8_lossy(&expected));
}

#[test]
fn defect_rfc8785_sorting_vector() {
    // RFC 8785 section 3.2.3 test data; expected order of the values given in the RFC.
    let input = br#"{"\u20ac":"Euro Sign","\r":"Carriage Return","\ufb33":"Hebrew Letter Dalet With Dagesh","1":"One","\ud83d\ude00":"Emoji: Grinning Face","\u0080":"Control","\u00f6":"Latin Small Letter O With Diaeresis"}"#;
    let out = canonicalize_identity(input).unwrap();
    let v: serde_json::Value = serde_json::from_slice(&out).unwrap();
    // read the value order straight from the output bytes
    let s = String::from_utf8(out.clone()).unwrap();
    let names = ["Carriage Return", "One", "Control", "Latin Small Letter O With Diaeresis", "Euro Sign", "Emoji: Grinning Face", "Hebrew Letter Dalet With Dagesh"];
    let mut got: Vec<(usize, &str)> = names.iter().map(|n| (s.find(n).unwrap(), *n)).collect();
    got.sort();
    let got: Vec<&str> = got.into_iter().map(|(_, n)| n).collect();
    println!("expected: {names:?}\ngot     : {got:?}");
    let _ = v;
    assert_eq!(got, names.to_vec());
}

#[test]
fn defect_rfc8785_appendix_b_numbers() {
    // Appendix B: the JSON representation column. A canonical value must canonicalize to itself.
    let vectors = [
        "0", "5e-324", "-5e-324", "1.7976931348623157e+308", "-1.7976931348623157e+308",
        "9007199254740992", "-9007199254740992", "295147905179352830000",
        "9.999999999999997e+22", "1e+23", "1.0000000000000001e+23",
        "999999999999999700000", "999999999999999900000", "1e+21",
        "9.999999999999997e-7", "0.000001", "333333333.3333332", "333333333.33333325",
        "333333333.3333333", "333333333.3333334", "333333333.33333343",
        "-0.0000033333333333333333", "1424953923781206.2",
    ];
    let mut bad = Vec::new();
    for v in vectors {
        let got = canonicalize_identity(v.as_bytes()).map(|b| String::from_utf8(b).unwrap());
        let ok = got.as_deref() == Ok(v);
        println!("{:>28} -> {:?} {}", v, got, if ok { "" } else { "  <-- differs" });
        if !ok { bad.push(v); }
    }
    // also: minus zero (8000000000000000 -> "0") and an integer literal above 2^53
    let mz = canonicalize_identity(b"-0.0").unwrap();
    println!("{:>28} -> {:?}", "-0.0", String::from_utf8_lossy(&mz));
    let big = canonicalize_identity(b"9007199254740993").unwrap();
    println!("{:>28} -> {:?}  (IEEE double of it is 9007199254740992)", "9007199254740993", String::from_utf8_lossy(&big));
    println!("{} of {} Appendix B vectors differ", bad.len(), vectors.len());
    assert!(bad.is_empty());
}

#[test]
fn defect_duplicate_property_names_rejected() {
    // RFC 8785 3.1: "JSON objects MUST NOT exhibit duplicate property names."
    let r = canonicalize_identity(br#"{"role":"admin","role":"user"}"#);
    println!("duplicate keys -> {:?}", r.as_ref().map(|b| String::from_utf8_lossy(b).into_owned()));
    assert!(r.is_err(), "duplicate property names accepted; last value kept silently");
}

// ── frame ────────────────────────────────────────────────────────────────────

#[test]
fn control_value_length_boundary() {
    let v4096 = "x".repeat(4096);
    let v4097 = "x".repeat(4097);
    let f1 = format!(r#"{{"precision_delta":"{v4096}"}}"#);
    let f2 = format!(r#"{{"precision_delta":"{v4097}"}}"#);
    assert_eq!(extract_precision_delta(f1.as_bytes()).unwrap().map(|s| s.len()), Some(4096));
    assert_eq!(extract_precision_delta(f2.as_bytes()), Err("ERR_VALUE_TOO_LONG"));
}

#[test]
fn defect_newline_whitespace_tolerated() {
    // doc: "Expected wire format (whitespace-tolerant)"; JSON whitespace includes \n and \r.
    let r1 = extract_precision_delta(b"{\"precision_delta\":\n  \"0.1\"}");
    let r2 = extract_precision_delta(b"{\"precision_delta\"\r\n: \"0.1\"}");
    println!("newline after colon -> {r1:?}; CRLF before colon -> {r2:?}");
    assert_eq!(r1, Ok(Some("0.1")));
    assert_eq!(r2, Ok(Some("0.1")));
}

#[test]
fn defect_escaped_quote_in_value_not_truncated() {
    let raw = br#"{"precision_delta": "0.1\"suffix"}"#;
    let r = extract_precision_delta(raw);
    println!("value 0.1\\\"suffix -> {r:?}");
    assert_eq!(r, Ok(Some(r#"0.1\"suffix"#)));
}

#[test]
fn defect_nested_key_not_taken_as_top_level() {
    let raw = br#"{"meta":{"precision_delta":"evil"},"precision_delta":"0.1"}"#;
    let r = extract_precision_delta(raw);
    let serde: serde_json::Value = serde_json::from_slice(raw).unwrap();
    println!("frame decoder -> {r:?}; serde_json top-level -> {}", serde["precision_delta"]);
    assert_eq!(r, Ok(Some("0.1")));
}

#[test]
fn defect_duplicate_key_agrees_with_json_parser() {
    let raw = br#"{"precision_delta":"1","precision_delta":"2"}"#;
    let r = extract_precision_delta(raw);
    let serde: serde_json::Value = serde_json::from_slice(raw).unwrap();
    println!("frame decoder -> {r:?}; serde_json -> {}", serde["precision_delta"]);
    assert_eq!(r.unwrap(), serde["precision_delta"].as_str());
}

#[test]
fn defect_key_text_as_a_value_does_not_break_extraction() {
    let raw = br#"{"label":"precision_delta","precision_delta":"0.1"}"#;
    let r = extract_precision_delta(raw);
    println!("valid frame whose label value is the key name -> {r:?}");
    assert_eq!(r, Ok(Some("0.1")));
}

#[test]
fn defect_ts_ms_rejects_non_integer_numbers() {
    // doc: "Extract an unsigned-integer field"
    for raw in [&br#"{"precision_delta":"0.1","ts_ms":1.716192e12}"#[..], &br#"{"precision_delta":"0.1","ts_ms":1716192000000.9}"#[..], &br#"{"precision_delta":"0.1","ts_ms":1e3}"#[..]] {
        let r = transduce(raw, TransducerVersion::V2).map(|p| p.timestamp_ms);
        println!("{} -> {:?}", String::from_utf8_lossy(raw), r);
    }
    let r = transduce(br#"{"precision_delta":"0.1","ts_ms":1.716192e12}"#, TransducerVersion::V2).map(|p| p.timestamp_ms);
    assert!(r.is_err() || r == Ok(Some(1_716_192_000_000)), "ts_ms 1.716192e12 read as {r:?}");
}

#[test]
fn defect_v3_sig_is_hex() {
    // doc on TransducedPayload.signature_hex: "signature over precision_delta bytes, as a hex slice"
    let r = transduce(br#"{"precision_delta":"0.1","ts_ms":1,"sig":"not hex at all!"}"#, TransducerVersion::V3);
    println!("V3 with non-hex sig -> {r:?}");
    assert!(r.is_err(), "non-hex signature accepted as signature_hex");
}
