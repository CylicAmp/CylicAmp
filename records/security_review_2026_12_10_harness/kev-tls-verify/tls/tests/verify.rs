// Second-reviewer checks for tls_pipeline (src/ copied unchanged from the repo).
// Every test prints what it observed; tests named `obs_*` never fail, they report.
use std::sync::Arc;

use rcgen::{CertificateParams, Ia5String, KeyPair, SanType};
use rustls::client::danger::{HandshakeSignatureValid, ServerCertVerified, ServerCertVerifier};
use rustls::pki_types::{CertificateDer, PrivateKeyDer, PrivatePkcs8KeyDer, ServerName, UnixTime};
use rustls::server::danger::ClientCertVerifier;
use rustls::{ClientConfig, ClientConnection, DigitallySignedStruct, ServerConfig, ServerConnection, SignatureScheme};
use tls_pipeline::cert_policy::StrictClientPolicy;
use tls_pipeline::frame::{extract_precision_delta, transduce, TransducerVersion};
use tls_pipeline::identity::canonicalize_identity;

// ── helpers ──────────────────────────────────────────────────────────────────
fn sha256(d: &[u8]) -> [u8; 32] {
    let h = ring::digest::digest(&ring::digest::SHA256, d);
    let mut o = [0u8; 32];
    o.copy_from_slice(h.as_ref());
    o
}

struct Made {
    der: CertificateDer<'static>,
    key: PrivateKeyDer<'static>,
}

fn make_cert(sans: Vec<SanType>, nb: (i32, u8, u8), na: (i32, u8, u8)) -> Made {
    let mut p = CertificateParams::new(Vec::<String>::new()).unwrap();
    p.subject_alt_names = sans;
    p.not_before = rcgen::date_time_ymd(nb.0, nb.1, nb.2);
    p.not_after = rcgen::date_time_ymd(na.0, na.1, na.2);
    let kp = KeyPair::generate().unwrap();
    let c = p.self_signed(&kp).unwrap();
    Made { der: c.der().clone(), key: PrivateKeyDer::Pkcs8(PrivatePkcs8KeyDer::from(kp.serialize_der())) }
}
fn dns(s: &str) -> SanType { SanType::DnsName(Ia5String::try_from(s.to_string()).unwrap()) }
fn uri(s: &str) -> SanType { SanType::URI(Ia5String::try_from(s.to_string()).unwrap()) }

fn policy_for(c: &Made, allowed: &[&str]) -> StrictClientPolicy {
    StrictClientPolicy {
        allowed_sans: allowed.iter().map(|s| s.to_string()).collect(),
        pinned_fingerprints: vec![sha256(c.der.as_ref())],
    }
}

#[derive(Debug)]
struct AcceptAnyServer;
impl ServerCertVerifier for AcceptAnyServer {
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

/// Full in-memory TLS 1.3 handshake; the server uses StrictClientPolicy as its client verifier.
fn handshake(client_cert: &Made, policy: StrictClientPolicy) -> Result<usize, rustls::Error> {
    let prov = Arc::new(rustls::crypto::ring::default_provider());
    let server_cert = make_cert(vec![dns("server.test")], (2020, 1, 1), (2090, 1, 1));
    let scfg = ServerConfig::builder_with_provider(prov.clone())
        .with_safe_default_protocol_versions().unwrap()
        .with_client_cert_verifier(Arc::new(policy))
        .with_single_cert(vec![server_cert.der.clone()], server_cert.key.clone_key()).unwrap();
    let ccfg = ClientConfig::builder_with_provider(prov)
        .with_safe_default_protocol_versions().unwrap()
        .dangerous().with_custom_certificate_verifier(Arc::new(AcceptAnyServer))
        .with_client_auth_cert(vec![client_cert.der.clone()], client_cert.key.clone_key()).unwrap();
    let mut c = ClientConnection::new(Arc::new(ccfg), ServerName::try_from("server.test").unwrap()).unwrap();
    let mut s = ServerConnection::new(Arc::new(scfg)).unwrap();
    for _ in 0..20 {
        let mut b = Vec::new();
        while c.wants_write() { c.write_tls(&mut b).unwrap(); }
        let mut r = &b[..];
        while !r.is_empty() { s.read_tls(&mut r).unwrap(); s.process_new_packets()?; }
        let mut b = Vec::new();
        while s.wants_write() { s.write_tls(&mut b).unwrap(); }
        let mut r = &b[..];
        while !r.is_empty() { c.read_tls(&mut r).unwrap(); c.process_new_packets()?; }
        if !c.is_handshaking() && !s.is_handshaking() {
            return Ok(s.peer_certificates().map(|v| v.len()).unwrap_or(0));
        }
    }
    Err(rustls::Error::General("handshake made no progress".into()))
}

// ── TLS-1 ───────────────────────────────────────────────────────────────────
#[test]
fn obs_tls1_validity_dates() {
    let expired = make_cert(vec![dns("client.example.com")], (2000, 1, 1), (2001, 1, 1));
    let future = make_cert(vec![dns("client.example.com")], (2090, 1, 1), (2095, 1, 1));
    let valid = make_cert(vec![dns("client.example.com")], (2020, 1, 1), (2090, 1, 1));
    let p = policy_for(&expired, &["client.example.com"]);
    println!("TLS-1 verify_client_cert expired(2000..2001): {:?}", p.verify_client_cert(&expired.der, &[], UnixTime::now()).map(|_| "ClientCertVerified"));
    let p = policy_for(&future, &["client.example.com"]);
    println!("TLS-1 verify_client_cert not-yet-valid(2090..): {:?}", p.verify_client_cert(&future.der, &[], UnixTime::now()).map(|_| "ClientCertVerified"));
    println!("TLS-1 handshake valid cert: {:?}", handshake(&valid, policy_for(&valid, &["client.example.com"])));
    println!("TLS-1 handshake EXPIRED cert: {:?}", handshake(&expired, policy_for(&expired, &["client.example.com"])));
    println!("TLS-1 handshake control, SAN not allowed: {:?}", handshake(&valid, policy_for(&valid, &["other.example.com"])));
    println!("TLS-1 handshake control, not pinned: {:?}", handshake(&valid, policy_for(&expired, &["client.example.com"])));
}

// ── TLS-2 / TLS-3 / TLS-10 / claim 7 ───────────────────────────────────────
#[test]
fn obs_tls2_duplicate_keys() {
    let r = canonicalize_identity(br#"{"role":"admin","role":"user"}"#);
    println!("TLS-2 duplicate keys: {:?}", r.map(|v| String::from_utf8(v).unwrap()));
}

#[test]
fn obs_tls3_numbers() {
    // RFC 8785 Appendix B rows (hex, expected), NaN/Infinity omitted (not JSON).
    let rows: &[(&str, &str)] = &[
        ("0000000000000000", "0"), ("8000000000000000", "0"), ("0000000000000001", "5e-324"),
        ("8000000000000001", "-5e-324"), ("7fefffffffffffff", "1.7976931348623157e+308"),
        ("ffefffffffffffff", "-1.7976931348623157e+308"), ("4340000000000000", "9007199254740992"),
        ("c340000000000000", "-9007199254740992"), ("4430000000000000", "295147905179352830000"),
        ("44b52d02c7e14af5", "9.999999999999997e+22"), ("44b52d02c7e14af6", "1e+23"),
        ("44b52d02c7e14af7", "1.0000000000000001e+23"), ("444b1ae4d6e2ef4e", "999999999999999700000"),
        ("444b1ae4d6e2ef4f", "999999999999999900000"), ("444b1ae4d6e2ef50", "1e+21"),
        ("3eb0c6f7a0b5ed8c", "9.999999999999997e-7"), ("3eb0c6f7a0b5ed8d", "0.000001"),
        ("41b3de4355555553", "333333333.3333332"), ("41b3de4355555554", "333333333.33333325"),
        ("41b3de4355555555", "333333333.3333333"), ("41b3de4355555556", "333333333.3333334"),
        ("41b3de4355555557", "333333333.33333343"), ("becbf647612f3696", "-0.0000033333333333333333"),
        ("43143ff3c1cb0959", "1424953923781206.2"),
    ];
    let (mut bad, mut dbl, mut nota) = (0, 0, 0);
    for (hex, exp) in rows {
        let want = u64::from_str_radix(hex, 16).unwrap();
        let input = format!("[{}]", exp); // feed the canonical form itself: JCS must be idempotent
        let out = String::from_utf8(canonicalize_identity(input.as_bytes()).unwrap()).unwrap();
        let got = &out[1..out.len() - 1];
        if got != *exp {
            bad += 1;
            let gbits = got.parse::<f64>().unwrap().to_bits();
            let same = gbits == want || (want == 0x8000000000000000 && gbits == 0);
            if same { nota += 1 } else { dbl += 1 }
            println!("TLS-3 {} expected {} got {} -> {}", hex, exp, got, if same { "same double, notation differs" } else { "DIFFERENT double" });
        }
    }
    println!("TLS-3 summary: {} of {} differ ({} different double, {} notation only)", bad, rows.len(), dbl, nota);
    let ex = br#"{"numbers":[333333333.33333329,1E30,4.50,2e-3,0.000000000000000000000000001]}"#;
    println!("TLS-3 RFC 3.2.4 numbers -> {}", String::from_utf8(canonicalize_identity(ex).unwrap()).unwrap());
    println!("TLS-3 RFC expects    -> {{\"numbers\":[333333333.3333333,1e+30,4.5,0.002,1e-27]}}");
    println!("TLS-3 2^53+1: {}", String::from_utf8(canonicalize_identity(b"[9007199254740993]").unwrap()).unwrap());
    println!("TLS-3 extra: 1e15 -> {} ; 1.0e16 -> {} ; 1e20 -> {}",
        String::from_utf8(canonicalize_identity(b"[1e15]").unwrap()).unwrap(),
        String::from_utf8(canonicalize_identity(b"[1.0e16]").unwrap()).unwrap(),
        String::from_utf8(canonicalize_identity(b"[1e20]").unwrap()).unwrap());
}

#[test]
fn obs_tls10_sorting_vector() {
    let input = "{\"\\u20ac\":\"Euro Sign\",\"\\r\":\"Carriage Return\",\"\\ufb33\":\"Hebrew Letter Dalet With Dagesh\",\"1\":\"One\",\"\\ud83d\\ude00\":\"Emoji: Grinning Face\",\"\\u0080\":\"Control\",\"\\u00f6\":\"Latin Small Letter O With Diaeresis\"}";
    let out = canonicalize_identity(input.as_bytes()).unwrap();
    let v: Vec<String> = {
        // read values in output order without re-sorting: split on the serialized form
        let s = String::from_utf8(out).unwrap();
        let mut vals = Vec::new();
        for part in s.trim_matches(|c| c == '{' || c == '}').split("\",\"") {
            let val = part.rsplit("\":\"").next().unwrap().trim_matches('"').to_string();
            vals.push(val);
        }
        vals
    };
    println!("TLS-10 got order:      {:?}", v);
    println!("TLS-10 RFC 8785 order: [\"Carriage Return\", \"One\", \"Control\", \"Latin Small Letter O With Diaeresis\", \"Euro Sign\", \"Emoji: Grinning Face\", \"Hebrew Letter Dalet With Dagesh\"]");
}

#[test]
fn obs_claim7_plain_serde_json_sorts() {
    let v: serde_json::Value = serde_json::from_slice(br#"{"z":1,"m":{"y":0,"b":1},"a":2}"#).unwrap();
    println!("claim7 plain serde_json::to_vec(Value): {}", String::from_utf8(serde_json::to_vec(&v).unwrap()).unwrap());
}

// ── TLS-4..9 frame ──────────────────────────────────────────────────────────
#[test]
fn obs_frame() {
    let nested = br#"{"meta":{"precision_delta":"evil"},"precision_delta":"0.1"}"#;
    let sj: serde_json::Value = serde_json::from_slice(nested).unwrap();
    println!("TLS-4 nested: decoder {:?}; serde_json top-level {}", extract_precision_delta(nested), sj["precision_delta"]);
    let dup = br#"{"precision_delta":"1","precision_delta":"2"}"#;
    let sj: serde_json::Value = serde_json::from_slice(dup).unwrap();
    println!("TLS-4 duplicate: decoder {:?}; serde_json {}", extract_precision_delta(dup), sj["precision_delta"]);
    let nested_ts = br#"{"precision_delta":"0.1","meta":{"ts_ms":1},"ts_ms":1716192000000}"#;
    println!("TLS-4 nested ts_ms via V2: {:?}", transduce(nested_ts, TransducerVersion::V2).map(|p| p.timestamp_ms));
    let esc = br#"{"precision_delta": "0.1\"suffix"}"#;
    let sj: serde_json::Value = serde_json::from_slice(esc).unwrap();
    println!("TLS-5 escaped quote: decoder {:?}; serde_json {}", extract_precision_delta(esc), sj["precision_delta"]);
    let lab = br#"{"label":"precision_delta","precision_delta":"0.1"}"#;
    println!("TLS-6 key text as value: {:?}", extract_precision_delta(lab));
    println!("TLS-7 newline after colon: {:?}", extract_precision_delta(b"{\"precision_delta\":\n\"0.1\"}"));
    println!("TLS-7 CRLF before colon: {:?}", extract_precision_delta(b"{\"precision_delta\"\r\n: \"0.1\"}"));
    println!("TLS-7 control, space/tab: {:?}", extract_precision_delta(b"{\"precision_delta\" \t: \t\"0.1\"}"));
    for ts in ["1.716192e12", "1716192000000.9", "1e3", "-5"] {
        let f = format!("{{\"precision_delta\":\"0.1\",\"ts_ms\":{}}}", ts);
        println!("TLS-8 ts_ms {} -> {:?}", ts, transduce(f.as_bytes(), TransducerVersion::V2).map(|p| p.timestamp_ms));
    }
    let v3 = br#"{"precision_delta":"0.1","ts_ms":1,"sig":"not hex at all!"}"#;
    println!("TLS-9 V3 non-hex sig: {:?}", transduce(v3, TransducerVersion::V3));
    println!("claim13 V1 missing precision_delta: {:?}", transduce(br#"{"x":"y"}"#, TransducerVersion::V1));
}

// ── TLS-11 / TLS-12 ─────────────────────────────────────────────────────────
#[test]
fn obs_san() {
    let u = make_cert(vec![uri("client.example.com")], (2020, 1, 1), (2090, 1, 1));
    println!("TLS-11 URI-only SAN 'client.example.com' vs allowlist 'client.example.com': {:?}",
        policy_for(&u, &["client.example.com"]).verify_client_cert(&u.der, &[], UnixTime::now()).map(|_| "Ok"));
    let c = make_cert(vec![dns("Client.Example.COM")], (2020, 1, 1), (2090, 1, 1));
    println!("TLS-12 DNS SAN 'Client.Example.COM' vs allowlist 'client.example.com': {:?}",
        policy_for(&c, &["client.example.com"]).verify_client_cert(&c.der, &[], UnixTime::now()).map(|_| "Ok"));
}

// ── TLS-13 ──────────────────────────────────────────────────────────────────
struct Leaky { allowed_sans: Vec<String>, pinned_fingerprints: Vec<[u8; 32]> }
impl std::fmt::Debug for Leaky {
    fn fmt(&self, f: &mut std::fmt::Formatter<'_>) -> std::fmt::Result {
        f.debug_struct("Leaky").field("allowed_sans", &self.allowed_sans)
            .field("pinned_count", &self.pinned_fingerprints.len())
            .field("pinned_fingerprints", &self.pinned_fingerprints).finish()
    }
}
#[derive(Debug)]
#[allow(dead_code)]
struct Derived { allowed_sans: Vec<String>, pinned_fingerprints: Vec<[u8; 32]> }
#[test]
fn obs_tls13_debug_test_sensitivity() {
    let l = Leaky { allowed_sans: vec!["example.com".into()], pinned_fingerprints: vec![[0u8; 32], [1u8; 32]] };
    let d = format!("{:?}", l);
    println!("TLS-13 leaky Debug: {}", &d[..d.len().min(160)]);
    println!("TLS-13 repo assertions on leaky: contains(\"pinned_count: 2\")={} !contains(\"000000000000\")={}", d.contains("pinned_count: 2"), !d.contains("000000000000"));
    let dd = format!("{:?}", Derived { allowed_sans: vec!["example.com".into()], pinned_fingerprints: vec![[0u8; 32], [1u8; 32]] });
    println!("TLS-13 plain derive(Debug): assertion1 contains(\"pinned_count: 2\")={}", dd.contains("pinned_count: 2"));
}
