# "Condemn Alpöge and Anthropic's anti-scientific behavior" -- claims and sources (2026-12-18)

Owner's words with the image: "Just as I predicted..."

The image (named 1000281148.jpg by its sender; not stored -- third-party text, kept here as claims and sources): a social-media
caption "A Disappointing Moment for the Mathematical Community... more" above the header of the letter: title, byline "Álvaro
Lozano-Robledo, Professor at the University of Connecticut", the bracket note (the post is the transcript of a video; "it can be
co-signed here") and the TL;DR. No face.

The TL;DR in the image is word for word the letter's (checked against the published post, 2026-12-18):
1. "The mathematical community should condemn the anti-scientific behavior of Levent Alpöge and Anthropic."
2. "Individual mathematicians should not be complicit in the Labs race to the bottom and stop collaborating with Alpöge."
3. "The Lean community should not cooperate and process Lean code that has been maliciously obfuscated."

## The letter's claims about the code (proofsandprompts.com, dated 16 December 2026)

- 7 December: Alpöge posted Lean statements (no proofs) for abc, Vojta, ERH and others.
- 12 December: the full proofs went to Drew Sutherland (MIT): "14.5M lines".
- The names were obfuscated: "deliberately stripping names of folders, files, and theorems in Lean, replaced by random strings",
  unreadable to a person "unless a model is used to crack the codenames".
- Alpöge's reason, quoted: "programmatic replacement ensures externalizability asap"; the letter calls it an excuse.
- The November RH proof came as Lean only ("17M of Leanslop"), cut by others to "some 70K lines" within days.
- It also makes claims about Alpöge's conduct (the Jacobian announcement, the rank 30 and 31 curves, the Axiom ERH exchange, blocking
  the author on X, spending) that this record does not check; they are not about the code.

## Around it (sources below)

- 14 December: Elliot Glazer's post on archive 11 of 14 (hash checked against MIT's); Daniel Litt: "Anti-scientific behavior from
  Anthropic, IMO"; Alpöge's reply on X (late 14 December): the programmatic renaming "ensures externalizability asap", "I don't
  understand this incredible anger btw".
- 16 December: the letter; co-signing page mathandcobb.org/cosign/ (footer: "Declaration of AI use: this website was created with
  the help of an LLM"; signatures reviewed by hand before they appear). About 200 signatures by the afternoon of 16 December
  (Business Insider, as reported by OfficeChai 17 December); a French outlet reports more than 300.
- Sutherland: 14 December, Lean accepts all 41 statements using only the three standard axioms; 16 December, 62 further theorems,
  60 through eight kernels (480 checks); a "readable edition" published on GitHub.
- No response from Anthropic or Alpöge to the letter reported as of 17 December.

## What the source shows (checked in `math/theorems/pasted_condemn_alpoge_letter_audit_2026_12_18.py`)

The 15 projects of 12 December (the 14 tarballs of math.mit.edu/~drew/alpoge-anon-claude/, hashes checked 2026-12-15) re-scanned
on 2026-12-18: the renaming is right -- every one of the 97,855 proof files is named M plus 5 digits, 1,099,063 of 1,139,199
declarations (96.5%) end in one letter plus 5-6 digits, and no source file has a comment. The 41 statement files keep readable
names; the proof of each is wired to them by renamed theorems (abc over Q: `w072955.w765667 : AbcInequalityRationals.Statement :=
w439130.w398142`). Mathlib's own names are untouched. The code shows the renaming; the reason in the record is Alpöge's own.

## Sources

- https://proofsandprompts.com/2026/12/16/condemn-alpoge-and-anthropics-anti-scientific-behavior/
- https://mathandcobb.org/cosign/
- https://officechai.com/ai/hundreds-of-mathematicians-back-letter-condemning-anthropics-levent-alpoge-and-calling-for-his-boycott/
- https://officechai.com/ai/anti-scientific-behaviour-levent-alpoges-newer-math-proofs-compile-but-are-obfuscated-say-mathematicians/
- https://techbytes.app/posts/anthropic-releases-intentionally-obfuscated-lean-proofs-for-claimed-statements/
- https://x.com/mathandcobb/status/2133207231353033143
- https://kiosknews.app/article/45897002d2ddfc93
- https://math.mit.edu/~drew/alpoge-anon-claude/
