use std::io::{Read, Write};
use std::net::TcpListener;
use std::thread;

fn serve(port: u16, status: &'static str, body: &'static str, hits: std::sync::Arc<std::sync::atomic::AtomicUsize>) {
    let l = TcpListener::bind(("127.0.0.1", port)).unwrap();
    thread::spawn(move || {
        for s in l.incoming() {
            let mut s = s.unwrap();
            let mut buf = [0u8; 4096];
            let _ = s.read(&mut buf);
            hits.fetch_add(1, std::sync::atomic::Ordering::SeqCst);
            let resp = format!("HTTP/1.1 {}\r\nContent-Type: application/json\r\nContent-Length: {}\r\nConnection: close\r\n\r\n{}", status, body.len(), body);
            let _ = s.write_all(resp.as_bytes());
        }
    });
}

#[tokio::main]
async fn main() {
    use std::sync::{Arc, atomic::{AtomicUsize, Ordering}};
    let scenario = std::env::args().nth(1).unwrap();
    let h1 = Arc::new(AtomicUsize::new(0));
    let h2 = Arc::new(AtomicUsize::new(0));
    let good = r#"{"vulnerabilities":[{"cveID":"CVE-2024-0001"},{"cveID":"CVE-2024-0002"}]}"#;
    match scenario.as_str() {
        // CISA answers 200 with a non-JSON body (maintenance page); mirror is healthy.
        "html200" => { serve(18081, "200 OK", "<html>maintenance</html>", h1.clone()); serve(18082, "200 OK", good, h2.clone()); }
        // CISA answers 200 with JSON lacking "vulnerabilities".
        "nokey" => { serve(18081, "200 OK", r#"{"error":"rate limited"}"#, h1.clone()); serve(18082, "200 OK", good, h2.clone()); }
        // CISA answers 503; mirror is healthy.
        "503" => { serve(18081, "503 Service Unavailable", "", h1.clone()); serve(18082, "200 OK", good, h2.clone()); }
        _ => panic!(),
    }
    for call in 1..=4 {
        let r = kev_rust_harness::fetcher::fetch_catalog().await;
        match r {
            Ok((e, m)) => println!("call {call}: Ok entries={} source={}", e.len(), m["source"]),
            Err(e) => println!("call {call}: Err {e:#}"),
        }
    }
    println!("requests seen: cisa_json={} github_mirror={}", h1.load(Ordering::SeqCst), h2.load(Ordering::SeqCst));
}
