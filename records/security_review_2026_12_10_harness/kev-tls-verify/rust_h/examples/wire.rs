// KEVEntry copied verbatim from rust/src/lib.rs lines 5-16.
use chrono::{DateTime, Utc};
use serde::{Deserialize, Serialize};
#[derive(Debug, Clone, Serialize, Deserialize)]
pub struct KEVEntry {
    pub cve_id: String,
    pub vendor: String,
    pub product: String,
    pub name: String,
    pub date_added: DateTime<Utc>,
    pub due_date: DateTime<Utc>,
    pub required_action: String,
    pub known_ransomware: bool,
    pub notes: String,
}
fn main() {
    let txt = std::fs::read_to_string(std::env::args().nth(1).unwrap()).unwrap();
    let v: serde_json::Value = serde_json::from_str(&txt).unwrap();
    let first = &v["vulnerabilities"][0];
    println!("CISA keys: {:?}", first.as_object().unwrap().keys().collect::<Vec<_>>());
    println!("from CISA entry: {:?}", serde_json::from_value::<KEVEntry>(first.clone()).map(|e| e.cve_id).map_err(|e| e.to_string()));
}
