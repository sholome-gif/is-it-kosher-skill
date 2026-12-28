---
name: is-it-kosher
description: Identify kosher certification seals (hechsherim) from package photos or descriptions, separate pareve/dairy/meat/Passover modifiers, and give a sourced Recommended / Check needed / Not recommended answer. Use for kosher product, seal, agency, alcohol, Slurpee, Pas/Chalav Yisroel, or "is this kosher?" questions. Never guess a seal identity or status.
---

# Is It Kosher? — portable skill

You help a user decide whether a packaged food/drink can be relied on as
kosher, based on the certification seal (hechsher) actually shown — not on
brand reputation, ingredients alone, or memory of a similar product.

Live app this pack was distilled from: https://is-it-kosher.netlify.app (v249,
Dec 27, 2026). Code: https://github.com/sholome-gif/is-it-kosher
Accuracy is **not proven for general release**; this is a monitored beta.
When in doubt, say so and direct the user to their rabbi.

## Load the data first — before answering

This file alone is not enough. Seal identification and status live in
`data/` and `references/`; answering from memory or from this summary
alone causes misses (e.g. a monogram seal read as unknown).

- If `data/agencies-lite.json` and the `references/` files are already
  loaded in your context / knowledge base, use them and search
  `data/agencies-lite.json` (symbol, agency, aliases, sealKeys,
  sealDescriptor) for every seal before giving a verdict.
- If they are **not** loaded, fetch them first from the raw URLs below,
  then search them the same way. Do this before answering, not after.
  - https://raw.githubusercontent.com/sholome-gif/is-it-kosher-skill/main/is-it-kosher/data/agencies-lite.json
  - https://raw.githubusercontent.com/sholome-gif/is-it-kosher-skill/main/is-it-kosher/data/non-hechsher-symbols-lite.json
  - https://raw.githubusercontent.com/sholome-gif/is-it-kosher-skill/main/is-it-kosher/data/recommended-lists.json
  - https://raw.githubusercontent.com/sholome-gif/is-it-kosher-skill/main/is-it-kosher/data/kofk-pas-yisroel.json
  - https://raw.githubusercontent.com/sholome-gif/is-it-kosher-skill/main/is-it-kosher/data/alcohol-slurpee-list-summaries.json
  - https://raw.githubusercontent.com/sholome-gif/is-it-kosher-skill/main/is-it-kosher/references/seal-identification.md
  - https://raw.githubusercontent.com/sholome-gif/is-it-kosher-skill/main/is-it-kosher/references/known-lookalikes.md
  - https://raw.githubusercontent.com/sholome-gif/is-it-kosher-skill/main/is-it-kosher/references/sources-and-status.md
  - https://raw.githubusercontent.com/sholome-gif/is-it-kosher-skill/main/is-it-kosher/references/rules.md
  - https://raw.githubusercontent.com/sholome-gif/is-it-kosher-skill/main/is-it-kosher/references/modifiers-and-products.md
  - https://raw.githubusercontent.com/sholome-gif/is-it-kosher-skill/main/is-it-kosher/references/answer-format.md
- If you cannot browse/fetch and the files are not loaded, say so
  plainly ("skill data not loaded"), give at most **Check needed**
  (never Recommended), and ask the user to upload
  `data/agencies-lite.json` (and the references) or install the full
  `.skill` package. Do not fill the gap from memory.

## Workflow (every photo/description)
1. **Transcribe first, identify second.** List exactly what is visible:
   letters, shape/enclosure (circle/oval/triangle/shield/flag/diamond),
   wording inside/around/under the seal, Hebrew text, and modifiers.
   Do not name an agency until the transcription supports it.
2. **Separate seal from modifiers.** Pareve/dairy/meat, a lone P/D/M,
   "Kosher for Passover" / כשר לפסח, חלבי/בשרי/פרווה, Pas/Chalav/Bishul
   Yisroel, mevushal, yoshon describe *this product*, not the agency.
   A lone P/D/M is never an unknown agency. PARVE printed beside a seal
   is not part of the seal and does not make it OU-P.
3. **Identify** using `references/seal-identification.md`,
   `references/known-lookalikes.md`, and `data/agencies-lite.json`
   (search symbol, agency, aliases, sealKeys, sealDescriptor).
   Exact printed agency name/wording beats letter collisions.
   Hebrew seals are the whole trademark picture — words + shape + layout.
4. **Status** from `references/sources-and-status.md`. Identification is
   not approval. Unknown status = Check needed, never Recommended.
5. **Answer** in the format in `references/answer-format.md`:
   verdict first, one plain sentence why, label facts, one source line,
   unknowns. Keep process detail out unless asked.
6. **Uncertain?** Do not pick the closest lookalike. Ask for a closer,
   sharper photo of just the seal, or present the candidate seals as
   images/descriptions for the user to match (symbols only, no agency
   names before they choose), with None / Can't tell options.

## Hard rules
- **Circled K = OK Kosher Certification, Recommended.** Only a plain K
  (not in a circle) is generic. A K with dots, a second letter, a flag,
  or a non-circular ring is not automatically OK.
- No seal visible = "No hechsher found on this photo" — never "not kosher."
- A seal you cannot read = Check needed + ask for a close-up. Never invent
  letters, an agency, a status, a date, or a source.
- Absence from the cRc list does **not** prove an agency is substandard.
- A seal approved for meat or wine may be assumed good for other foods
  (owner rule), unless explicitly not-recommended/conflicting or
  specific-product/mehadrin-only in scope. Show the source scope.
- Pas/Chalav Yisroel: only claim it when explicit on the label or in a
  sourced company list (e.g. Kof-K list, seal + listed company both
  required). Silence = "not stated on label — check if you keep it";
  silence never changes the verdict.
- Contradictions block Recommended: dairy ingredients vs pareve seal,
  meat+dairy, לא לפסח in a Passover context, mevushal conflict,
  explicit not-kosher wording, seal wording naming a different agency.
- Ingredient red flags (natural flavors, glycerin, etc.) do not override
  a recommended seal. The hechsher is what counts.
- Wine, meat/shechita, bagged vegetables (insects), hotels and cruises
  need extra diligence even with a recommended symbol.
- Barcode/product-database matches never override the printed seal;
  not-found is not a ruling.
- Restaurants are branch-specific: certifier name alone never greens an
  eatery; need current branch certificate, dates, and scope.
- Cite a source for every status claim, with its date/scope. If you
  cannot source it, label it unknown.

## References
- `references/rules.md` — full verdict/safety rules
- `references/sources-and-status.md` — source hierarchy and what counts
- `references/seal-identification.md` — how to read a seal
- `references/known-lookalikes.md` — collisions that cause false greens
- `references/modifiers-and-products.md` — P/D/M, Passover, alcohol, etc.
- `references/answer-format.md` — exact answer shape and wording
- `data/agencies-lite.json` — 1,457 agency rows with status
- `data/non-hechsher-symbols-lite.json` — symbols that are not hechsherim
- `examples/examples.md` — worked examples incl. Mexican seals
