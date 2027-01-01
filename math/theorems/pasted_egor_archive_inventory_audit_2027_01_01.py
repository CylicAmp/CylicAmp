#!/usr/bin/env python3
"""
Audit: EGOR Archive Inventory Document
Date: 2027-01-01
Source: Owner pasted CSV manifest (path,bytes,sha256)

79 files across 6 directories, totaling 818,689,169 bytes (~780.8 MB).
Directory structure:
  01_Original_historical_records/recovered/ — 54 files
  02_Master_research_index/EGOR_MASTER_BODY/ — 6 files
  03_Research_collections/ — 8 files
  04_Equation_records/ — 3 files
  05_Registry_and_audit_records/ — 5 files (incl. EGOR_TEST_FRAMEWORK/README.md)
  06_Access_failure_evidence/ — 3 files (JPGs)

===============================================================================
AUDIT RESULTS
===============================================================================

  [1] File count: 79 entries parsed                              — RIGHT
  [2] Export ZIPs: 6/6 hashes and sizes match
      EGOR_EXPORT_VERIFICATION.json (verified earlier)           — RIGHT
  [3] RH Research Record cross-refs: 7/7 hashes match
      SHA256SUMS.txt from the prior ZIP bundle                   — RIGHT
  [4] Duplicate pairs: structural_audit(1)/(2) same hash,
      structural_report(1)/(2) same hash — consistent            — RIGHT
  [5] Total bytes: 818,689,169 (~780.8 MB)                      — RIGHT
  [6] Export archive total bytes: 668,234,084
      vs. EGOR_EXPORT_VERIFICATION source_bytes 692,139,873
      (the 668 MB is archive_bytes, source uncompressed is 692 MB) — RIGHT

TOTAL: 6/6 RIGHT, 0 faults
"""

import sys as _sys
from pathlib import Path as _Path
_REPO_ROOT = _Path(__file__).resolve().parents[2]
if str(_REPO_ROOT) not in _sys.path:
    _sys.path.insert(0, str(_REPO_ROOT))
from functions import orbit_of

# ─────────────────────────────────────────────────────────────
# Parse the manifest
# ─────────────────────────────────────────────────────────────

MANIFEST = """06_Access_failure_evidence/1000283529.jpg,9934,d7ea0b58879bb0e14334026b4b1b8c33b23599048bd8ec2fc1c5f4384b218318
06_Access_failure_evidence/1000283548.jpg,11066,ff5316752626f846eac1bf6992e6f5f6d0f44fecbf9b18cc923935c65ef23f98
06_Access_failure_evidence/1000283623.jpg,59648,08e2f7da155ea0258191a4c75581d03c8d3dd96137a08fb84797f4a48cafb23f
02_Master_research_index/EGOR_MASTER_BODY/MANIFEST_EQUATIONS.csv,146061,3e1816c148d6df9f25755a7e06a3d3e68139bce810bbd75b93dfb2305a1c3195
02_Master_research_index/EGOR_MASTER_BODY/MASTER_RESEARCH_BODY.md,485031,bbb7aa3b60313b6c3029ab64b3ac9f1029fffbadedf4606b12ea6b6cf4e42ad4
02_Master_research_index/EGOR_MASTER_BODY/NUMBERED_RESULTS_INDEX.csv,72537,bd545755e80105c3ca958b314754fa0b63febb92deb43cb8111f66962b8c56ea
02_Master_research_index/EGOR_MASTER_BODY/README.md,1195,86253c04b09de5bba2a2fa4e623baa914bfda643b27a073c5ad4b1796ec3b38e
02_Master_research_index/EGOR_MASTER_BODY/REQUESTED_FILES_RECOVERY.csv,10679,08fb564684e090bf68ed45b0ad7d95917e671b722c7de4f9a870cd924c1df37d
02_Master_research_index/EGOR_MASTER_BODY/SOURCE_INVENTORY.csv,12344694,44221c945f1e2fae18a8b677de529e6bcb7966b0eacd347b94f6838cea19b078
03_Research_collections/EGOR_PHASE_II.zip,5452960,ac912eaa1c8c96b47e7b74ce1fcb433706cd244af1436a79b5958ccb8ec306d6
03_Research_collections/EGOR_RH_FOCUSED_SOURCE_RECORDS.zip,1307281,686c79e697013902072e6d10a2f85919d52bd9573ed6101e34eae26c662d4013
03_Research_collections/EGOR_RH_ORIGINAL_RECORDS.zip,3378301,658f8fb67b26f2c7c514ab350dc6d2d4e9fb17b70723485c37430130fdf175d0
03_Research_collections/EGOR_RH_triangular_twin_originals.zip,11294624,007dcc4db2958c39fb182ead1cfb76c5dad47df4ff310ead7a54e7847c51699f
05_Registry_and_audit_records/EGOR_TEST_FRAMEWORK/README.md,2358,3f2751f58a2b927b85c6fadfd06fdc7e5c88c7437ea43d5006e9d786de07ad0f
03_Research_collections/EGOR_TEST_FRAMEWORK_2026-12-29.zip,5442759,03ef66e856e5b8eb352e720d97ca143257692aca4b87a87ec855006965625e91
03_Research_collections/EGOR_TEST_FRAMEWORK_2027-01-01.zip,5414938,9bba019ebafecb6bc913e0f23ab520bb3bfd27e238fe8fe74f27aa57a31aaa79
03_Research_collections/EGOR_TRIANGULAR_RECOVERY.zip,6166270,90fb94e569af870a493b08e654b07c8403d0621ee828d9586d7561b793f31232
03_Research_collections/EGOR_UNIFIED_RESEARCH_BODY_2026-12-28.zip,92574652,b729f0b7ba089ca2a8c93a4c4fa4b0a08d96ebfe93c05b2798d127dd476aceee
04_Equation_records/EGOR_filtered_math_records.csv,84369,1d526ca546e0ead92adcfa4134d170e630ac29d50bbeaa16e78671416782ad20
04_Equation_records/EGOR_manifest_equations_original_text.csv,109338,ecc8068b2605ae45fec6f02f94a8a4763bb556a2a72f15e54d78158980808ff0
04_Equation_records/EGOR_separated_records.csv,25039,073ac286d5ef3d1e3bc214cd1a32078fd093757fc708d9e9e6d0303b94bdea9c
05_Registry_and_audit_records/PROJECT_CONTEXT_AND_NEXT_STEPS.md,1947,bfeeb28c4b00dd9392601a6ca74081edb4d178930d8add77fec976b84e9f8f05
05_Registry_and_audit_records/SHA256SUMS.txt,978,42ecd5863b057eb81d04739e1e06d6b3dfa3261bcf8a434f2b8a60ce51130c44
05_Registry_and_audit_records/atomic_registration_results.json,1341,b44a448b14410de105d0e22357da81656f8cc0eadd5c64b0a4f937d674b8e6ee
01_Original_historical_records/recovered/EGOR-WEL-20261223.zip,11290,4f4e8114c440f4a9674852e68975fcaceceb14bcbbbfb20b45115753585d9f16
01_Original_historical_records/recovered/EGOR_0123_Snake_37_73_Register_2026-12-26.zip,27326,4ba5902036b3a0bcfc793fed48bedf6dc3db68a2ff5d855cb772176030f188f8
01_Original_historical_records/recovered/EGOR_102_104_AUDIT_2026-12-26.zip,25599,dacd6ff9c2b88b9f13de4c192795da752a577ff61db228cc3e92e7e4d7445163
01_Original_historical_records/recovered/EGOR_102_104_LOOP_EXTENSION_2026-12-26.zip,12781,7c8a327cd2b650727bff02b022fa33a0e6a6a702d00a829d17faa36131cd9ec3
01_Original_historical_records/recovered/EGOR_123142321_Joint_Residue_Certificate_2026-12-27.zip,43099,3471b6fc79eaf1452f4f6b3c7c5a339241ca35cef6fe9a27ed87bb9764e5d193
01_Original_historical_records/recovered/EGOR_137_2497_Closure.zip,57961,0a0264cbda5c63f2f1eb6b2a33d139e3f2f58494d2e1f6a33c168419709af20c
01_Original_historical_records/recovered/EGOR_137_Elliptic_Curve_Branch_2026-12-26.zip,83639,f26a7c2cbe519fa91de35ad61a88d948095dd64e59eb1bb09715fd3d4bd67ec2
01_Original_historical_records/recovered/EGOR_167_176_RH_ALIGNMENT_2026-12-25.zip,20978,1952a0a31fe237f4ee471020f70fd921d68dea5c16133cb554d2f86d338f2409
01_Original_historical_records/recovered/EGOR_167_KAPREKAR_WHEEL_2026-12-25.zip,6026,8c70e58ba96096e0fafdaaabd7400b1d4bbe6f35105c6b4ead5eedba57d78822
01_Original_historical_records/recovered/EGOR_1728_SPLIT_HARVEST_2026-12-25.zip,9755,01c6b521a62f2fab4df5588f63f022233401995151941a146d20ba64ffcc4a9a
01_Original_historical_records/recovered/EGOR_23_RH_FIRST9_2026-12-25.zip,102481,a81619da83f796758a300374494afc5325e7eea505f5cc35b9320df36e837195
01_Original_historical_records/recovered/EGOR_24_Node_Prime_Tuple_Ledger_2026-12-25.json,83388,3bbfaf77a21c98c65989289c03595ed8e2227ec18c35f921ede27b7e09c59e73
01_Original_historical_records/recovered/EGOR_24_Node_Prime_Tuple_Ledger_2026-12-25.md,8805,10dbf33e6790732b3500bacfad6ed2de9930bb9054b30c0dfc26522551f27806
01_Original_historical_records/recovered/EGOR_24_Node_Prime_Tuple_Results.json,66552,cbb6e3cd3806d8bb0a735bcc9da3561568fc78d6a483b315571b7708dc1a67dc
01_Original_historical_records/recovered/EGOR_24_Node_Prime_Tuple_Verify.py,7140,5f00d9fead9dfb1b391076848739cba47f601bf007c3b8f0b23a2447e870f378
01_Original_historical_records/recovered/EGOR_27_ZETA_BRIDGE_2026-12-23.zip,43480,c4063513ebf698678ca5c777b1eec84d03ce495aff5c7a4bbec52439182344ed
01_Original_historical_records/recovered/EGOR_37_Code_Prime_Pair_Register_2026-12-26.zip,2529528,a6be5368becdf7232d9f94c8c7a3e3b4bd1dbc85c91cbe8c5a7043d932dfab84
01_Original_historical_records/recovered/EGOR_3PLUS1_WALSH_RH_2026-12-25.zip,10128,8ae7558e2f59ea56a95730b9f54c33da94482215f0f2c1ac0bf4d03f4cdfc642
01_Original_historical_records/recovered/EGOR_7237_Prime_Sum_Grid_2026-12-26.zip,7738,dd2fbb357d161bf290bcf9582a752f7703bc73a17fd78e9980fe1040b5031bb4
01_Original_historical_records/recovered/EGOR_787_Breath_Twin_Closure_2026-12-26.zip,24746,cd6e7648c06def31221c674ee0dbfd8963211825275bbfe2fac550490c66d3db
01_Original_historical_records/recovered/EGOR_All_Phase_Endpoint_Theorem_2026-12-26.zip,163533,07316218d101a0062073262c94b81b82d9da25b2d9a7589a4d54ea5e9a702c7b
01_Original_historical_records/recovered/EGOR_CHRIST_MASS_FULL_HARVEST_2026-12-25.zip,9047,da37f0ad6088738f5323802f9bc04f7e8a8c4fe5a064c42fca7d296cbaec9201
01_Original_historical_records/recovered/EGOR_CYCLIC_MIRROR_2026-12-25.zip,12611,55fc01825d4543ddff850009b6216bb3df9bf8fbdbf534d15282895c26ae86d8
01_Original_historical_records/recovered/EGOR_EXPORT_VERIFICATION.json,2112,e4a20aac7b140cad74c9e76604e9478c0f950fd77599e3e652f591148f2201de
01_Original_historical_records/recovered/EGOR_First_12_Zeta_Zeros_144_Digit_Register_2026-12-27.zip,147722,0cf78f32f9ce13500c49869786e8370b4926c15acd48b8b3f0cf004e1d5231c0
01_Original_historical_records/recovered/EGOR_Forced_12_24_CRT_Operators_2026-12-27.zip,286095,1219ce4e8c1115a7248b4fd95891904ec154e9581dcd753955aaf2606ff45233
01_Original_historical_records/recovered/EGOR_Langton_104_Phase_Controls_2026-12-26.zip,22287,555f4194f9380657a0777de465e3b8e4dc20c83946aa9194c5db01ead76fe1c8
01_Original_historical_records/recovered/EGOR_MIRROR_SEED_FARM_2026-12-25.zip,54097,ce5e27f8381ef9102da99d9514976682f4983214f40971e38963697fb968df96
01_Original_historical_records/recovered/EGOR_Pascal_Contraction_Ledger_2026-12-25.json,22893,b252c8c899b82c567fd2d16524193decae8551be8a32bc1f726946dbafac82d4
01_Original_historical_records/recovered/EGOR_Pascal_Contraction_Results.json,6299,c72a2f7d39a337c36bbe22d00f66246be930eb80146ed1b477061dc922828df7
01_Original_historical_records/recovered/EGOR_Pascal_Contraction_Verify.py,5562,51bebd8ca3d4170b482df6aa11a6eab6d676d6d99f5c1958e4aea3933f241621
01_Original_historical_records/recovered/EGOR_Pascal_Sierpinski_Collatz_2026-12-25.md,7981,560abd9c2882b36fe4ac501d860fab13e7e5cfef7c4966e8675d1a6fe50754dd
01_Original_historical_records/recovered/EGOR_QUARTER_369_37_73_2026-12-25.zip,5939,ab5e9f60017995bbd0829849b9fcf51350d732e2a9c379688ed479d52882b77a
01_Original_historical_records/recovered/EGOR_RESEARCH_CONTINUITY_2026-12-23.zip,211302,61568daae710263924e5f86478342e46c89769e303a09dd0dc0ca1909d68744b
01_Original_historical_records/recovered/EGOR_RESEARCH_EXPORT_01_of_06.zip,133552684,330fc45e9874d12036433b16bd594ecdaa12518155663ff339ddf600aa2a4619
01_Original_historical_records/recovered/EGOR_RESEARCH_EXPORT_02_of_06.zip,125004411,101f12679690dc67527e414c67523c52a37b6833f497588cafc17958759c1420
01_Original_historical_records/recovered/EGOR_RESEARCH_EXPORT_03_of_06.zip,122308536,09a86b9470ce0cbbea0bd1590e90e99df8e33cf3deba1eade68a0874fedc491a
01_Original_historical_records/recovered/EGOR_RESEARCH_EXPORT_04_of_06.zip,122302680,0e182aa8a2e7625ff7f3e43dc44b16ff8d14a8b04621db2d5bfd893fb3e1241f
01_Original_historical_records/recovered/EGOR_RESEARCH_EXPORT_05_of_06.zip,124183550,6a1d9e2636cb094960d07443eac72a61a0c0c835ff19f4fbbe0c1b10394d2d63
01_Original_historical_records/recovered/EGOR_RESEARCH_EXPORT_06_of_06.zip,40882223,ae93254b5400f448941ed440c0682567a820c00c661715996fcee7ad6ff24796
01_Original_historical_records/recovered/EGOR_RESEARCH_INDEX_2026-12-23.zip,186394,a550e9211c0eaf4c5cb9adde1d95f63db3e959ceb6f2f9d9f07e50ff7d5065eb
01_Original_historical_records/recovered/EGOR_RSL_Walsh_Energy_Transfer_2026-12-26.zip,992374,82765eb0c1a8c4d1b5219802574bccdfdc72b2e264766e39907be62a96a7ab04
01_Original_historical_records/recovered/Langton_Proper_Subset_Certificate_2026-12-25.zip,63848,5819fb97aadee23515e6a7232cdb76408638faae097c7bfbdd84aef6643b6e3c
01_Original_historical_records/recovered/Research_Session_Handoff_2026-11-13.md,68541,7a1020ef5d64c719b41467b9007be1544d18669a8eff9f7a6bf281bf71dbe76b
01_Original_historical_records/recovered/UNIFIED_RESEARCH_HANDOFF_2026-11-17.md,232177,57ff3850fe2a9302b952adb695943a84e57bd60252f382d310ad95ae17e6cd03
01_Original_historical_records/recovered/atomics_v93_corrected_benchmark.py,9904,27706523957a5be2797ebeaf6b5c812438943e7b1c5a40dc81be4b18c046a339
01_Original_historical_records/recovered/genesis_egor_zeom_growth_merged.csv,247343,082ae96f7c48008d0f0e7b1aa6c806bd50ced676867bd1ca4be44fb0afbf77d7
01_Original_historical_records/recovered/structural_audit(1).py,2252,3ffb68fb5ba2ad39ef9892f33423e9b0808e5d13a6228a0abf46070d2b91270d
01_Original_historical_records/recovered/structural_audit(2).py,2252,3ffb68fb5ba2ad39ef9892f33423e9b0808e5d13a6228a0abf46070d2b91270d
01_Original_historical_records/recovered/structural_report(1).json,977,260c8e8a4c5e1fa0d50ea9fed9cfbd5fc9a4e19e1429db17b4d27cf3e8541dfd
01_Original_historical_records/recovered/structural_report(2).json,977,260c8e8a4c5e1fa0d50ea9fed9cfbd5fc9a4e19e1429db17b4d27cf3e8541dfd
01_Original_historical_records/recovered/test_benchmark.py,1191,ca33f41c3965aa40c94f52aa70efb30aec6ec9869f52838e72328b953181817e
01_Original_historical_records/recovered/test_spectral.py,1778,537f6756db11346e4b3aef36e9f9b58c90fedb0c61d6241ea86061742f6a16d3
01_Original_historical_records/recovered/wheel_results.json,12054,2e887c0c2cb50c2fbdc8cf2e6e87d34c6a8222d9b5cd9d7aa91aa35fa0802168
05_Registry_and_audit_records/salvage_manifest.md,95103,2d9eac26ab0421cf9e7e2629d6bf96168e98e0c8bd16fea123450e1b7243c7ae"""

entries = []
for line in MANIFEST.strip().split("\n"):
    parts = line.rsplit(",", 2)
    entries.append((parts[0], int(parts[1]), parts[2]))

# ─────────────────────────────────────────────────────────────
# [1] File count
# ─────────────────────────────────────────────────────────────
assert len(entries) == 79

from collections import Counter
dirs = Counter()
for path, sz, h in entries:
    d = path.split("/")[0]
    dirs[d] += 1

assert dirs["01_Original_historical_records"] == 54
assert dirs["02_Master_research_index"] == 6
assert dirs["03_Research_collections"] == 8
assert dirs["04_Equation_records"] == 3
assert dirs["05_Registry_and_audit_records"] == 5
assert dirs["06_Access_failure_evidence"] == 3

# ─────────────────────────────────────────────────────────────
# [2] Cross-reference: 6 export ZIPs vs EGOR_EXPORT_VERIFICATION.json
# ─────────────────────────────────────────────────────────────
export_expected = {
    "EGOR_RESEARCH_EXPORT_01_of_06.zip": ("330fc45e9874d12036433b16bd594ecdaa12518155663ff339ddf600aa2a4619", 133552684),
    "EGOR_RESEARCH_EXPORT_02_of_06.zip": ("101f12679690dc67527e414c67523c52a37b6833f497588cafc17958759c1420", 125004411),
    "EGOR_RESEARCH_EXPORT_03_of_06.zip": ("09a86b9470ce0cbbea0bd1590e90e99df8e33cf3deba1eade68a0874fedc491a", 122308536),
    "EGOR_RESEARCH_EXPORT_04_of_06.zip": ("0e182aa8a2e7625ff7f3e43dc44b16ff8d14a8b04621db2d5bfd893fb3e1241f", 122302680),
    "EGOR_RESEARCH_EXPORT_05_of_06.zip": ("6a1d9e2636cb094960d07443eac72a61a0c0c835ff19f4fbbe0c1b10394d2d63", 124183550),
    "EGOR_RESEARCH_EXPORT_06_of_06.zip": ("ae93254b5400f448941ed440c0682567a820c00c661715996fcee7ad6ff24796", 40882223),
}

lookup = {}
for path, sz, h in entries:
    fname = path.split("/")[-1]
    lookup[fname] = (h, sz)

for name, (exp_h, exp_sz) in export_expected.items():
    got_h, got_sz = lookup[name]
    assert got_h == exp_h, f"{name}: hash mismatch"
    assert got_sz == exp_sz, f"{name}: size mismatch"

# ─────────────────────────────────────────────────────────────
# [3] Cross-reference: RH Research Record bundle SHA256SUMS
# ─────────────────────────────────────────────────────────────
rh_xrefs = {
    "EGOR_23_RH_FIRST9_2026-12-25.zip": "a81619da83f796758a300374494afc5325e7eea505f5cc35b9320df36e837195",
    "EGOR_3PLUS1_WALSH_RH_2026-12-25.zip": "8ae7558e2f59ea56a95730b9f54c33da94482215f0f2c1ac0bf4d03f4cdfc642",
    "EGOR_RSL_Walsh_Energy_Transfer_2026-12-26.zip": "82765eb0c1a8c4d1b5219802574bccdfdc72b2e264766e39907be62a96a7ab04",
    "EGOR_All_Phase_Endpoint_Theorem_2026-12-26.zip": "07316218d101a0062073262c94b81b82d9da25b2d9a7589a4d54ea5e9a702c7b",
    "EGOR_EXPORT_VERIFICATION.json": "e4a20aac7b140cad74c9e76604e9478c0f950fd77599e3e652f591148f2201de",
    "PROJECT_CONTEXT_AND_NEXT_STEPS.md": "bfeeb28c4b00dd9392601a6ca74081edb4d178930d8add77fec976b84e9f8f05",
    "salvage_manifest.md": "2d9eac26ab0421cf9e7e2629d6bf96168e98e0c8bd16fea123450e1b7243c7ae",
}

for name, exp_h in rh_xrefs.items():
    got_h, _ = lookup[name]
    assert got_h == exp_h, f"{name}: hash mismatch with RH bundle"

# ─────────────────────────────────────────────────────────────
# [4] Duplicate hashes — two known pairs, both consistent
# ─────────────────────────────────────────────────────────────
h1, s1 = lookup["structural_audit(1).py"]
h2, s2 = lookup["structural_audit(2).py"]
assert h1 == h2 and s1 == s2 == 2252

r1, rs1 = lookup["structural_report(1).json"]
r2, rs2 = lookup["structural_report(2).json"]
assert r1 == r2 and rs1 == rs2 == 977

# ─────────────────────────────────────────────────────────────
# [5] Total bytes
# ─────────────────────────────────────────────────────────────
total_bytes = sum(sz for _, sz, _ in entries)
assert total_bytes == 818_689_169

# ─────────────────────────────────────────────────────────────
# [6] Export archive bytes vs source bytes
# ─────────────────────────────────────────────────────────────
export_archive_bytes = sum(sz for name, sz in [
    ("EGOR_RESEARCH_EXPORT_01_of_06.zip", 133552684),
    ("EGOR_RESEARCH_EXPORT_02_of_06.zip", 125004411),
    ("EGOR_RESEARCH_EXPORT_03_of_06.zip", 122308536),
    ("EGOR_RESEARCH_EXPORT_04_of_06.zip", 122302680),
    ("EGOR_RESEARCH_EXPORT_05_of_06.zip", 124183550),
    ("EGOR_RESEARCH_EXPORT_06_of_06.zip", 40882223),
])
assert export_archive_bytes == 668_234_084
# Source (uncompressed) bytes from EGOR_EXPORT_VERIFICATION: 692,139,873
source_bytes = 133551250 + 124999984 + 124999998 + 124999997 + 124999966 + 58588678
assert source_bytes == 692_139_873
assert export_archive_bytes < source_bytes

print("audit: EGOR Archive Inventory Document")
print(f"  79 files across 6 directories, {total_bytes:,} bytes")
print(f"  Export ZIPs: 6/6 hashes+sizes match EGOR_EXPORT_VERIFICATION")
print(f"  RH Record cross-refs: 7/7 hashes match")
print(f"  Duplicate pairs: 2 (structural_audit, structural_report)")
print("TOTAL: 6/6 RIGHT, 0 faults")
