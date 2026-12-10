"""Line-for-line Python transliteration of KEVIntegrator.jl get_new_entries (lines 113-131),
run on the real CISA feed (2026.12.09) and the GitHub mirror (2026.12.08) fetched today.
Julia is not installed; String '>' in Julia is codepoint-lexicographic, same as Python str '>'.
Julia's sort is stable for this key, as is Python's sorted."""
import json, sys
today = json.load(open(sys.argv[1]))["vulnerabilities"]      # CISA feed, 2026.12.09
yday  = json.load(open(sys.argv[2]))["vulnerabilities"]      # mirror,    2026.12.08

def get_new_entries(entries, last_seen):
    # isfile(db_path) || return entries ; row = ... ; isnothing(last_seen) && return entries
    if last_seen is None:
        return entries, last_seen
    sorted_entries = sorted(entries, key=lambda e: e["dateAdded"])
    new = [e for e in sorted_entries if e["cveID"] > last_seen]
    if new:
        last_seen = new[-1]["cveID"]          # INSERT OR REPLACE ... last_seen_cve
    return new, last_seen

truly_new = sorted(set(e["cveID"] for e in today) - set(e["cveID"] for e in yday))
print("entries in 12-09 feed but not in 12-08 mirror (the real new ones):", truly_new)

# State after a run on the 12-08 catalog: the value the function stores is new[end].cve_id,
# i.e. the CVE of the latest-dateAdded entry that passed the filter. Start from the
# 12-08 catalog's own latest entry as the stored value.
stored = sorted(yday, key=lambda e: e["dateAdded"])[-1]["cveID"]
print("stored last_seen_cve after the 12-08 run:", stored)
new, stored2 = get_new_entries(today, stored)
got = sorted(e["cveID"] for e in new)
print("12-09 run reports", len(got), "entries as new")
print("  of the", len(truly_new), "real new ones it reports:", [c for c in truly_new if c in got])
print("  real new ones it misses:", [c for c in truly_new if c not in got])
print("  old entries it reports as new:", len([c for c in got if c not in truly_new]))
print("stored last_seen_cve after the 12-09 run:", stored2)
new3, stored3 = get_new_entries(today, stored2)
print("re-running on the SAME 12-09 catalog reports", len(new3), "entries as new (should be 0)")
# the lexicographic comparison itself
print("'CVE-2026-131530' > 'CVE-2026-9999' :", "CVE-2026-131530" > "CVE-2026-9999")
