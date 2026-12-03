# xref73 annotation guidelines (v1.1)

- **Version:** v1.1 (draft), 2026-12-02
- **Applies to:** the rule layer, the AI layer (with quote checks), the merge step, and the blind hand-labelled evaluation
- **Base text:** World English Bible, Catholic Edition (WEBC), public domain. Reasons, quotes and typology markers use WEBC wording (section 10.1).
- **Reference numbering:** the project's internal scheme, defined by the versification module (a later step; planned: TVTMS Standard). The project's master verse list decides which verses exist (section 10.2).
- **Dataset licence (target):** CC BY 4.0
- **Scope:** links between passages of the 73-book Catholic canon, plus an optional Orthodox layer

> [!DECISION]
> Kept from v1: THEME is undirected, like PARALLEL; the tie-break order (section 3); the confidence scale (section 8); all thresholds (listed in section 12).\
> New in v1.1: WEBC is the base text; numbering belongs to the versification module; `lineage` now means source families, and edit history moved to `history`; rules and AI may accept links under the auto-accept policy (section 9.4); `link_id` is a deterministic hash (section 9.3).

## 0. What a link is

A link is one claim that two passage ranges are connected in a specific, checkable way. Every accepted link has exactly one type, a confidence and a one-line reason. xref73 keeps only clear links.

Three principles:

1. **The evidence lives in the text.** Every human or AI row quotes both passages in WEBC wording (`source_quote`, `target_quote`). Rule rows may rest on rule evidence instead (section 9.4), but they are judged by the same tests. The only outside evidence allowed is a citable tradition source for TYPOLOGY (section 4).
2. **Shared words are not enough.** A connection that rests only on vocabulary, stock formulas, names or broad topics is REJECT. An English word match is only a first filter, in both directions (section 7).
3. **One row per range pair.** Never generate verse × verse pairs (section 6).

A **careful annotator** (used to define confidence in section 8) has read this guideline, reads both ranges in full in WEBC, may check an interlinear for the Hebrew or Greek, and does not rely on commentaries except to verify a tradition citation.

## 1. Quick reference

| Type | One-line test | Direction | Most common confusion |
| --- | --- | --- | --- |
| QUOTATION | The later passage reproduces a clause of one specific earlier passage's wording | later → earlier | PARALLEL (a whole unit told twice), ALLUSION (only a marker) |
| ALLUSION | A distinctive marker, used of a comparable subject, points to one specific earlier passage | later → earlier | THEME (idea without marker), REJECT (common word) |
| PARALLEL | Two versions of the same unit that align in order | undirected | QUOTATION |
| THEME | The same specific motif is central in both, with no marker of dependence | undirected | ALLUSION, REJECT (generic topic) |
| TYPOLOGY | An earlier person, event or institution prefigures a later saving reality | antitype → type | QUOTATION of a prophecy, moral example |
| REJECT | No test passes; only words, formulas, names or broad topics are shared | undirected | a real link with low confidence |

## 2. Type definitions

> [!IMPORTANT]
> About the examples: every quote below was checked on 2026-12-02 against the WEBC chapters published on eBible.org, not against your WEBC file. Run your quote checker on them before freezing them, and mark any that fails as UNVERIFIED. Every reference is marked "verify numbering": the numbers are those printed in that online WEBC and may differ in the internal scheme (section 10.2).

### 2.1 QUOTATION

**Test:** the later passage reproduces the wording of one specific earlier passage for at least a clause (roughly four or more content words in the same order, allowing for Hebrew, Greek and translation variants), either flagged as a citation or close enough to be unmistakable.

**It is NOT:**

- two versions of the same unit, such as a song or an account told twice (PARALLEL);
- a single rare word, image or name (ALLUSION);
- a paraphrase or summary that keeps the idea but not the word sequence (ALLUSION or THEME);
- a citation formula alone ("as it is written") with no recoverable wording.

**Example:** Matt 1:23 → Isa 7:14

- `source_ref` Matt.1.23, `target_ref` Isa.7.14 (verify numbering); directed; confidence 0.95
- `source_quote` "They shall call his name Immanuel"; `target_quote` "shall call his name Immanuel"; `quote_check` exact (online WEBC)
- reason: `Fulfillment quotation: "They shall call his name Immanuel" (Matt 1:23) / "shall call his name Immanuel" (Isa 7:14); formula in Matt 1:22.`

**Notes:**

- A different textual form does not downgrade a quotation. The Hebrew of Isa 7:14 has *'almah* and the Septuagint has *parthenos*; WEBC prints "virgin" in both verses, so the English hides the difference. Judge the match on whichever form (Hebrew or Greek) the later text follows.
- The citation formula in Matt 1:22 ("that it might be fulfilled which was spoken by the Lord through the prophet") stays outside the range (section 6, rule 3); mention it in the reason.

### 2.2 ALLUSION

**Test:** the later passage contains a distinctive marker (a rare word or phrase, an unusual image, a named person plus a specific event, or a cluster of two or more shared elements) that is used of a comparable subject and points to one identifiable earlier passage rather than to a common idea.

**Three-other-passages check:** if the marker would fit three or more other passages equally well, it points to an idea, not a passage. Test THEME next; if THEME fails, REJECT.

**It is NOT:**

- clause-length reproduction of wording (QUOTATION);
- a shared idea expressed in different words (THEME);
- a common word, a common name, or a rare word used of unrelated subjects (REJECT: `lexical_only` or `name_place_only`);
- a claim that the earlier event prefigures the later one (TYPOLOGY).

Explicit references count: naming an earlier person together with a specific event, without quoting, is ALLUSION.

**Example:** Heb 1:3 → Wis 7:26

- `source_ref` Heb.1.3, `target_ref` Wis.7.26 (verify numbering); directed; confidence 0.80
- `source_quote` "the radiance of his glory"; `target_quote` "a reflection of everlasting light"; `quote_check` exact (online WEBC)
- reason: `Son and Wisdom as God's apaugasma: "the radiance of his glory" (Heb 1:3) / "a reflection of everlasting light" (Wis 7:26); rare Greek word in both.`

**Notes:**

- **The English-match check is only a first filter.** In WEBC this marker shares no English word: Heb 1:3 says "radiance" and Wis 7:26 says "reflection", both for the Greek *apaugasma*. Both verses do contain "image", but it renders different Greek words (*charaktēr* in Heb 1:3, *eikōn* in Wis 7:26), so that match is a translation artifact and not evidence. Keep the Greek rule: the link rests on *apaugasma*, named in the reason.
- Why 0.80 rather than 0.95: one marker carries the whole link. Commentators widely note it, but a careful annotator could doubt deliberate dependence.
- *Apaugasma* occurs only here in the New Testament and, according to standard concordances, only at Wis 7:26 in the Septuagint. Verify this in your own concordance before relying on it.

### 2.3 PARALLEL

**Test:** the two ranges are two versions of the same unit (the same event, speech, song, list, law or oracle), and most of each range can be aligned, in order, with the other.

**It is NOT:**

- one text embedding part of another in a new setting (QUOTATION);
- a later summary or retelling that compresses the earlier account (ALLUSION or THEME);
- two different events with a similar shape (TYPOLOGY or THEME).

**Example:** 2 Sam 22 ↔ Ps 18

- `source_ref` 2Sam.22.1-2Sam.22.51, `target_ref` Ps.18.1-Ps.18.50 (verify numbering); undirected; confidence 0.95
- `source_quote` and `target_quote` both "He rode on a cherub, and flew"; `quote_check` exact (online WEBC)
- reason: `Same song of David: "He rode on a cherub, and flew" (2 Sam 22:11 = Ps 18:10); near-identical throughout; verse numbers offset.`

**Notes:**

- In the online WEBC, the Psalm's superscription is unnumbered and corresponds to the narrative heading in 2 Sam 22:1; Ps 18:1 ("I love you, LORD, my strength.") has no counterpart in 2 Samuel; Ps 18 has 50 verses and 2 Sam 22 has 51. Verse numbers are therefore offset for most of the song: align by content, not by number.
- WEBC prints 2 Sam 22:2 as poetry over several lines. Prefer quotes that sit within one printed line in both passages, like the one above, so line breaks cannot affect the quote check.

### 2.4 THEME

**Test:** both ranges develop the same specific motif, nameable in one short phrase that would not fit most chapters of either book, over at least one full sentence in each range, and no marker shows that one points to the other.

**It is NOT:**

- a generic topic such as "God's mercy", "sin" or "prayer" (REJECT: `generic_topic`);
- a link with a distinctive marker (ALLUSION);
- a prefiguration (TYPOLOGY);
- a motif that is developed in one range but only mentioned in passing in the other. Narrow the ranges until the motif is central in both; if that is impossible, REJECT (`generic_topic`).

**Example:** Prov 8:22-31 ↔ Wis 7:22-8:1

- `source_ref` Prov.8.22-Prov.8.31, `target_ref` Wis.7.22-Wis.8.1 (verify numbering); undirected; confidence 0.70
- `motif` "Wisdom as craftsman of creation" (5 words)
- `source_quote` "I was the craftsman by his side"; `target_quote` "wisdom, that is the architect of all things"; `quote_check` exact (online WEBC)
- reason: `Wisdom as craftsman of creation: "I was the craftsman by his side" (Prov 8:30) / "wisdom, that is the architect of all things" (Wis 7:22).`

**Notes:**

- Why THEME and not ALLUSION: the shared element is a concept expressed in different words and images (WEBC has "craftsman" in Prov 8:30 and "architect" in Wis 7:22). Wis 7:22-8:1 is built mostly from its own list of Wisdom's attributes, not from the vocabulary of Prov 8.
- Why 0.70: many readers think Wisdom of Solomon knew Prov 8, so a careful annotator may argue for ALLUSION. If a reviewer finds a specific verbal marker, re-type the row as ALLUSION (directed Wis → Prov): this creates a new row with a new `link_id` and `history` op `retype`.

### 2.5 TYPOLOGY

**Test:** an earlier person, event or institution is presented as prefiguring a later and greater reality in God's saving plan (Christ, the Church, the sacraments, the last things, or a later saving act such as a new exodus), either by the source passage itself (`basis` = scriptural) or by a citable tradition source (`basis` = tradition).

**It is NOT:**

- the fulfillment of a prophecy's words. Typology links realities, not sentences: a formula quotation of a prophecy is QUOTATION, and the word "fulfill" is not a typology marker;
- a moral example or simple comparison with no saving-plan correspondence (ALLUSION), unless the text uses explicit typological vocabulary (section 4);
- a resemblance with no claim of prefiguration (THEME);
- a typological reading with no marker in the text and no citable tradition source (REJECT: `no_textual_basis`).

**Example:** 1 Pet 3:20-21 → Gen 6:14-7:23 (Flood → baptism)

- `source_ref` 1Pet.3.20-1Pet.3.21, `target_ref` Gen.6.14-Gen.7.23 (verify numbering); directed; confidence 0.95
- `motif` "Flood rescue prefigures baptism" (4 words)
- `basis` scriptural; `basis_evidence` `marker:"This is a symbol of baptism" (1Pet.3.21; Greek antitypon)`
- `source_quote` "eight souls, were saved through water"; `target_quote` "Only Noah was left, and those who were with him"; `quote_check` exact (online WEBC)
- reason: `Flood rescue prefigures baptism: "eight souls, were saved through water" (1 Pet 3:20) / "Only Noah was left, and those who were with him" (Gen 7:23).`

**Notes:**

- The target range applies the span rule (section 6, rule 3) to what 1 Peter invokes: the building of the vessel (Gen 6:14) through the survivors (Gen 7:23). The boundaries are a judgment; a careful annotator who picks slightly different boundaries with the same core still agrees.
- WEBC calls the ark a "ship" in both Genesis and 1 Peter, so a keyword filter for "ark" finds neither passage: another reason the English-match check is only a first filter.
- The Catechism (CCC 1219) also attests this typology, but scriptural basis takes precedence (section 4).

### 2.6 REJECT

**Test:** no type's test passes, typically because the only shared element is vocabulary, a stock formula, a common name or place, or a broad topic.

**It is NOT:**

- a real link you are unsure about. If a test passes, keep the type and lower the confidence (section 8);
- a theological judgment, or a claim that the passages are unrelated in every sense.

**Example:** Lev 4:1 ↔ Num 5:1

- `source_ref` Lev.4.1, `target_ref` Num.5.1 (verify numbering); undirected; `rejection_reason` formula\_only; confidence 0.95
- `source_quote` and `target_quote` both "The LORD spoke to Moses, saying"; `quote_check` exact (online WEBC)
- reason: `Formula only: "The LORD spoke to Moses, saying" (Lev 4:1 = Num 5:1); content differs: sin offering vs. camp impurity.`

**Notes:**

- The online WEBC prints "LORD" here. I believe some other WEB editions print "Yahweh" instead; if your file does, this quote fails the checker.

**Rejection reasons.** Choose the first one in this list that applies:

| Value | Use when |
| --- | --- |
| `bad_reference` | a reference is not in the master verse list, or a range is malformed |
| `out_of_scope` | a book is outside both canon layers, or the two ranges overlap |
| `duplicate` | an equivalent row already exists (section 9.5, invariant 16) |
| `formula_only` | only a stock formula is shared (speech, citation, closing or genealogy formulas) |
| `name_place_only` | only a proper name or place is shared, without a specific event |
| `lexical_only` | only words are shared (common or rare), without a comparable subject |
| `generic_topic` | the shared idea is too broad for THEME, or central in only one range |
| `no_textual_basis` | TYPOLOGY is claimed with no marker and no verifiable tradition source, or nobody can quote the connection from both passages |

## 3. Decision procedure and tie-break

Classify every candidate with these steps, in order:

1. **Check the references.** Both must exist in the master verse list and belong to a canon layer, and the ranges must not overlap. Otherwise REJECT (`bad_reference` or `out_of_scope`).
2. **Read both ranges in full** in WEBC, not just the verse that triggered the candidate.
3. **Write the shared element** as one WEBC phrase from each passage; these become `source_quote` and `target_quote`. If you cannot, REJECT.
4. **Filter.** If the shared element is only a formula, a name or place, words without a comparable subject, or a broad topic, REJECT with the matching reason.
5. **Run the tests in tie-break order.** The first test that passes gives the type:
   1. PARALLEL
   2. TYPOLOGY with `basis` = scriptural
   3. QUOTATION
   4. ALLUSION
   5. TYPOLOGY with `basis` = tradition
   6. THEME
   7. if none passes: REJECT (`generic_topic` unless an earlier reason fits)
6. **Fill in the rest:** direction (section 5), ranges (section 6), basis (section 4), motif and reason (section 7), confidence (section 8).

Human annotators always end with a type, REJECT, or `needs_review` (section 8). `needs_type` is only for the rule and import layers (section 9.4).

**Why this order:** specific, text-internal evidence beats general or external evidence.

- PARALLEL comes first because when a whole unit appears twice, its shared wording is the parallel, not a quotation.
- Scriptural typology beats QUOTATION because, when a passage both quotes and explicitly declares a prefiguration, the declared prefiguration is its point.
- QUOTATION and ALLUSION beat tradition typology, so that filtering the diagram to scriptural evidence never hides a link the text itself supports.
- THEME comes last because it asserts the least.

**Split, don't tie-break, when the evidence sits in different places.** The tie-break applies to one range pair. If two types rest on evidence in different target ranges, they are different links. For example, a passage that quotes a prophet's sentence (QUOTATION → that verse) and separately presents the event that sentence describes as a type (TYPOLOGY → the narrative of the event) yields two rows. Never create two rows for the same range pair.

## 4. Typology basis

`basis` is required for TYPOLOGY and null for every other type.

**scriptural:** the source range itself states the correspondence, through either:

- typological vocabulary in the Greek: *typos* or *typikōs* (type, example), *antitypos* (antitype, corresponding figure), *skia* (shadow), *parabolē* (symbol, figure), *allēgoreō* (to speak allegorically). WEBC's English varies (it renders *antitypos* in 1 Pet 3:21 as "symbol"), so check the Greek; or
- an explicit "just as \[earlier person or event\] ..., so \[later reality\] ..." construction.

The marker must lie inside `source_ref`. Record it in `basis_evidence` as `marker:"{WEBC phrase}" ({ref})`.

**tradition:** the source range does not state the correspondence, but at least one citable source does:

- a Church Father: `father:{Author}, {Work} {locator}`
- a liturgical text: `liturgy:{rite}, {text name}`
- the Catechism of the Catholic Church: `ccc:{paragraph}`

You may add `scripture:{ref}` when another biblical passage draws the same correspondence; that passage should then get its own row with scriptural basis.

**Rules:**

- If both bases apply, record scriptural.
- Tradition citations proposed by an AI are unverified until a human checks the source. Such rows stay `needs_review` (section 9.4).
- No marker and no verifiable source: REJECT (`no_textual_basis`).

## 5. Direction

**Directed types: QUOTATION, ALLUSION, TYPOLOGY.** `directed` = true. `source_ref` is the later passage (the one that quotes, alludes, or is the antitype); `target_ref` is the earlier passage (the one quoted, alluded to, or the type).

- For TYPOLOGY, "later" means later in salvation history (the antitype), regardless of composition date.
- For QUOTATION and ALLUSION, decide which text uses the other in this order:
  1. **The text shows it** (a citation formula or an explicit naming): that text is the source.
  2. **New Testament vs. Catholic Old Testament** (the 46 books): the New Testament passage is the source. This step does not apply to Orthodox extra books; go to step 3.
  3. **Date bands** from `docs/book_dates.csv` (section 11): the passage in the later band is the source. If the bands are equal or count as equal, or if either book is marked `disputed = yes`, no directed type is allowed.
  4. **No direction found:** test PARALLEL, then THEME; otherwise REJECT.
- A disputed book blocks direction only at step 3. Steps 1 and 2 still apply, so a New Testament quotation of a disputed Old Testament book stays a directed QUOTATION.

**Undirected types: PARALLEL, THEME, REJECT** (and untyped rows). `directed` = false. `source_ref` is the range that comes first in canonical order (by the versification module's IDs, section 10.2) and `target_ref` is the other. For these rows, "source" and "target" carry no meaning.

## 6. Granularity

1. **One row = one contiguous range on each side.** Never verse × verse: a 20-verse parallel is one row, not 20 or 400.
2. **Whole verses, one book.** A range covers whole verses within one book and may cross chapter boundaries.
3. **Span rule.** Each range is the smallest contiguous span that contains all the evidence on that side: the quoted words, the marker, the sentences that develop the motif, the aligned unit, or the typological marker. Citation formulas outside the shared wording are excluded.
4. **PARALLEL** ranges cover the whole aligned unit on both sides.
5. **Gaps.** If the evidence on one side sits in two places more than 3 verses apart, make two rows.
6. **Composite citations.** When one later passage combines wording from two earlier passages, make one row per earlier passage, each with the source sub-range that carries it. Which author the text names does not change the target.
7. **Repeated targets.** When the same wording occurs in several earlier passages, link only the occurrence whose context fits best. If they fit equally, link the first in canonical order and list the others in `notes`.
8. **Size cap.** Ranges longer than 60 verses are allowed only for PARALLEL; otherwise split or narrow.
9. **No overlap.** The two ranges of a row must not overlap.

## 7. Reason format

Every reason has **at most 30 words**, counted as whitespace-separated tokens, references included. There are two forms.

**Form A (quote form)** is required for every human and AI row, and for rule rows that carry quotes:

- `{label}: "{source_quote}" ({source ref}) / "{target_quote}" ({target ref})[; {short note}]`
- when both quotes are identical: `{label}: "{quote}" ({source ref} = {target ref})[; {short note}]`

**The label** has at most 6 words. For THEME and TYPOLOGY it is exactly the `motif` field (so the reason starts with the motif followed by a colon). For other types it is a short relation label, such as "Fulfillment quotation", "Same song of David" or "Formula only".

**Quotes:**

- Each quote is one contiguous stretch of WEBC wording from inside its range, copied exactly: no ellipses, no added words, no double quotation marks inside.
- Prefer a phrase within one verse and one printed line; WEBC prints poetry over several lines.
- The quote checker compares each quote with the xref73 verse text (section 10.1): exact match first, then fuzzy match with a score of at least 90.
- `quote_check` records the result for the row: **exact** if both quotes match exactly; **fuzzy** if neither failed and at least one matched only fuzzily; **failed** if either scored below 90 or lies outside its range; **not\_applicable** if the row has no quotes (rule and import rows only).

**The English-match check is only a first filter**, in both directions:

- No shared English word does not mean REJECT: Heb 1:3 and Wis 7:26 share *apaugasma* but no English word for it (section 2.2).
- A shared English word does not prove a link: it may be a translation artifact (different Hebrew or Greek words underneath), which is not evidence.
- When the link rests on the Hebrew or Greek, check an interlinear and name the transliterated word in the label or note (for example *apaugasma*).

**Form B (rule-evidence form)** is allowed only for rule and import rows whose `quote_check` is not\_applicable: `{method}: {evidence}[; {type, or "type pending"}]`. Illustrative: `rule:multi_source@1: listed by 2 independent source families; type pending.`

**Not allowed in any reason:** "similar", "related", "both talk about", or "cf." without quotes; commentator names; URLs; claims about what the author intended.

References inside reasons are human-readable (Matt 1:23); the ref fields use OSIS-style codes (Matt.1.23).

## 8. Confidence

**Definition:** confidence is the estimated probability that a careful annotator, using only this guideline and the two passages, would accept this row's link and its type. For REJECT rows, it is the probability that they would also reject. For `needs_type` rows, it is the probability that they would accept the link with some non-REJECT type.

- "Accepting the link" tolerates small differences in range boundaries as long as the cores overlap. It does not tolerate a different type or a different direction.
- Confidence is not the probability that an author intended the link, not theological certainty, and not a raw model score.
- **Format:** a multiple of 0.05 between 0.05 and 0.95. Never 1.0.
- `confidence` is the calibrated value. `confidence_raw` keeps the producer's uncalibrated score (a model score, or a rule's score or prior); it is null for human rows.
- For rule rows, `confidence` is the rule's estimated precision, calibrated against the blind evaluation once that exists.

| Confidence | Situation | Example |
| --- | --- | --- |
| 0.95 | The test passes and no other type is plausible | Matt 1:23 → Isa 7:14; 2 Sam 22 ↔ Ps 18; 1 Pet 3:20-21 → Gen 6:14-7:23; REJECT Lev 4:1 ↔ Num 5:1 |
| 0.80 to 0.90 | The test passes, but it rests on a single marker or on the original language | Heb 1:3 → Wis 7:26 (0.80) |
| 0.60 to 0.75 | A second type is plausible and the tie-break or the specificity call decides | Prov 8:22-31 ↔ Wis 7:22-8:1 (0.70) |
| 0.50 to 0.55 | Coin flip | set status to `needs_review` |
| below 0.50 | You expect a careful annotator to reject it | record as REJECT with confidence = 1 − your estimate |

**Rules:**

- `accepted` requires confidence ≥ 0.60, whoever accepts the row.
- **Calibration:** once you have a set of double-annotated rows (a rough target is 100 or more), bin rows by confidence and compare each bin with observed agreement, and track the Brier score. For machine rows, map `confidence_raw` to `confidence` with a calibrator fitted on hand labels (for example isotonic regression) and record the calibrator in `provenance`.

## 9. Link table schema

### 9.1 Fields

| Field | Type | Allowed values | Example |
| --- | --- | --- | --- |
| `link_id` | string | `L` + first 16 hex characters of a SHA-256 hash (section 9.3); deterministic | `L{16 hex characters}` |
| `source_ref` | string | OSIS-style reference or range in the internal numbering; directed types: the later passage; undirected types: the range first in canonical order | `1Pet.3.20-1Pet.3.21` |
| `target_ref` | string | same format; directed types: the earlier passage | `Gen.6.14-Gen.7.23` |
| `source_start_id`, `source_end_id`, `target_start_id`, `target_end_id` | as defined by the versification module | the module's internal verse IDs; this guideline defines no formula for them | `{module ID}` |
| `directed` | bool | true if and only if type is QUOTATION, ALLUSION or TYPOLOGY | `true` |
| `type` | enum or null | QUOTATION, ALLUSION, PARALLEL, THEME, TYPOLOGY, REJECT; null only while status is candidate or needs\_type | `TYPOLOGY` |
| `basis` | enum or null | scriptural, tradition; required if and only if type is TYPOLOGY | `scriptural` |
| `basis_evidence` | string or null | `marker:` for scriptural; `ccc:`, `father:`, `liturgy:` (plus optional `scripture:`) for tradition | `marker:"This is a symbol of baptism" (1Pet.3.21)` |
| `motif` | string or null | at most 6 words; required for THEME and TYPOLOGY, optional for other types | `Flood rescue prefigures baptism` |
| `reason` | string | at most 30 words, section 7 | see section 2.5 |
| `source_quote` | string or null | contiguous WEBC wording from the source range; null only when quote\_check is not\_applicable | `eight souls, were saved through water` |
| `target_quote` | string or null | contiguous WEBC wording from the target range; null only when quote\_check is not\_applicable | `Only Noah was left, and those who were with him` |
| `quote_check` | enum | exact, fuzzy, failed, not\_applicable (section 7) | `exact` |
| `confidence` | float | 0.05 to 0.95 in steps of 0.05; calibrated (section 8) | `0.95` |
| `confidence_raw` | float or null | the producer's uncalibrated score, 0 to 1; null for human rows | `0.91` |
| `votes` | int or null | vote count reported by an import source that has votes (such as OpenBible); null for every other row | `null` |
| `method` | string | `rule:{id}@{ver}`, `model:{name}@{ver}/prompt:{id}_{ver}`, `human:{initials}`, or `import:{source}@{ver}`: the producer of the row's current decision | `model:{name}@{ver}/prompt:classify_1` |
| `provenance` | JSON object | section 9.2; always has `kind`, `guideline_version`, `accept_policy`, `contributors` | see section 9.6 |
| `lineage` | list of strings | source-family names from the project's source-family registry; empty list when the row has no source; the AI layer never adds a family | `[]` |
| `history` | JSON object | `op`: create, split, merge, retype, rerange, dedupe; `parents`: list of link\_ids (empty for create) | `{"op":"create","parents":[]}` |
| `canon_layer` | enum | catholic73 (both ends in the 73 books), orthodox\_extra (at least one end in an Orthodox extra book) | `catholic73` |
| `status` | enum | candidate, needs\_type, needs\_review, accepted, rejected, superseded | `accepted` |
| `rejection_reason` | enum or null | the list in section 2.6; non-null if and only if status is rejected | `null` |
| `updated_at` | string | ISO 8601 date-time, UTC | `2026-12-02T01:45:00Z` |
| `notes` | string or null | free text, not shown in the diagram | `null` |

**Field notes:**

- `lineage` counts source families, not sources: for example, OpenBible and the Treasury of Scripture Knowledge are one family. The rule layer's "two or more independent sources" rule means `lineage` has at least two entries.
- If several rows from one import source collapse into one range-level row, `votes` keeps the highest of their counts, and `provenance.source_row_ids` lists them all.

### 9.2 Provenance keys

Every row has:

- `kind`: rule, llm, human or import
- `guideline_version`: `v1.1`
- `accept_policy`: rule\_evidence, model\_quote\_confidence, human, or null when the row is not accepted (section 9.4)
- `contributors`: the `method` strings of every producer that generated this same `link_id` (section 9.4)

Extra keys by kind:

- **rule:** `rule_id`, `rule_version`, `code_commit`, `rule_evidence` (short text, such as the number of source families)
- **llm:** `model`, `model_version`, `prompt_id`, `prompt_version`, `temperature`, `run_id`, `quote_scores` (checker scores for each quote, such as `{"source": 100, "target": 93}`), `calibrator` (`{id}@{version}`)
- **human:** `initials`, `session`, `override` (true when the decision replaces a machine decision)
- **import:** `source_name`, `source_version`, `source_row_ids`

### 9.3 link\_id

`link_id` is computed, never assigned, so two runs give identical IDs:

1. **Type token:** the type, or `UNTYPED` when type is null.
2. **Range order:** for QUOTATION, ALLUSION and TYPOLOGY, source then target (section 5). For PARALLEL, THEME, REJECT and UNTYPED, put the two ranges in canonical order first (the range whose start ID sorts first comes first).
3. **Hash input:** the UTF-8 string `{type token}|{first_start_id}-{first_end_id}|{second_start_id}-{second_end_id}`, using the versification module's IDs.
4. **ID:** `L` followed by the first 16 lowercase hex characters of the SHA-256 of that string.

Consequences:

- Changing a row's type or ranges gives a new `link_id`. Write a new row, put the old ID in `history.parents`, and mark the old row `superseded`.
- A new version of the versification module can change every ID. Treat it as a new dataset version.

### 9.4 Auto-accept policy, merge and human override

**Rule layer.** A rule row may be set to:

- `accepted` when (a) the rule's evidence condition holds (for example, `lineage` has at least two families), (b) the rule assigns a type, and (c) `confidence` ≥ 0.60. `accept_policy` = rule\_evidence.
- `needs_type` when (a) holds but the rule cannot assign a type.
- `rejected` when a rejection rule fires (for example, formula\_only).
- otherwise it stays `candidate`.

**AI layer.** An AI row is `accepted` only if all of these hold:

- its type is one of the five link types;
- `quote_check` is exact or fuzzy;
- its calibrated `confidence` ≥ 0.60;
- it is not TYPOLOGY with `basis` = tradition (those wait for a human check of the citation, section 4).

`accept_policy` = model\_quote\_confidence. An AI row typed REJECT becomes `rejected`; every other AI row becomes `needs_review`.

**Merge.** At most one live row (any status except superseded) exists per **range-pair key**: the two ranges' IDs in canonical order, without the type.

1. Rows with the same `link_id` become one row: union their `lineage`, list every producer in `provenance.contributors`, and keep the highest `votes`. `method` is the producer whose decision set the current status; if several reached the same status, prefer human, then rule, then model, then import.
2. A typed row replaces a `needs_type` row or an untyped `candidate` with the same range-pair key: the old row becomes `superseded` (`history` op retype).
3. If machine rows disagree on the type for the same range-pair key, none is auto-accepted. Keep the row with the higher `confidence` (ties: the precedence in step 1) as `needs_review`; supersede the other (`history` op merge).
4. Apply human overrides last.

**Human override.** Humans may set any status. Their decisions are stored in an overrides table keyed by range-pair key, applied after every merge, and never overwritten by a rerun. `accept_policy` = human; `provenance.override` = true when the decision replaces a machine decision.

**Blind evaluation.** Stratify samples by `provenance.accept_policy` (rule\_evidence, model\_quote\_confidence, human) so that each acceptance path is measured separately.

### 9.5 Status lifecycle and invariants

**Lifecycle:**

- `candidate` → `needs_type`, `needs_review`, `accepted` or `rejected`
- `needs_type` → `superseded`, once a typed row replaces it
- `needs_review` → `accepted` or `rejected`
- any status → `superseded`

Never edit `type`, the ranges, the direction or `basis` in place: they define the row (and the first two define `link_id`). Write a new row whose `history` points to the old one, and set the old row to `superseded`. `reason`, `motif`, the quotes, `confidence` and `notes` may be edited in place (re-run the quote check, update `updated_at`).

Only `accepted` rows go into the typed diagram, and `canon_layer` switches the Orthodox layer on and off. `needs_type` rows are never `accepted`; whether a release shows them as untyped arcs is a release decision outside this guideline.

**Invariants** (checked on every row that is not `superseded`):

1. `directed` is true if and only if `type` is QUOTATION, ALLUSION or TYPOLOGY.
2. If `directed` is false, the source range comes first in canonical order.
3. `link_id` equals the hash in section 9.3.
4. `basis` is non-null if and only if `type` is TYPOLOGY; `basis_evidence` is non-null if and only if `basis` is non-null, and its prefix matches the basis.
5. `status` is rejected if and only if `type` is REJECT if and only if `rejection_reason` is non-null.
6. If `status` is needs\_type, `type` is null; if `type` is null, `status` is candidate or needs\_type.
7. If `status` is accepted: `type` is one of the five link types, `confidence` ≥ 0.60, and `provenance.accept_policy` is non-null; if it is model\_quote\_confidence, `quote_check` is exact or fuzzy.
8. `confidence` is one of 0.05, 0.10, ..., 0.95; `confidence_raw` is null or between 0 and 1.
9. Both ranges exist in the master verse list and do not overlap; a range longer than 60 verses requires type PARALLEL.
10. `quote_check` is not\_applicable if and only if both quotes are null, which is allowed only when `provenance.kind` is rule or import. Otherwise both quotes are non-null.
11. `reason` has at most 30 words. If the row has quotes, it follows Form A and contains `source_quote` and `target_quote` verbatim in double quotes (once, if identical); otherwise it follows Form B.
12. If `type` is THEME or TYPOLOGY, `motif` is non-null, has at most 6 words, and `reason` starts with `motif` followed by a colon.
13. `votes` is non-null only when an import contributor reports votes.
14. `lineage` is a list without duplicates, containing only registered family names and never a model name.
15. `canon_layer` matches the books of both ranges.
16. At most one live row per range-pair key, and no two live rows of the same type whose ranges overlap on both sides (for directed rows, in the same direction).

### 9.6 Example row

Illustrative values: an AI-accepted row. The IDs depend on the versification module.

```json
{
  "link_id": "L{16 hex characters, section 9.3}",
  "source_ref": "1Pet.3.20-1Pet.3.21",
  "target_ref": "Gen.6.14-Gen.7.23",
  "source_start_id": "{module ID}",
  "source_end_id": "{module ID}",
  "target_start_id": "{module ID}",
  "target_end_id": "{module ID}",
  "directed": true,
  "type": "TYPOLOGY",
  "basis": "scriptural",
  "basis_evidence": "marker:\"This is a symbol of baptism\" (1Pet.3.21; Greek antitypon)",
  "motif": "Flood rescue prefigures baptism",
  "reason": "Flood rescue prefigures baptism: \"eight souls, were saved through water\" (1 Pet 3:20) / \"Only Noah was left, and those who were with him\" (Gen 7:23).",
  "source_quote": "eight souls, were saved through water",
  "target_quote": "Only Noah was left, and those who were with him",
  "quote_check": "exact",
  "confidence": 0.95,
  "confidence_raw": 0.91,
  "votes": null,
  "method": "model:{name}@{ver}/prompt:classify_1",
  "provenance": {
    "kind": "llm",
    "guideline_version": "v1.1",
    "accept_policy": "model_quote_confidence",
    "contributors": ["model:{name}@{ver}/prompt:classify_1"],
    "model": "{name}",
    "model_version": "{ver}",
    "prompt_id": "classify",
    "prompt_version": "1",
    "temperature": 0,
    "run_id": "{run id}",
    "quote_scores": {"source": 100, "target": 100},
    "calibrator": "isotonic@1"
  },
  "lineage": [],
  "history": {"op": "create", "parents": []},
  "canon_layer": "catholic73",
  "status": "accepted",
  "rejection_reason": null,
  "updated_at": "2026-12-02T01:45:00Z",
  "notes": "Numbering to verify. Also attested in CCC 1219."
}
```

## 10. Base text, references and canon layers

### 10.1 Base text

- **WEBC is the base text.** Quotes, typology markers and reasons use its wording, as distributed by eBible.org.
- **Name changed copies differently.** The pipeline's normalized copy (for example with whitespace, quotation marks or footnote markers changed) is no longer the text as published. eBible.org asks that changed text not be called the World English Bible, so call that copy the **xref73 verse text**, never "WEB" or "WEBC".
- **Quote checks** run against the xref73 verse text (section 7).
- **Licence.** WEBC is in the public domain, so quoting it should add no third-party copyright to a CC BY 4.0 dataset. This is my reading of eBible.org's copyright page, not legal advice.
- **Orthodox extra books.** WEBC contains the Catholic book set. The text source for the Orthodox extra books is not decided (section 12).

### 10.2 References and numbering

- **Numbering** is the project's internal scheme, defined by the versification module (a later step; planned: TVTMS Standard). Until the module exists, every number in this guideline is provisional, which is why each example says "verify numbering".
- **IDs.** `source_start_id`, `source_end_id`, `target_start_id` and `target_end_id` are the module's internal IDs. They must sort in canonical book order, or the module must provide an order key; "canonical order" in this guideline means that order.
- **Which verses exist** is decided by the project's master verse list. A reference that is not in it is REJECT (`bad_reference`).
- **Ref strings:** OSIS-style book codes (for example Gen, Lev, Num, 2Sam, Ps, Prov, Wis, Isa, Matt, Heb, 1Pet), written `Book.Chapter.Verse` in the internal numbering; ranges are written `Book.C.V-Book.C.V`.

### 10.3 Places to watch (warnings, not rules)

The versification module decides all of these. They are listed so annotators and validators look twice.

- **Psalms:** editions differ on whether superscriptions get a verse number, and Greek and Latin numbering differs for most Psalms between 10 and 147, usually by one (Ps 18 is Ps 17 in the Septuagint and Vulgate). In the online WEBC, Ps 18's superscription is unnumbered.
- **Malachi:** the online WEBC has a chapter 4 (English-style Mal 4:1-6); Hebrew-numbered editions number these verses Mal 3:19-24.
- **Joel:** the online WEBC has no chapter 4, so it appears to use English-style numbering (Joel 2:28-32 and chapter 3), which Hebrew-numbered editions number 3:1-5 and chapter 4.
- **Daniel:** eBible.org's WEBC files label Daniel as the Greek form (USFM code DAG). How it numbers the Greek additions is not verified.
- **Esther:** labelled as the Greek form (USFM code ESG). How it numbers the additions is not verified.

### 10.4 Canon layers

- `catholic73`: the 46 Old Testament and 27 New Testament books, including the Greek portions of Esther and Daniel and the Letter of Jeremiah (Baruch 6 in Catholic editions).
- `orthodox_extra`: books found in Orthodox Bibles but not in the Catholic 73. Candidates: 1 Esdras, 3 Maccabees, Prayer of Manasseh, Psalm 151; 4 Maccabees (an appendix in Greek Bibles); 2 Esdras (in Slavonic Bibles). Which of these to include is a project decision; practice differs between Orthodox churches and I am not certain of every church's list.
- A row is `orthodox_extra` if either end is in an `orthodox_extra` book.

## 11. Date bands: docs/book\_dates.csv

Section 5, step 3 uses this file to decide direction. It does not exist yet, and this guideline deliberately supplies no dates.

**Columns** (one row per book):

| Column | Type | Allowed values |
| --- | --- | --- |
| `book` | string | the book code exactly as in the master verse list |
| `date_band` | enum | one of the band codes below: the band of the book's final form, according to the cited source |
| `source_citation` | string | a short citation (author, title, year, page) of the reference work that supports the band |
| `disputed` | enum | yes, no |

**Bands** (period labels, in order):

| Order | `date_band` | Period |
| --- | --- | --- |
| 1 | `pre_exilic` | before the fall of Jerusalem (587/586 BC) |
| 2 | `exilic` | 587/586 to 539 BC |
| 3 | `persian` | 539 to 332 BC |
| 4 | `hellenistic` | 332 to 63 BC |
| 5 | `roman` | from 63 BC, for books outside the New Testament |
| 5 | `nt` | New Testament books |

**Rules:**

- `roman` and `nt` share order 5, so they count as equal: no directed type between them through step 3.
- Set `disputed = yes` when the cited source, or another standard reference, places the book's final form in more than one band, or when its composition spans bands.
- **A disputed book allows no directed type through step 3.** Steps 1 and 2 of section 5 still apply.
- Leave a book's row out rather than fill it without a `source_citation`. A book with no row is treated as disputed.
- Known limitation: one band per book means that composite books (whose parts are dated differently) will be disputed. Per-section bands could come in a later version.

## 12. Known uncertainties in this version

- **Example quotes** were checked on 2026-12-02 against the WEBC chapters published on eBible.org, not against your file. eBible.org revises the text over time, so run your checker on them and mark any failure UNVERIFIED.
- **Example numbering** is as printed in that online WEBC; the internal scheme is not defined yet.
- **"LORD" vs. "Yahweh":** the online WEBC prints "LORD"; I believe other WEB editions print "Yahweh", which would break quotes containing "LORD".
- **Greek claims:** *apaugasma* occurring only at Wis 7:26 in the Septuagint comes from concordances; *charaktēr* (Heb 1:3) and *eikōn* (Wis 7:26) and *antitypos* (1 Pet 3:21) are from my knowledge of the Greek text. Check them in an interlinear.
- **Gen 6:14-7:23** as the target range is my application of the span rule; its boundaries are a judgment.
- **Daniel and Esther numbering** in WEBC is not verified; Joel's chapter count is inferred from the absence of a chapter 4 page.
- **Orthodox layer:** the list of books and the text source are both pending.
- **`docs/book_dates.csv`** does not exist yet.
- **Thresholds kept from v1** (four content words, the three-other-passages check, the 3-verse gap, the 60-verse cap, 0.60 to accept, the 0.05 confidence grid) are heuristics to tune after the first double-annotation round.
- **Fuzzy score:** "at least 90" assumes the quote checker's 0-100 scale; the checker defines the algorithm.

## 13. Changelog

- **v1.1 (2026-12-02):** WEBC replaces NRSV-CE as the base text, and all example quotes are re-taken from WEBC; numbering and `*_id` fields now belong to the versification module, and the master verse list decides which verses exist; the English-match check is defined as a first filter; `from_`/`to_` renamed `source_`/`target_`; v1 `lineage` renamed `history`, and a new `lineage` lists source families; new fields `votes`, `quote_check`, `source_quote`, `target_quote`, `motif`, `confidence_raw`; `method` becomes a producer string and its kind moves to `provenance.kind`; `annotator_id` removed (now in `method`); new status `needs_type`; `link_id` is a deterministic hash; auto-accept policy, merge rules and human override added; `docs/book_dates.csv` defined, with no dates; the THEME example's motif shortened to 5 words; Form B reasons for rule and import rows.
- **v1 (2026-12-01):** first draft.
