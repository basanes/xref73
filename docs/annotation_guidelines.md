# xref73 annotation guidelines (v1)

- **Version:** v1 (draft), 2026-12-01
- **Applies to:** rule-generated candidates, AI prompts and hand labels
- **Base text and versification:** NRSV-CE for the 73 books; NRSV (expanded Apocrypha) numbering for Orthodox extra books
- **Scope:** links between passages of the 73-book Catholic canon, plus an optional Orthodox layer

> [!DECISION]
> v1 decisions: (1) THEME is undirected, like PARALLEL. (2) Every reference uses NRSV-CE versification. Psalm superscriptions are unnumbered, so Ps 18:1 is "I love you, O LORD, my strength."

## 0. What a link is

A link is one claim that two passage ranges are connected in a specific, checkable way. Every link has exactly one type, a confidence and a one-line reason. xref73 keeps only clear links.

Three principles:

1. **The evidence lives in the text.** You must be able to quote the connection from both passages. The only outside evidence allowed is a citable tradition source for TYPOLOGY (section 4).
2. **Shared words are not enough.** A connection that rests only on vocabulary, stock formulas, names or broad topics is REJECT.
3. **One row per range pair.** Never generate verse × verse pairs (section 6).

A **careful annotator** (used to define confidence in section 8) has read this guideline, reads both ranges in full in the base text, may check an interlinear for the Hebrew or Greek, and does not rely on commentaries except to verify a tradition citation.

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

### 2.1 QUOTATION

**Test:** the later passage reproduces the wording of one specific earlier passage for at least a clause (roughly four or more content words in the same order, allowing for Hebrew, Greek and translation variants), either flagged as a citation or close enough to be unmistakable.

**It is NOT:**

- two versions of the same unit, such as a song or an account told twice (PARALLEL);
- a single rare word, image or name (ALLUSION);
- a paraphrase or summary that keeps the idea but not the word sequence (ALLUSION or THEME);
- a citation formula alone ("as it is written") with no recoverable wording.

**Example:** Matt 1:23 → Isa 7:14

- `from_ref` Matt.1.23, `to_ref` Isa.7.14, directed, confidence 0.95
- reason: `Matt 1:23 "the virgin shall conceive and bear a son... Emmanuel" reproduces Isa 7:14 "shall bear a son, and shall name him Immanuel"; formula in 1:22.`

**Notes:**

- A different textual form does not downgrade a quotation. Matthew follows the Greek (LXX *parthenos*, "virgin") where the NRSV-CE of Isaiah, translating the Hebrew, has "young woman". Judge the match on whichever form (Hebrew or Greek) the later text follows.
- The citation formula in Matt 1:22 stays outside the range (section 6, rule 3); mention it in the reason.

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

- `from_ref` Heb.1.3, `to_ref` Wis.7.26, directed, confidence 0.80
- reason: `Son is "the reflection of God's glory" (Heb 1:3); Wisdom is "a reflection of eternal light" (Wis 7:26); rare Greek apaugasma in both.`

**Notes:**

- Why 0.80 rather than 0.95: one marker carries the whole link. Commentators widely note it, but a careful annotator could doubt deliberate dependence.
- *Apaugasma* occurs only here in the New Testament and, according to standard concordances, only at Wis 7:26 in the Septuagint. Verify this in your own concordance before relying on it.

### 2.3 PARALLEL

**Test:** the two ranges are two versions of the same unit (the same event, speech, song, list, law or oracle), and most of each range can be aligned, in order, with the other.

**It is NOT:**

- one text embedding part of another in a new setting (QUOTATION);
- a later summary or retelling that compresses the earlier account (ALLUSION or THEME);
- two different events with a similar shape (TYPOLOGY or THEME).

**Example:** 2 Sam 22 ↔ Ps 18

- `from_ref` 2Sam.22.1-2Sam.22.51, `to_ref` Ps.18.1-Ps.18.50, undirected, confidence 0.95
- reason: `Same song of David: "The LORD is my rock, my fortress, and my deliverer" (2 Sam 22:2 = Ps 18:2); near-identical throughout.`

**Notes:**

- In NRSV-CE the Psalm's superscription is unnumbered and corresponds to the narrative heading in 2 Sam 22:1, while Ps 18:1 ("I love you, O LORD, my strength") has no counterpart in 2 Samuel. Verse numbers are therefore offset for most of the song: align by content, not by number.

### 2.4 THEME

**Test:** both ranges develop the same specific motif, nameable in one short phrase that would not fit most chapters of either book, over at least one full sentence in each range, and no marker shows that one points to the other.

**It is NOT:**

- a generic topic such as "God's mercy", "sin" or "prayer" (REJECT: `generic_topic`);
- a link with a distinctive marker (ALLUSION);
- a prefiguration (TYPOLOGY);
- a motif that is developed in one range but only mentioned in passing in the other. Narrow the ranges until the motif is central in both; if that is impossible, REJECT (`generic_topic`).

**Example:** Prov 8:22-31 ↔ Wis 7:22-8:1

- `from_ref` Prov.8.22-Prov.8.31, `to_ref` Wis.7.22-Wis.8.1, undirected, confidence 0.70
- reason: `Personified Wisdom as God's agent in creation: "beside him, like a master worker" (Prov 8:30) / "the fashioner of all things" (Wis 7:22).`

**Notes:**

- Why THEME and not ALLUSION: the shared element is a concept expressed in different words and images. Wis 7:22-8:1 is built mostly from its own list of Wisdom's attributes, not from the vocabulary of Prov 8.
- Why 0.70: many readers think Wisdom of Solomon knew Prov 8, so a careful annotator may argue for ALLUSION. If a reviewer finds a specific verbal marker, re-type the row as ALLUSION (directed Wis → Prov) with lineage `retype`.

### 2.5 TYPOLOGY

**Test:** an earlier person, event or institution is presented as prefiguring a later and greater reality in God's saving plan (Christ, the Church, the sacraments, the last things, or a later saving act such as a new exodus), either by the source passage itself (`basis` = scriptural) or by a citable tradition source (`basis` = tradition).

**It is NOT:**

- the fulfillment of a prophecy's words. Typology links realities, not sentences: a formula quotation of a prophecy is QUOTATION, and the word "fulfill" is not a typology marker;
- a moral example or simple comparison with no saving-plan correspondence (ALLUSION), unless the text uses explicit typological vocabulary (section 4);
- a resemblance with no claim of prefiguration (THEME);
- a typological reading with no marker in the text and no citable tradition source (REJECT: `no_textual_basis`).

**Example:** 1 Pet 3:20-21 → Gen 6:14-7:23 (Flood → baptism)

- `from_ref` 1Pet.3.20-1Pet.3.21, `to_ref` Gen.6.14-Gen.7.23, directed, confidence 0.95
- `basis` scriptural, `basis_evidence` `marker:"prefigured" (1Pet.3.21; Greek antitypon)`
- reason: `Flood rescue prefigures baptism: "eight persons, were saved through water" (1 Pet 3:20) / "only Noah was left, and those that were with him" (Gen 7:23).`

**Notes:**

- The target range applies the span rule (section 6, rule 3) to what 1 Peter invokes: the building of the ark (Gen 6:14) through the survivors in the ark (Gen 7:23). The boundaries are a judgment; a careful annotator who picks slightly different boundaries with the same core still agrees.
- The Catechism (CCC 1219) also attests this typology, but scriptural basis takes precedence (section 4).

### 2.6 REJECT

**Test:** no type's test passes, typically because the only shared element is vocabulary, a stock formula, a common name or place, or a broad topic.

**It is NOT:**

- a real link you are unsure about. If a test passes, keep the type and lower the confidence (section 8);
- a theological judgment, or a claim that the passages are unrelated in every sense.

**Example:** Lev 4:1 ↔ Num 5:1

- `from_ref` Lev.4.1, `to_ref` Num.5.1, undirected, `rejection_reason` formula\_only, confidence 0.95
- reason: `Only shared element is the formula "The LORD spoke to Moses, saying" (Lev 4:1; Num 5:1); content differs: sin offering vs. camp impurity.`

**Rejection reasons.** Choose the first one in this list that applies:

| Value | Use when |
| --- | --- |
| `bad_reference` | a reference does not exist in NRSV-CE numbering, or a range is malformed |
| `out_of_scope` | a book is outside both canon layers, or the two ranges overlap |
| `duplicate` | an equivalent row already exists (section 9.3, invariant 10) |
| `formula_only` | only a stock formula is shared (speech, citation, closing or genealogy formulas) |
| `name_place_only` | only a proper name or place is shared, without a specific event |
| `lexical_only` | only words are shared (common or rare), without a comparable subject |
| `generic_topic` | the shared idea is too broad for THEME, or central in only one range |
| `no_textual_basis` | TYPOLOGY is claimed with no marker and no verifiable tradition source, or nobody can quote the connection from both passages |

## 3. Decision procedure and tie-break

Classify every candidate with these steps, in order:

1. **Check the references.** Both must be valid NRSV-CE references in a canon layer, and the ranges must not overlap. Otherwise REJECT (`bad_reference` or `out_of_scope`).
2. **Read both ranges in full**, not just the verse that triggered the candidate.
3. **Write the shared element** as one phrase from each passage. If you cannot, REJECT.
4. **Filter.** If the shared element is only a formula, a name or place, words without a comparable subject, or a broad topic, REJECT with the matching reason.
5. **Run the tests in tie-break order.** The first test that passes gives the type:
   1. PARALLEL
   2. TYPOLOGY with `basis` = scriptural
   3. QUOTATION
   4. ALLUSION
   5. TYPOLOGY with `basis` = tradition
   6. THEME
   7. if none passes: REJECT (`generic_topic` unless an earlier reason fits)
6. **Fill in the rest:** direction (section 5), ranges (section 6), basis (section 4), reason (section 7), confidence (section 8).

**Why this order:** specific, text-internal evidence beats general or external evidence.

- PARALLEL comes first because when a whole unit appears twice, its shared wording is the parallel, not a quotation.
- Scriptural typology beats QUOTATION because, when a passage both quotes and explicitly declares a prefiguration, the declared prefiguration is its point.
- QUOTATION and ALLUSION beat tradition typology, so that filtering the diagram to scriptural evidence never hides a link the text itself supports.
- THEME comes last because it asserts the least.

**Split, don't tie-break, when the evidence sits in different places.** The tie-break applies to one range pair. If two types rest on evidence in different target ranges, they are different links. For example, a passage that quotes a prophet's sentence (QUOTATION → that verse) and separately presents the event that sentence describes as a type (TYPOLOGY → the narrative of the event) yields two rows. Never create two rows for the same range pair.

## 4. Typology basis

`basis` is required for TYPOLOGY and null for every other type.

**scriptural:** the source range itself states the correspondence, through either:

- typological vocabulary: Greek *typos* or *typikōs* ("type", "example"), *antitypos* ("prefigured", "corresponds"), *skia* ("shadow"), *parabolē* ("symbol", "figuratively"), *allēgoreō* ("allegory"). English renderings vary between translations, so check the Greek; or
- an explicit "just as \[earlier person or event\] ..., so \[later reality\] ..." construction.

The marker must lie inside `from_ref`. Record it in `basis_evidence` as `marker:"{phrase}" ({OSIS ref})`.

**tradition:** the source range does not state the correspondence, but at least one citable source does:

- a Church Father: `father:{Author}, {Work} {locator}`
- a liturgical text: `liturgy:{rite}, {text name}`
- the Catechism of the Catholic Church: `ccc:{paragraph}`

You may add `scripture:{OSIS ref}` when another biblical passage draws the same correspondence; that passage should then get its own row with scriptural basis.

**Rules:**

- If both bases apply, record scriptural.
- Tradition citations proposed by an AI are unverified until a human checks the source. Such rows stay `needs_review`.
- No marker and no verifiable source: REJECT (`no_textual_basis`).

## 5. Direction

**Directed types: QUOTATION, ALLUSION, TYPOLOGY.** `directed` = true. `from_ref` is the later passage (the one that quotes, alludes, or is the antitype); `to_ref` is the earlier passage (the one quoted, alluded to, or the type).

- For TYPOLOGY, "later" means later in salvation history (the antitype), regardless of composition date.
- For QUOTATION and ALLUSION, decide which text uses the other in this order:
  1. The text shows it (a citation formula or an explicit naming): that text is `from`.
  2. New Testament vs. Old Testament (including the deuterocanon and Orthodox extra books): the New Testament passage is `from`.
  3. Otherwise, use the project's date-band table (`docs/book_dates.csv`, still to be written; this guideline does not supply dates). The passage in the later band is `from`.
  4. Same band, or disputed: no directed type is allowed. Test PARALLEL, then THEME; otherwise REJECT.

**Undirected types: PARALLEL, THEME, REJECT.** `directed` = false. `from_ref` is the range that comes first in book order (book index, then chapter, then verse) and `to_ref` is the other. For these rows, "from" and "to" carry no meaning.

## 6. Granularity

1. **One row = one contiguous range on each side.** Never verse × verse: a 20-verse parallel is one row, not 20 or 400.
2. **Whole verses, one book.** A range covers whole verses within one book and may cross chapter boundaries.
3. **Span rule.** Each range is the smallest contiguous span that contains all the evidence on that side: the quoted words, the marker, the sentences that develop the motif, the aligned unit, or the typological marker. Citation formulas outside the shared wording are excluded.
4. **PARALLEL** ranges cover the whole aligned unit on both sides.
5. **Gaps.** If the evidence on one side sits in two places more than 3 verses apart, make two rows.
6. **Composite citations.** When one later passage combines wording from two earlier passages, make one row per earlier passage, each with the source sub-range that carries it. Which author the text names does not change the target.
7. **Repeated targets.** When the same wording occurs in several earlier passages, link only the occurrence whose context fits best. If they fit equally, link the first in book order and list the others in `notes`.
8. **Size cap.** Ranges longer than 60 verses are allowed only for PARALLEL; otherwise split or narrow.
9. **No overlap.** The two ranges of a row must not overlap.

## 7. Reason format

- **Maximum 30 words**, counted as whitespace-separated tokens, references included.
- **Template:** `{relation or motif}: "{phrase from A}" ({ref A}) / "{phrase from B}" ({ref B})[; {short note}]`
- **Quote both passages.** Include at least one specific phrase from each passage in double quotes, each followed by a verse reference inside its range. If the wording is identical, quote it once with both references, for example `(2 Sam 22:2 = Ps 18:2)`.
- **Quote the base text** (NRSV-CE wording). If the link rests on a Hebrew or Greek word that the English hides, add the transliteration (for example *apaugasma*). If an English match is a translation artifact (different words underneath), it is not evidence.
- **THEME and TYPOLOGY** reasons start by naming the motif or correspondence in six words or fewer.
- **REJECT** reasons quote what is shared and say why it is insufficient.
- **Not allowed:** "similar", "related", "both talk about", or "cf." without quotes; commentator names; URLs; claims about what the author intended.
- References inside reasons are human-readable (Matt 1:23); the ref fields use OSIS (Matt.1.23).

## 8. Confidence

**Definition:** confidence is the estimated probability that a careful annotator, using only this guideline and the two passages, would accept this row's link and its type. For REJECT rows, it is the probability that they would also reject.

- "Accepting the link" tolerates small differences in range boundaries as long as the cores overlap. It does not tolerate a different type or a different direction.
- Confidence is not the probability that an author intended the link, not theological certainty, and not a raw model score.
- **Format:** a multiple of 0.05 between 0.05 and 0.95. Never 1.0.

| Confidence | Situation | Example |
| --- | --- | --- |
| 0.95 | The test passes and no other type is plausible | Matt 1:23 → Isa 7:14; 2 Sam 22 ↔ Ps 18; 1 Pet 3:20-21 → Gen 6:14-7:23; REJECT Lev 4:1 ↔ Num 5:1 |
| 0.80 to 0.90 | The test passes, but it rests on a single marker or on the original language | Heb 1:3 → Wis 7:26 (0.80) |
| 0.60 to 0.75 | A second type is plausible and the tie-break or the specificity call decides | Prov 8:22-31 ↔ Wis 7:22-8:1 (0.70) |
| 0.50 to 0.55 | Coin flip | set status to `needs_review` |
| below 0.50 | You expect a careful annotator to reject it | record as REJECT with confidence = 1 − your estimate |

**Rules:**

- `accepted` requires confidence ≥ 0.60.
- **Calibration:** once you have a set of double-annotated rows (a rough target is 100 or more), bin rows by confidence and compare each bin with observed agreement, and track the Brier score. For AI-generated rows, store the model's raw score in `provenance.raw_score` and recalibrate it (for example with isotonic regression) against hand labels before writing `confidence`.

## 9. Link table schema

### 9.1 Fields

| Field | Type | Allowed values | Example |
| --- | --- | --- | --- |
| `link_id` | string | `L` + 6 digits; unique, never reused | `L000042` |
| `from_ref` | string | OSIS reference or range, NRSV-CE numbering | `1Pet.3.20-1Pet.3.21` |
| `to_ref` | string | OSIS reference or range, NRSV-CE numbering | `Gen.6.14-Gen.7.23` |
| `from_start_id`, `from_end_id`, `to_start_id`, `to_end_id` | int (derived) | book index × 1,000,000 + chapter × 1,000 + verse; book index 1 to 73 in Catholic order, 74 and up for Orthodox extra books | `67003020` (1 Pet 3:20) |
| `directed` | bool | true if and only if type is QUOTATION, ALLUSION or TYPOLOGY | `true` |
| `type` | enum | QUOTATION, ALLUSION, PARALLEL, THEME, TYPOLOGY, REJECT | `TYPOLOGY` |
| `basis` | enum or null | scriptural, tradition; required if and only if type is TYPOLOGY | `scriptural` |
| `basis_evidence` | string or null | `marker:` for scriptural; `ccc:`, `father:`, `liturgy:` (plus optional `scripture:`) for tradition | `marker:"prefigured" (1Pet.3.21)` |
| `reason` | string | 30 words maximum, section 7 | see section 2.5 |
| `confidence` | float | 0.05 to 0.95 in steps of 0.05 | `0.95` |
| `method` | enum | rule, llm, human, import (how the row was first generated) | `llm` |
| `provenance` | JSON object | keys depend on method (section 9.2); always includes `guideline_version` | `{"guideline_version":"v1","model":"{model id}","prompt_id":"classify","prompt_version":"3","raw_score":0.83}` |
| `lineage` | JSON object | `op`: create, split, merge, retype, rerange, dedupe; `parents`: list of link\_ids (empty for create) | `{"op":"rerange","parents":["L000017"]}` |
| `canon_layer` | enum | catholic73 (both ends in the 73 books), orthodox\_extra (at least one end in an Orthodox extra book) | `catholic73` |
| `status` | enum | candidate, needs\_review, accepted, rejected, superseded | `accepted` |
| `rejection_reason` | enum or null | the list in section 2.6; non-null if and only if status is rejected | `null` |
| `annotator_id` | string | who made the current decision: a person's ID or `llm:{model id}` | `hum:01` |
| `updated_at` | string | ISO 8601 date-time, UTC | `2026-12-01T21:00:00Z` |
| `notes` | string or null | free text, not shown in the diagram | `null` |

### 9.2 Provenance keys by method

- **rule:** `guideline_version`, `rule_id`, `rule_version`, `code_commit`
- **llm:** `guideline_version`, `model`, `prompt_id`, `prompt_version`, `temperature`, `run_id`, `raw_score`
- **human:** `guideline_version`, `annotator_id`, `session`
- **import:** `guideline_version`, `source_name`, `source_version`, `source_row_id`

### 9.3 Status lifecycle and validation

**Lifecycle:**

- `candidate` → `accepted`, `rejected` or `needs_review`
- `needs_review` → `accepted` or `rejected`
- Any status → `superseded`. Never edit `type`, the ranges, the direction or `basis` in place: write a new row whose `lineage` points to the old one, and set the old row to `superseded`. `reason`, `confidence` and `notes` may be edited in place (update `updated_at`).

**Default permissions in v1:** rules and AI may set `candidate`, `needs_review` or `rejected`; `accepted` requires a human decision unless you explicitly enable an auto-accept threshold and record it in `provenance`. Only `accepted` rows go into the diagram; `canon_layer` switches the Orthodox layer on and off.

**Invariants** (checked on every row that is not `superseded`):

1. `directed` is true if and only if `type` is QUOTATION, ALLUSION or TYPOLOGY.
2. If `directed` is false, `from_start_id` &lt; `to_start_id`.
3. `basis` is non-null if and only if `type` is TYPOLOGY; `basis_evidence` is non-null if and only if `basis` is non-null, and its prefix matches the basis.
4. `status` is rejected if and only if `type` is REJECT if and only if `rejection_reason` is non-null.
5. If `status` is accepted, `confidence` ≥ 0.60.
6. `confidence` is one of 0.05, 0.10, ..., 0.95.
7. Both ranges are valid NRSV-CE references and do not overlap; a range longer than 60 verses requires type PARALLEL.
8. `reason` has at most 30 words and contains quoted phrases whose references fall inside `from_ref` and `to_ref`.
9. `canon_layer` matches the book indices.
10. No duplicates: no two rows that are neither superseded nor rejected have the same type and ranges that overlap on both sides (for directed rows, in the same direction).

### 9.4 Example row

```json
{
  "link_id": "L000042",
  "from_ref": "1Pet.3.20-1Pet.3.21",
  "to_ref": "Gen.6.14-Gen.7.23",
  "from_start_id": 67003020,
  "from_end_id": 67003021,
  "to_start_id": 1006014,
  "to_end_id": 1007023,
  "directed": true,
  "type": "TYPOLOGY",
  "basis": "scriptural",
  "basis_evidence": "marker:\"prefigured\" (1Pet.3.21; Greek antitypon)",
  "reason": "Flood rescue prefigures baptism: \"eight persons, were saved through water\" (1 Pet 3:20) / \"only Noah was left, and those that were with him\" (Gen 7:23).",
  "confidence": 0.95,
  "method": "human",
  "provenance": {"guideline_version": "v1", "annotator_id": "hum:01", "session": "2026-12-01"},
  "lineage": {"op": "create", "parents": []},
  "canon_layer": "catholic73",
  "status": "accepted",
  "rejection_reason": null,
  "annotator_id": "hum:01",
  "updated_at": "2026-12-01T21:00:00Z",
  "notes": "Also attested in CCC 1219."
}
```

## 10. References, versification and canon layers

**Reference format:** OSIS book abbreviations (for example Gen, Lev, Num, 2Sam, Ps, Prov, Wis, Isa, Matt, Heb, 1Pet), written `Book.Chapter.Verse`; ranges are written `Book.C.V-Book.C.V`.

**Versification: NRSV-CE.** Convert any other numbering before storing. Places to watch:

- **Psalms:** superscriptions are unnumbered. Greek and Latin numbering differs for most Psalms between 10 and 147, usually by one (Ps 18 is Ps 17 in the LXX and Vulgate).
- **Malachi:** NRSV-CE has Mal 4:1-6, which Hebrew-numbered editions number Mal 3:19-24.
- **Joel:** NRSV-CE has three chapters (2:28-32 and chapter 3), which Hebrew-numbered editions number 3:1-5 and chapter 4.
- **Greek additions to Esther and Daniel:** numbering varies between editions. I have not verified NRSV-CE's exact scheme, so use your NRSV-CE text file as the authority and let the validator reject anything that is not in it.
- **RSV-2CE:** it follows the same tradition of numbering, but I have not checked every place where it might differ. NRSV-CE wins.

**Canon layers:**

- `catholic73`: the 46 Old Testament and 27 New Testament books, including the Greek portions of Esther and Daniel and the Letter of Jeremiah (Baruch 6 in Catholic editions).
- `orthodox_extra`: books found in Orthodox Bibles but not in the Catholic 73. Candidates: 1 Esdras, 3 Maccabees, Prayer of Manasseh, Psalm 151; 4 Maccabees (an appendix in Greek Bibles); 2 Esdras (in Slavonic Bibles). Which of these to include is a project decision; practice differs between Orthodox churches and I am not certain of every church's list. Use NRSV expanded-Apocrypha numbering for these books.
- A row is `orthodox_extra` if either end is in an `orthodox_extra` book.

## 11. Known uncertainties in this draft

- The example quotations follow NRSV wording as I recall it. Check each against your NRSV-CE text before freezing the examples.
- The claim that *apaugasma* occurs only at Wis 7:26 in the Septuagint comes from concordances; verify it.
- The target range Gen 6:14-7:23 is my application of the span rule; its boundaries are a judgment.
- NRSV-CE numbering of the Greek additions to Esther and Daniel has not been verified.
- The list of Orthodox extra books is pending.
- The date-band table (`docs/book_dates.csv`) does not exist yet.
- The thresholds (four content words, the three-other-passages check, the 3-verse gap, the 60-verse cap, 0.60 to accept) are v1 heuristics. Tune them after the first double-annotation round.

## 12. Changelog

- **v1 (2026-12-01):** first draft.
