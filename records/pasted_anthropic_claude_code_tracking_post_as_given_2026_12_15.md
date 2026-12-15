# Pasted screenshot: social-media post on hidden tracking code in Claude Code -- claims checked, 2026-12-15

Arrived as a screenshot with the message "run FARM 121-D through EGOR" (that run: `math/theorems/egor_farm121d_through_egor_2026_12_15.py`).
The post is third-party text; the image is not stored (it carries the poster's avatar). Its claims are kept below with the verdicts and sources.
Disclosure: the checker is Claude, made by Anthropic, and this session runs in Claude Code -- the tool the post is about. This session's
Claude Code is 2.1.347 (`claude --version`, 2026-12-15), later than the affected range 2.1.91 .. 2.1.196.

## Claims

| claim in the post | verdict | source |
|---|---|---|
| Anthropic was caught using hidden tracking code in Claude Code | right: the code was in versions 2.1.91 .. 2.1.196 and Anthropic acknowledged it | TNW, Malwarebytes, CNBC |
| a developer, "Thereallo", took the tool apart | right: thereallo.dev reverse-engineered the 2.1.196 bundle. The first public report was a Reddit post by LegitMichel777, 2026-06-30 | thereallo.dev post, Malwarebytes, The Decoder, TNW |
| since a version released April 2, 2026 | right: 2.1.91, released 2026-04-02. Anthropic dates the experiment to March | The Decoder, TNW, CNBC |
| it checked whether users routing through their own proxy had a Chinese time-zone clock | right: it fires only when ANTHROPIC_BASE_URL points somewhere other than api.anthropic.com; the time zones are Asia/Shanghai and Asia/Urumqi | thereallo.dev post |
| the proxy address was matched against a hidden encrypted list | right, with one change of word: the lists are base64 strings XOR-decoded with key 91, which is obfuscation, not encryption. Lab keywords decoded: deepseek, moonshot, minimax, zhipu, bigmodel, baichuan, stepfun, 01ai, dashscope, volces (plus "xaminim") | thereallo.dev post, TNW |
| the list holds 147 Chinese domains and AI lab names | the count 147 appears only in a Machine Heart report reprinted on KuCoin; Thereallo's post gives no count ("much larger") -- not confirmed from the primary source | KuCoin (Machine Heart) |
| the result was signalled by swapping look-alike apostrophes in the prompt | right: plain ' stays for no match; U+2019 ’ = domain match, U+02BC ʼ = lab keyword, U+02B9 ʹ = both; the date separator also changes from - to / in the China time zones | thereallo.dev post, TNW, KuCoin |
| Anthropic engineer Thariq Shihipar called it an experiment to catch reselling and the training of rival models | right in substance. His words on X: "an experiment we launched in March that was meant to prevent account abuse from unauthorized resellers and protect against distillation". Distillation means training a model on another model's outputs | TNW, Malwarebytes, CNBC |
| the markers were removed | right: the removal pull request was merged 2026-07-01, and the affected range ends at 2.1.196 | TNW, CNBC |
| Alibaba banned its employees from using Claude Code | right: an internal notice, effective 2026-07-10, listed it as high-risk software. CNBC reports the order covers Anthropic tools in general | TNW (via SCMP), CNBC |
| China's National Vulnerability Database warned users to uninstall or update | right: on 2026-07-08 MIIT's cybersecurity threat platform (cnvdb.org.cn) told users of versions 2.1.91 .. 2.1.196 to uninstall or upgrade. Reports name the body differently (NVDB / CNVDB / CNNVD) | CNBC, igor'sLAB |

## Sources (checked 2026-12-15)

- Thereallo, "claude-code-prompt-steganography": https://thereallo.dev/blog/claude-code-prompt-steganography
- The Decoder, 2026-07-01: https://the-decoder.com/hidden-code-in-claude-code-secretly-flagged-chinese-users/
- The Next Web, 2026-07-03: https://thenextweb.com/news/alibaba-bans-claude-code-anthropic-tracking-chinese-users
- Malwarebytes, 2026-07-07: https://www.malwarebytes.com/blog/news/2026/07/claude-codes-hidden-tracker-was-an-experiment-says-anthropic
- CNBC, 2026-07-08: https://www.cnbc.com/2026/07/08/china-anthropic-ai-claude-code-backdoor-security-threat.html
- KuCoin flash (Machine Heart reprint), 2026-07-01: https://www.kucoin.com/news/flash/claude-code-accused-of-hiding-china-proxy-fingerprints-in-system-prompts
- igor'sLAB: https://www.igorslab.de/en/china-vulnerability-database-warns-about-claude-code/
