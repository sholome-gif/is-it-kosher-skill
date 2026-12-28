# Is It Kosher? — portable skill pack (v249, Dec 27, 2026)

Everything another AI needs to answer "is this kosher?" the way the
Is It Kosher? app does: seal identification rules, status sources,
lookalike traps, answer format, and a cleaned agency dataset.
No secrets, no API keys, no private chat attribution (community rulings
are anonymized; no names, quotes, phone numbers, or addresses).

## What this looks like on each platform
- **Claude (Skills / Projects):** upload this folder/zip as a Skill
  (`SKILL.md` is the entry point), or add the files to a Project and
  paste `prompts/claude-project-instructions.md` as project instructions.
- **ChatGPT (Custom GPT):** paste `prompts/chatgpt-custom-gpt-instructions.md`
  into Instructions; upload `SKILL.md`, `references/*.md`, and
  `data/agencies-lite.json` as Knowledge files. Enable web browsing so it
  can recheck sources live.
- **Gemini (Gem):** paste `prompts/gemini-gem-instructions.md`; attach the
  reference/data files if your Gem supports uploads, otherwise paste
  `references/rules.md` + `references/known-lookalikes.md` into the prompt.
- **Any other AI / plain chat:** paste `prompts/system-prompt.txt`, then
  attach or paste the reference files. Even the system prompt alone
  carries the hard rules; the data file adds agency lookup.
- **Developers:** `scripts/lookup.py "KMD"` searches the agency data.
  Full app code: https://github.com/sholome-gif/is-it-kosher ·
  Live app: https://is-it-kosher.netlify.app

## Contents
- `SKILL.md` — skill entry point (frontmatter + workflow + hard rules)
- `references/` — rules, sources/status, seal reading, lookalikes,
  modifiers/products, answer format
- `data/` — agencies-lite (1,457 rows), non-hechsher symbols,
  recommended-list index, Kof-K Pas Yisroel companies,
  alcohol/Slurpee list summaries (source + expiry; rows not bundled)
- `prompts/` — ready-to-paste instructions per platform + research prompt
- `examples/examples.md` — worked examples
- `scripts/lookup.py` — offline agency lookup

## Caveats (read before sharing wider)
- Monitored beta; accuracy not proven for general release. A wrong
  "Recommended" is the dangerous error — the rules bias to Check needed.
- Statuses change. Data snapshot Dec 2026; recheck the named source.
- Bundled data is third-party sourced (cRc, Kosharot, TorahIndex, agency
  sites, anonymized community rulings). Some sources have not granted
  redistribution permission (Kosharot declined Dec 21, 2026; OU/Ministry
  pending). Share for review/help; clear licensing before commercial or
  wide public redistribution. No license is granted by this pack.
- This pack does not replace a rabbi. Verdict policy/wording still needs
  named rabbinic sign-off before public launch.


## Install in Claude
1. Go to Releases, download the latest `is-it-kosher.skill`.
2. In Claude: claude.ai/plugins → Add → Upload plugin → choose the file.
3. To update: download the new release, then open the skill's ⋯ menu → Upload new version.

Monitored beta — not a substitute for asking your rabbi.
