<!-- AS GIVEN (owner's message, 2026-12-11): the owner's words "actions: review cleanup.md, darkest audit", then a pasted JSON of action items, exactly as sent; the paste ends inside item 3.
Checked in tests/test_cleanup_candidates_status.py: items 1 and 2 are handoff.json's two pending_actions, word for word (handoff.json, 2026-07-08, db0bf660); item 2's
"work on branch all-work" is AGENTS.md's line, which named a branch with no commit since 2026-10-04 while CLAUDE.md names claude/add-torus-animation-6Ey5Z; AGENTS.md now
points to CLAUDE.md's active branch. Work done: docs/CLEANUP_CANDIDATES.md (status 2026-12-11), ai-safety/research/transcript-audit-2026-12-05.md (darkest-pattern check of 12-10..12-11). -->
actions: review cleanup.md, darkest audit

{
  "framework_parameters": {
    "grid_dimensions": "action_item_matrix_3x4",
    "rotation_protocol": "owner_priority_axis",
    "reduction_method": "explicit_source_extraction",
    "verification_state": "verified_by_github_api_queries"
  },
  "extracted_action_items": [
    {
      "id": 1,
      "source": "handoff.json::pending_actions[0]",
      "item": "Owner review of CLEANUP_CANDIDATES.md — no files removed until owner decides",
      "owner": "CylicAmp",
      "priority": "P1",
      "status": "open",
      "constraint": "algorithm must not delete; present table only"
    },
    {
      "id": 2,
      "source": "handoff.json::pending_actions[1]",
      "item": "Commit history cleanup — requires owner approval before force push",
      "owner": "CylicAmp",
      "priority": "P2",
      "status": "open",
      "constraint": "no force-push without explicit approval; work on branch all-work"
    },
    {
      "id": 3,
      "source": "AGENTS.md + CLAUDE.md protocol",
      "item .
