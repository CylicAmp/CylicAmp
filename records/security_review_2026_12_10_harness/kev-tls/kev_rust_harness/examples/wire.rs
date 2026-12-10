// KEVEntry copied verbatim from other_projects/kev_integrator/rust/src/lib.rs lines 1-16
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
    let path = std::env::args().nth(1).unwrap();
    let doc: serde_json::Value = serde_json::from_str(&std::fs::read_to_string(path).unwrap()).unwrap();
    for v in doc["vulnerabilities"].as_array().unwrap() {
        let r: Result<KEVEntry, _> = serde_json::from_value(v.clone());
        println!("{} -> {:?}", v["cveID"], r.map(|e| e.cve_id).map_err(|e| e.to_string()));
    }
}
