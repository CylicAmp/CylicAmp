# The owner's p-folders (p36, p40, p41, p42), as uploaded

Laid out as in the owner's SHA256SUMS list (`records/sha256sums_p36_p42_as_given_2026_12_10.txt`), so that

    python3 tools/check_sha256sums.py records/sha256sums_p36_p42_as_given_2026_12_10.txt records/p_files

checks every file that has arrived. Files are kept byte for byte (do not edit them; an edit breaks the hash).

| file | arrived | hash |
|---|---|---|
| p36/run.py | 2026-12-10 | matches the list |
| the other 11 | not yet | -- |

`p36/run.py` reads `p34/results.json` (not in the list, not uploaded) at line 21, so as given it stops there. The run with only that comparison removed is
`p36_results_without_p34_2026_12_10.json`; its audit is `math/theorems/pasted_p36_crt333_channels_farm059_audit_2026_12_10.py`.
