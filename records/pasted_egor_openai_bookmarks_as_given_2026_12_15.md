# EGOR -- OpenAI Developer Resources bookmarks (pasted 2026-12-15, word for word)

Pasted on its own: the output of an AI the owner directs (the downloadable bookmark file it names did not come with the message). Checked in
`math/theorems/pasted_egor_openai_bookmarks_audit_2026_12_15.py`; the browser-importable copy built from the verified table is
`records/egor_openai_developer_resources_bookmarks_2026_12_15.html`.

---

Worked for 37s

Bookmark created: EGOR — OpenAI Developer Resources.

Download all 11 GitHub bookmarks

| Repository              | EGOR application                              |
| ----------------------- | --------------------------------------------- |
| Skills                  | Reusable RSL workflows                        |
| OpenAI Cookbook         | Research automation                           |
| Codex                   | Mathematical computation and code development |
| Whisper                 | Research transcription                        |
| OpenAI Python           | Python integration                            |
| GPT-OSS                 | Locally hosted research models                |
| Tiktoken                | Token optimization                            |
| OpenAI Node             | Application development                       |
| Customer Service Agents | Multi-agent orchestration                     |
| Realtime Console        | Live research interfaces                      |
| Apps SDK Examples       | EGOR application interfaces                   |

Priority for EGOR: Skills, Codex, GPT-OSS and Python.

The bookmark file is browser-importable and provides an independent local copy. Persistent memory is disabled in this project, so the downloadable file serves as the saved reference.

---

## Checked 2026-12-15 (each page loaded; description as the repository shows it)

| Repository | URL | repository's own description |
|---|---|---|
| Skills | https://github.com/openai/skills | "Skills Catalog for Codex" -- README: "This repository is deprecated. For current Codex skill and plugin examples, use the OpenAI Plugins repository" (https://github.com/openai/plugins) |
| OpenAI Cookbook | https://github.com/openai/openai-cookbook | "Examples and guides for using the OpenAI API" |
| Codex | https://github.com/openai/codex | "Coding agent that runs in your terminal" |
| Whisper | https://github.com/openai/whisper | "Robust Speech Recognition via Large-Scale Weak Supervision" |
| OpenAI Python | https://github.com/openai/openai-python | "The official Python library for the OpenAI API" |
| GPT-OSS | https://github.com/openai/gpt-oss | "gpt-oss-120b and gpt-oss-20b are two open-weight language models by OpenAI" |
| Tiktoken | https://github.com/openai/tiktoken | "tiktoken is a fast BPE tokeniser for use with OpenAI's models." |
| OpenAI Node | https://github.com/openai/openai-node | "Official JavaScript / TypeScript library for the OpenAI API" |
| Customer Service Agents | https://github.com/openai/openai-cs-agents-demo | "Demo of a customer service use case implemented with the OpenAI Agents SDK" |
| Realtime Console | https://github.com/openai/openai-realtime-console | "React app for inspecting, building and debugging with the Realtime API" |
| Apps SDK Examples | https://github.com/openai/openai-apps-sdk-examples | "Example apps for the Apps SDK" |

Codex skills (https://developers.openai.com/codex/skills, redirects to https://learn.chatgpt.com/docs/build-skills): a skill is a directory with
a `SKILL.md` that must include `name` and `description`; Codex loads them from `.agents/skills` (from the working directory up to the repo root),
`$HOME/.agents/skills`, `/etc/codex/skills` and its bundled skills; "Skills build on the open agent skills standard" (agentskills.io).
This repository's 30 skills are in `.claude/skills/<name>/SKILL.md`, each with `name` and `description` -- the same file format, in a different
folder (no `.agents/skills` here on 2026-12-15).
