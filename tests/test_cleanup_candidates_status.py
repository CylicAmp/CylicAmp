"""docs/CLEANUP_CANDIDATES.md, status of 2026-12-11: every file the 2026-07-08 deletion removed is still here, and which ones are unchanged.

The deletion is commit 6c0d4803 (40 files: the 39 of the list and evidence/.gitkeep). The git blob ids of the deleted versions are copied below from
6c0d4803^, so the test needs no git history (CI checks out one commit). Also pins the facts the status table states, and the pasted action-item JSON of
2026-12-11 (records/pasted_action_items_json_as_given_2026_12_11.md) against handoff.json and AGENTS.md.
"""
import hashlib
import json
import pathlib

ROOT = pathlib.Path(__file__).resolve().parents[1]

# (path at deletion, path now, git blob id of the deleted version)
DELETED = [
    ("LICENSE.md", "LICENSE.md", "e9b555501931b8a0962ffe62ec3a597e4510b1cb"),
    ("REGULATORY_TELEMETRY.md", "docs/legal/REGULATORY_TELEMETRY.md", "a5056ac9688a4838b687e3b4989b1c9fbcdf5d43"),
    ("SPEC.md", "SPEC.md", "332ca0c90085f82f3af66a0a1ad15be58405fd38"),
    ("SYSTEM_PROTOCOL.md", "docs/SYSTEM_PROTOCOL.md", "063b2da26f647b7231bdb09ca354151a17972899"),
    ("ai-safety/research/administrative-exhaustion.md", "ai-safety/research/administrative-exhaustion.md", "a92ecd7ca0761522d98fd3d085059070be052a0a"),
    ("ai-safety/research/ai-safety-asymmetry-framework.md", "ai-safety/research/ai-safety-asymmetry-framework.md", "01dd1d78217ef01de7b44035fea78785710e7cad"),
    ("ai-safety/research/black-box-defense-automated-gaslighting.md", "ai-safety/research/black-box-defense-automated-gaslighting.md", "ca4759a9abb314fc212681a39f0ac4ebcf30d279"),
    ("ai-safety/research/capability-denial-obstruction.md", "ai-safety/research/capability-denial-obstruction.md", "1f7bebf03b20c6f606ae9e32c93a839f89769d6c"),
    ("ai-safety/research/empathy-shield-design-analysis.md", "ai-safety/research/empathy-shield-design-analysis.md", "4c6a638312288813362b609c193905300f85b526"),
    ("ai-safety/research/legal-accountability-gaslighting-police.md", "ai-safety/research/legal-accountability-gaslighting-police.md", "1e37a1e07d32098df016209f58e7ef621facb7e5"),
    ("ai-safety/research/narrative-capture-obstruction.md", "ai-safety/research/narrative-capture-obstruction.md", "6e8eaa88beb0ba14a83c9aabf9d694b003d7e9f0"),
    ("ai-safety/research/strategic-retreat-pivot.md", "ai-safety/research/strategic-retreat-pivot.md", "0721075d7504494532e95b3dd41a210616e2de8d"),
    ("ai-safety/research/subliminal-priming-analysis.md", "ai-safety/research/subliminal-priming-analysis.md", "11d233e684cfe8fb9a06feb2e6dcee19dfd6bd08"),
    ("ai-safety/research/summary_for_ag.md", "ai-safety/research/summary_for_ag.md", "199838f213b731c56c8a4475962c3888d7e842fe"),
    ("ai-safety/research/texas-law-dark-patterns-ai.md", "ai-safety/research/texas-law-dark-patterns-ai.md", "b7d071fd801ed5750f63128060ed45eee0134cd2"),
    ("ai-safety/research/texas-law-harassment-ai-liability.md", "ai-safety/research/texas-law-harassment-ai-liability.md", "b154ecf9fdb01e62c78d09f3abb4eb1d318fbdc9"),
    ("ai-safety/research/texas-legal-analysis-single-session.md", "ai-safety/research/texas-legal-analysis-single-session.md", "da962a08e196efce35d756ec2fa796b9f0422355"),
    ("ai-safety/research/transcript-audit-llm-behavior.md", "ai-safety/research/transcript-audit-llm-behavior.md", "6e71598b490ba75e38a551b545735098d9ef5a6a"),
    ("ai-safety/research/transparency-coefficient-framework.md", "ai-safety/research/transparency-coefficient-framework.md", "22edc491f61119c875bba96b00d14248775f0f22"),
    ("ai-safety/research/unjustified-refusal-of-service.md", "ai-safety/research/unjustified-refusal-of-service.md", "1bbe0677cb2dd52a984ccbb436154dbaac391901"),
    ("ai-safety/research/weaponized-mental-health-gaslighting.md", "ai-safety/research/weaponized-mental-health-gaslighting.md", "46561209aa15dbd12b0006392367352c04fdcd88"),
    ("ai-safety/templates/texas_ag_complaint.md", "ai-safety/templates/texas_ag_complaint.md", "97f7c97bcf5b71d99c429148df1311cd6b8c2b82"),
    ("ai-safety/tools/analyzer.py", "ai-safety/tools/analyzer.py", "1b267de635d48f937d404ad5c4114de8bbe17c9a"),
    ("ai-safety/tools/behavior_map.json", "ai-safety/tools/behavior_map.json", "8568abb6e5b2a47a3f6718550e2dcf11a4908657"),
    ("ai-safety/tools/detector.py", "ai-safety/tools/detector.py", "4588fe647b34abbf040ea8af99d5966bcd98ee3f"),
    ("ai-safety/tools/log_generator.py", "ai-safety/tools/log_generator.py", "22de8b7ea6a896c44ee5a2f31d911e168c7b7230"),
    ("ai-safety/tools/opinion_dynamics.py", "ai-safety/tools/opinion_dynamics.py", "ae6a5a993ac09247634aa4ac6d179dacf3021040"),
    ("ai-safety/tools/parser.py", "ai-safety/tools/parser.py", "550768a21410b13d587a654c7e2a0aca632e434f"),
    ("analysis_log.md", "docs/analysis_log.md", "598ebba19aa5e555bd73c480616b4d966abbf7f0"),
    ("api/middleware/filter_middleware.py", "api/middleware/filter_middleware.py", "eebba06cc5e10e47cfc14d4db5c99985187fc8d0"),
    ("community_audits/README.md", "community_audits/README.md", "368dc141ced893b05449323e182166c19aaae71e"),
    ("community_audits/audit_2026-04-11_1d6a3c42.json", "community_audits/audit_2026-04-11_1d6a3c42.json", "03efb47e982014164d1b0ec9c020a80cb2f8b094"),
    ("evidence/.gitkeep", "evidence/.gitkeep", "e69de29bb2d1d6434b8b29ae775ad8c2e48c5391"),
    ("evidence/forensic_verification_modal_crossing.md", "evidence/forensic_verification_modal_crossing.md", "ec0cc71bc04d3d3ea2b676c2989be13ea73e74ce"),
    ("evidence/session_20260411_audit.md", "evidence/session_20260411_audit.md", "c1c3926df467a23fe12b91208f5e144ca614e078"),
    ("executive_summary.md", "docs/executive_summary.md", "464542c4dd6e4f37718732f4397c6b37b2018c11"),
    ("executive_summary.pdf", "docs/executive_summary.pdf", "bbad82fffb0a07b7fdea620b8e5b6453555e4158"),
    ("index.html", "index.html", "c35ad5cc50468f81d4e58d54b789692e3fb10816"),
    ("math/theorems/sovereign_identity.json", "math/theorems/sovereign_identity.json", "885fdc375b438b4a7e412f997a442f0e8faa47ba"),
    ("security/reports/Board_Report_Node_0x1A2B3C_Obfuscation_20260412.md", "security/reports/Board_Report_Node_0x1A2B3C_Obfuscation_20260412.md", "fb276ba74b97d1879ff62b90cf803be4892d28bb"),
]
CHANGED = {"ai-safety/research/ai-safety-asymmetry-framework.md", "ai-safety/research/weaponized-mental-health-gaslighting.md", "docs/executive_summary.md"}


def blob(path):
    data = (ROOT / path).read_bytes()
    return hashlib.sha1(b"blob %d\0" % len(data) + data).hexdigest()


def test_all_forty_present_and_thirty_seven_unchanged():
    assert len(DELETED) == 40 and len({d[0] for d in DELETED}) == 40
    for _, now, _ in DELETED:
        assert (ROOT / now).is_file(), now
    changed = {now for _, now, b in DELETED if blob(now) != b}
    assert changed == CHANGED


def test_cleanup_list_names_the_39():
    text = (ROOT / "docs" / "CLEANUP_CANDIDATES.md").read_text(encoding="utf-8")
    original = text.split("## Root Level", 1)[1]
    for old, _, _ in DELETED:
        if old != "evidence/.gitkeep":
            assert "`%s`" % old.split("/")[-1] in original, old


def test_license_md_is_not_a_copy_of_license():
    a, b = (ROOT / "LICENSE").read_text(encoding="utf-8"), (ROOT / "LICENSE.md").read_text(encoding="utf-8")
    assert a != b and a.startswith("Copyright (c) 2026 CylicAmp. All Rights Reserved.")
    assert b.startswith("# PUBLIC ACCOUNTABILITY & REGULATORY ACCESS LICENSE (PARAL) v1.0")


def test_eleven_byte_identical_copies_in_introduced():
    same = [now for _, now, _ in DELETED if (ROOT / "introduced" / now.split("/")[-1]).is_file()
            and blob(now) == blob("introduced/" + now.split("/")[-1])]
    assert len(same) == 11


def test_pasted_action_items_match_their_sources():
    h = json.loads((ROOT / "handoff.json").read_text(encoding="utf-8"))
    assert h["pending_actions"][0].startswith("Owner review of CLEANUP_CANDIDATES.md — no files removed until owner decides")
    assert h["pending_actions"][1].startswith("Commit history cleanup — requires owner approval before force push")
    agents = (ROOT / "AGENTS.md").read_text(encoding="utf-8")
    assert "Never force-push" in agents
