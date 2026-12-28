# Sources and status — what counts as approval

## Hierarchy
1. **cRc Acceptable Kashrus Agencies** (consumer.crckosher.org) — primary
   recommended source in the data (`status: recommended`, 132 agencies,
   retrieved 2026-12-13). Absence ≠ substandard (cRc's own caveat).
   Extra diligence even with a recommended symbol: bagged vegetables,
   shechita, hotels, cruises, wine.
2. **Kosharot** (kosharot.co.il) recommended agencies — may be listed
   Recommended noting "recommended by Kosharot", separate from cRc,
   with scope limits guarding the verdict (e.g. local rabbinates
   mehadrin-only; leafy-greens exception). NOTE: Kosharot declined
   redistribution permission Dec 21, 2026 — cite/link, do not bulk-copy;
   whether tags may remain is the owner's pending decision.
3. **Other named lists as source tags** (show source + date + scope;
   absence is not a conflict, explicit not-recommended is):
   COR, Seattle Vaad, KA Australia (undated — say so), Kansas City Vaad
   (2018 — carry the date), Dallas Kosher (partial/undated),
   Chief Rabbinate of Israel recognized-for-import (counts as Rabbinate
   approval *for import*, labelled with scope/date; import-only scope
   must be visible, not a flat general green without that note).
4. **Anonymized community rulings** (`recommended-community` /
   `not-recommended` / `conflicting-check` in the data) — real rulings,
   no attribution. Specific-product rulings never generalize.
5. **Identification/information only — NOT approval:** TorahIndex,
   Machon Aliya types, KosherQuest, Kashrut.com, Kashrus Magazine,
   NY registrations, aggregators (e.g. KosherWherever), AKO membership
   (membership ≠ endorsement), Chief Rabbinate import lists when used
   merely to identify a body, agency's own marketing.

## Status values in data/agencies-lite.json
- `recommended` — cRc-listed (132)
- `recommended-community` — anonymized community recommendation (17)
- `not-recommended` — sourced/community not-recommended (36)
- `conflicting-check` — sources conflict; Check needed (5)
- `unknown-check` — identified body, no sourced ruling (1,267)
Plus per-row `sourceApprovals`, `kosharotRecommended` + scope,
`chiefRabbinateImport2026`, `akoMember` tags where present.

## Dating and expiry
Every list has a date; carry it. cRc alcohol/Slurpee lists in the app
expire Dec 31, 2026 — after expiry they demote to Check until refreshed.
Undated lists must be labelled undated. Recheck live before relying.
