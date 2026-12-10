use std::io::{Read, Write};
use std::net::TcpListener;
use std::sync::atomic::{AtomicUsize, Ordering};
use std::sync::Arc;

fn serve(port: u16, status: &'static str, ctype: &'static str, body: String, hits: Arc<AtomicUsize>) {
    let l = TcpListener::bind(("127.0.0.1", port)).unwrap();
    std::thread::spawn(move || {
        for s in l.incoming() {
            let mut s = s.unwrap();
            let mut buf = [0u8; 4096];
            let _ = s.read(&mut buf);
            hits.fetch_add(1, Ordering::SeqCst);
            let resp = format!("HTTP/1.1 {}\r\nContent-Type: {}\r\nContent-Length: {}\r\nConnection: close\r\n\r\n{}", status, ctype, body.len(), body);
            let _ = s.write_all(resp.as_bytes());
        }
    });
}

#[tokio::main]
async fn main() {
    let scen = std::env::args().nth(1).unwrap();
    let good = r#"{"catalogVersion":"x","vulnerabilities":[{"cveID":"CVE-2024-0001"},{"cveID":"CVE-2024-0002"}]}"#.to_string();
    let (cs, ct, cb): (&'static str, &'static str, String) = match scen.as_str() {
        "html200" => ("200 OK", "text/html", "<html>Maintenance</html>".into()),
        "nokey" => ("200 OK", "application/json", r#"{"error":"rate limited"}"#.into()),
        "s503" => ("503 Service Unavailable", "text/plain", "down".into()),
        "ok" => ("200 OK", "application/json", good.clone()),
        _ => panic!(),
    };
    let ch = Arc::new(AtomicUsize::new(0));
    let gh = Arc::new(AtomicUsize::new(0));
    serve(28081, cs, ct, cb, ch.clone());
    serve(28082, "200 OK", "application/json", good, gh.clone());
    for i in 1..=4 {
        match kevh::fetcher::fetch_catalog().await {
            Ok((e, m)) => println!("call {}: Ok entries={} source={} fetched_at={}", i, e.len(), m["source"], m["fetched_at"]),
            Err(e) => println!("call {}: Err {}", i, e),
        }
    }
    println!("requests seen: cisa_json={} github_mirror={}", ch.load(Ordering::SeqCst), gh.load(Ordering::SeqCst));
}
