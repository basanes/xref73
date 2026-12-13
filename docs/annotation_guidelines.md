# xref73 annotation guidelines (v1.2)

**Version:** v1.2, consolidated draft. This document incorporates the changes to v1.1 and can be used on its own.

**Applies to:** human annotation, imports, rules, model proposals, evidence checks, adjudication and blind evaluation.

**Scope:** the 73-book Catholic canon, with an optional, separately configured Orthodox layer (§10.4).

**Base text:** World English Bible, Catholic Edition (WEBC). Use the pinned raw scripture for quotations and scriptural markers. The versification module and master list determine references and order (§10).

**Target dataset licence:** CC BY 4.0. Retain each source’s attribution and terms.

> [!IMPORTANT]
> **An unconfirmed link is not a rejection.** REJECT means a complete assessment found no qualifying connection. A bad reference, missing evidence, uncertain direction or a low score does not establish that. Only current `accepted` decisions draw arcs.

## 0. What a link is

A link is one checkable claim connecting two passage ranges. Every accepted link has one positive type, a direction where required, a confidence and a one-line reason. A resolved negative decision explains why the pair does not qualify.

1. **Show the evidence.** Every resolved judgment, including a rule decision or REJECT, quotes both passages exactly. A negative judgment quotes the diagnostic wording.
2. **Test the connection.** A shared word, name or stock formula alone cannot prove a link. Two passages can be connected even when their English translations share no vocabulary. Record retrieval misses and filter drops separately, never as REJECT.
3. **Keep the passage as the unit.** Use one contiguous range per side and one current decision per pair, not one row per matching verse combination.

A **careful annotator** has read this guideline and reads both ranges in full. They may check independently identified language sources, sourced date bands and a tradition citation for TYPOLOGY. Existing cross-references, model agreement and commentary do not replace the textual tests.

## 1. Quick reference

| Type | Test | Direction | Common confusion |
| --- | --- | --- | --- |
| QUOTATION | Wording from a clause of one specific earlier passage | later → earlier | a whole repeated unit or a marker alone |
| ALLUSION | A distinctive marker on a comparable subject points to one earlier passage | later → earlier | a shared word or idea |
| PARALLEL | Two versions of the same unit align in order | undirected | a quotation in a new setting |
| THEME | The same specific motif is central in both, without a dependence marker | undirected | a generic topic or allusion |
| TYPOLOGY | An earlier reality prefigures a later saving reality | antitype → type | prophecy wording or moral example |
| REJECT | No positive test passes after a complete assessment | undirected | insufficient evidence or a failed lookup |

**For annotators:** read both passages, collect evidence, apply §3, settle basis and direction, check the boundaries, then verify the reason. If a necessary check cannot be completed, record what is missing. `needs_review` is a work item, not a type.

**For implementers:** a pair identifies two ranges. A proposal records a suggested judgment. A decision is a validated conclusion. A revision records one version of that conclusion. See §9 for the lifecycle.

## 2. Type definitions

> [!NOTE]
> The six examples below and the layout in §9.6 are illustrative development controls, not verified records, measured scores or blind labels. The quoted wording and printed numbers are carried forward from v1.1. Treat them as **UNVERIFIED** until checked against the project’s pinned text, mappings and supporting evidence. The reasons demonstrate formatting, not publication eligibility.

### 2.1 QUOTATION

**Test:** the later passage reproduces the wording of one specific earlier passage for at least a clause (roughly four or more content words in the same order, allowing for Hebrew, Greek and translation variants), either flagged as a citation or close enough to be unmistakable.

A formula helps locate a quotation but cannot establish it alone. Four matching words are a lead, not an automatic pass. A supported difference in textual form need not downgrade a quotation; each stored quote must still reproduce its own WEBC passage exactly.

**Not QUOTATION:** two versions of one unit (PARALLEL); a single distinctive marker (test ALLUSION); a paraphrase that preserves the idea but not the wording; or a bare citation formula.

**Example: Matt 1:23 → Isa 7:14.** `Matt.1.23` and `Isa.7.14`. The formula in Matt 1:22 identifies the citation but stays outside the range containing the reproduced words.

**Reason:** `Fulfillment quotation: "They shall call his name Immanuel" (Matt 1:23) / "shall call his name Immanuel" (Isa 7:14); formula in Matt 1:22.`

### 2.2 ALLUSION

**Test:** the later passage contains a distinctive marker (a rare word or phrase, an unusual image, a named person plus a specific event, or a cluster of two or more shared elements) that is used of a comparable subject and points to one identifiable earlier passage rather than to a common idea.

**Three-other-passages check:** if the marker fits three or more other passages equally well, it does not identify this passage. Continue the remaining tests in §3. Explicitly naming an earlier person together with a specific event can qualify without quoting.

**Not ALLUSION:** clause-length reproduction, an idea without a marker, a name alone or a rare word applied to unrelated subjects. Test prefiguration separately.

**Example: Heb 1:3 → Wis 7:26.** `Heb.1.3` and `Wis.7.26`. The proposed marker is *apaugasma*. Neither the difference between “radiance” and “reflection” nor shared English wording such as “image” settles the Greek question. Check the underlying marker at both locations and any rarity claim separately.

**Conditional reason, only if supported:** `Son and Wisdom as God's apaugasma: "the radiance of his glory" (Heb 1:3) / "a reflection of everlasting light" (Wis 7:26); rare Greek word in both.`

If rarity is unverified and unnecessary, omit the claim and reassess distinctiveness. If the relied-on evidence is missing, review the pair.

### 2.3 PARALLEL

**Test:** the two ranges are two versions of the same unit (the same event, speech, song, list, law or oracle), and most of each range can be aligned, in order, with the other.

**Not PARALLEL:** part of one text embedded in a new setting, a compressed retelling of a longer account, or two different events with a similar shape. A pericope list is a lead, not proof.

**Example: 2 Sam 22 ↔ Ps 18.** `2Sam.22.1-2Sam.22.51` and `Ps.18.1-Ps.18.50`. Compare the whole song. Check headings, superscriptions and unmatched lines. Align content rather than assuming equal verse numbers or a constant offset. If the test passes, make one undirected link.

**Reason:** `Same song of David: "He rode on a cherub, and flew" (2 Sam 22:11 = Ps 18:10); near-identical throughout; verse numbers offset.`

The phrase appears once in the reason but requires two verified occurrences.

### 2.4 THEME

**Test:** both ranges develop the same specific motif, nameable in one short phrase that would not fit most chapters of either book, over at least one full sentence in each range, and no marker shows that one points to the other.

**Not THEME:** a broad subject such as prayer, sin or mercy; a passing mention on one side; a dependence marker; or a supported prefiguration. Try narrowing the ranges. If the motif remains incidental and no other test passes, use `generic_topic`.

**Example: Prov 8:22–31 ↔ Wis 7:22–8:1.** `Prov.8.22-Prov.8.31` and `Wis.7.22-Wis.8.1`. The motif `Wisdom as craftsman of creation` must be central in both passages.

**Reason:** `Wisdom as craftsman of creation: "I was the craftsman by his side" (Prov 8:30) / "wisdom, that is the architect of all things" (Wis 7:22).`

If a marker of dependence is later established, reassess the pair. Retyping it as ALLUSION requires verified direction. Without direction, review it rather than defaulting to THEME.

### 2.5 TYPOLOGY

**Test:** an earlier person, event or institution is presented as prefiguring a later and greater reality in God’s saving plan (Christ, the Church, the sacraments, the last things, or a later saving act such as a new exodus), either by the source passage itself (`basis = scriptural`) or by a citable tradition source (`basis = tradition`).

**Not TYPOLOGY:** fulfillment of a prophecy’s wording as such, a moral example or an ordinary resemblance without a saving correspondence. “Fulfill” alone is not a marker. If this test fails, continue testing the pair.

**Example: 1 Pet 3:20–21 → Gen 6:14–7:23.** `1Pet.3.20-1Pet.3.21` and `Gen.6.14-Gen.7.23`. The motif is `Flood rescue prefigures baptism`. The stored source is the later reality. The Genesis boundaries reflect a judgment about the event invoked.

Proposed scriptural marker: `marker:"This is a symbol of baptism" (1Pet.3.21)`. Check its raw occurrence inside the source and independently verify any relied-on Greek reading. The marker and the source quote need not be the same words.

**Reason:** `Flood rescue prefigures baptism: "eight souls, were saved through water" (1 Pet 3:20) / "Only Noah was left, and those who were with him" (Gen 7:23).`

`ccc:1219` is a tradition lead from the earlier draft, not a verified citation here. A verified scriptural basis takes precedence.

### 2.6 REJECT

**Test:** both passages have been read and no positive test passes after a complete assessment. This does not mean the passages are unrelated in every sense.

Choose **exactly one** semantic reason, the first applicable entry below. Quote diagnostic text from each side even when the words are different.

| Order | `rejection_reason` | Use when |
| --- | --- | --- |
| 1 | `formula_only` | Only a stock speech, citation, closing, genealogy or similar formula is shared, even if it contains a name or a long exact match. |
| 2 | `name_place_only` | Only a person or place is shared, without a specific event or other qualifying connection. |
| 3 | `lexical_only` | Words, common or rare, are shared without a qualifying connection between comparable subjects. |
| 4 | `generic_topic` | The idea is too broad or central in only one passage. |
| 5 | `no_textual_basis` | A completed check establishes no support and none of the earlier diagnoses fits, including an unsupported prefiguration when no other test passes. |

`no_textual_basis` means **checked absence**, not missing data or an unchecked citation. `bad_reference` and `out_of_scope` are intake diagnostics. `duplicate` records consolidation. None is a rejection reason.

**Example: Lev 4:1 ↔ Num 5:1.** `Lev.4.1` and `Num.5.1`. If only the speech formula is shared, the name Moses and the long word sequence do not rescue the pair. The outcome is REJECT, `formula_only`, with no arc.

**Reason:** `Formula only: "The LORD spoke to Moses, saying" (Lev 4:1 = Num 5:1); content differs: sin offering vs. camp impurity.`

Check the actual edition. “LORD” and “Yahweh” are not verbatim substitutes.

## 3. Decision procedure and tie-break

1. **Check intake and references.** Preserve source, version, source row ID, original orientation, raw references and signed votes if supplied. Validate both complete ranges against the master list, mappings and scope. Quarantine invalid or unresolved inputs (§10.2). Keep all duplicate source IDs against the valid pair.
2. **Read both ranges in full** in the pinned scripture. Distinguish context from the evidence-bearing range.
3. **Collect evidence before deciding.** Identify any aligned unit, reproduced wording, distinctive marker, motif or correspondence. Gather side-specific quotes, alternative explanations and required supporting checks. For a potential negative, identify diagnostic wording.
4. **Check the limits of the evidence.** Check stock formulas explicitly. Proximity, word counts, alternative translations, parallel lists and source families are leads only. Two independent families raise priority but do not supply a type, score or rationale. No shared English content words is not a reason to stop.
5. **Run the tests in tie-break order.** Apply this order once to the collected evidence. The first passing test gives the type:
   1. PARALLEL
   2. TYPOLOGY with `basis = scriptural`
   3. QUOTATION
   4. ALLUSION
   5. TYPOLOGY with `basis = tradition`
   6. THEME
   7. If none passes after a complete assessment, REJECT with the first applicable reason in §2.6.
6. **Complete the judgment.** Determine basis (§4), direction (§5), ranges (§6), exact evidence and reason (§7), and confidence (§8). Revalidate changed ranges. If a material uncertainty could change the result, review it. Apply §9 before resolution.

**Why this order:** a whole repeated unit outranks a quoted clause within it. Explicit scriptural prefiguration can be the point of a quotation. Textual dependence outranks a tradition-only reading. THEME asserts no dependence and comes last among positives.

**Split, don’t tie-break, when evidence sits in different places.** A passage may quote a prophet’s sentence and separately present the event as a type. If the evidence points to different target ranges, make two pairs with the relevant source sub-ranges. Never create two current claims for one pair.

The tie-break resolves competing tests **within one assessment**. It does not settle disagreement between independent recommendations. Use §9.4 for that.

## 4. Typology basis

`basis` and `basis_evidence` are required for TYPOLOGY and null for every other resolved type.

**Scriptural:** the source range itself states the correspondence through typological vocabulary or an explicit construction such as “just as \[earlier event\] ... so \[later reality\] ...”. Check that it actually expresses the saving correspondence, not just a comparison.

Greek search leads include *typos*, *typikōs*, *antitypos*, *skia*, *parabolē* and *allēgoreō*. A vocabulary hit is not a verdict. Check the form and context independently when relied upon.

Record `marker:"{verbatim WEBC phrase}" ({scripture locator})` and the marker’s exact raw span inside `source_ref`. A marker only in a footnote, heading, adjacent context or the target does not qualify.

**Tradition:** when the source does not state the correspondence, record a checkable source using one of these forms:

- `father:{Author}, {Work} {locator}`
- `liturgy:{rite}, {text name}` with the relevant place in the text
- `ccc:{paragraph}`

A human must verify both the locator and the asserted correspondence. Record who checked them. A model suggestion alone stays in review. `scripture:{ref}` may supplement a citation; assess that other passage separately. It cannot supply a missing marker inside the present source.

If both bases are established, use `scriptural`. A failed TYPOLOGY test does not imply REJECT if another test passes. Distinguish a checked failure from missing evidence.

## 5. Direction

**A/B are input sides, not source and target.** A masked classifier sees the passages and permitted testament or canon metadata. Request a suggestion or abstention, side-specific quotes and evidence, any applicable motif, basis or rejection reason, label or note and an optional raw score. Do not request final IDs, reference strings, source/target assignment or a finished reason.

Python binds both sides to validated ranges. Reorder all evidence, quotes, locations and notes with the ranges. Swapping A/B must not change the resolved claim.

**QUOTATION and ALLUSION:** use the first applicable supported step:

1. **Verified textual dependence.** An identifiable citation or explicit invocation makes the passage doing the citing the source.
2. **NT → Catholic OT.** For a New Testament passage paired with one of the 46 Catholic Old Testament books, the NT passage is the source. This step does not cover Orthodox extra books.
3. **Sourced date bands.** Only if both §11 assignments are cited, undisputed and unequal in rank may the later band identify the source.

Missing or disputed dates block only step 3. They do not undo a verified earlier step. If direction is unknown or contradictory for plausible reuse, **review the pair**. Canonical order is not composition order. Do not substitute THEME or REJECT.

**TYPOLOGY:** use antitype → type, the later saving reality pointing to the earlier prefiguring reality. This is salvation history, not composition date. Review if the roles cannot be established.

**PARALLEL, THEME and REJECT:** undirected. Store the canonically earlier range first using the module’s order key. Source and target carry no historical meaning here.

## 6. Granularity

1. **One row = one contiguous range on each side.** Never verse × verse: a 20-verse parallel is one row, not 20 or 400.
2. **Whole verses, one book.** A range covers whole verses within one book and may cross chapter boundaries.
3. **Span rule.** Each range is the smallest contiguous span containing all the evidence on that side: the quoted words, marker, sentences developing the motif, aligned unit or typological marker. Exclude citation formulas outside the shared wording.
4. **PARALLEL** ranges cover the whole aligned unit on both sides.
5. **Gaps.** If the evidence on one side sits in two places more than three verses apart, make two rows.
6. **Composite citations.** When one later passage combines wording from two earlier passages, make one row per earlier passage, each with the source sub-range carrying it. The author named in the text does not change the target.
7. **Repeated targets.** When wording occurs in several earlier passages, link the occurrence whose context fits best. If equally fitting, use the first in canonical order and list the others in `notes`.
8. **Size cap.** Ranges longer than 60 verses are allowed only for PARALLEL; otherwise split or narrow.
9. **No overlap.** The two ranges of a row must not overlap.

The gap rule concerns separated evidence **within one side**. It is not a ban on links between nearby passages. Retrieval windows and consecutive verse-pair runs are leads, not final ranges.

## 7. Evidence and reason format

### 7.1 Exact evidence

For each quote and scriptural marker record the pinned edition or file fingerprint, scripture locator, intended occurrence and exact raw start and end. The text adapter must document the coordinate unit, origin and end convention.

Require a nonempty, verbatim, contiguous stretch of raw scripture on the correct side inside the mapped range. Exclude footnotes, editorial headings and out-of-range context. No inserted ellipses, added words or internal double quotation marks. Prefer a phrase within one verse and one printed line.

Verify the intended occurrence, not simply whether the words occur somewhere. Disambiguate repeated occurrences with the locator and span. Identical quotes require two independent checks.

Only an **exact raw match** is eligible. Normalization may locate candidates. A fuzzy score of at least 90 on a 0–100 scale suggests a correction only. Preserve the original attempt, record the correction and recheck it. A missing, ambiguous, wrong-side or out-of-range hit blocks resolution. `quote_not_found` is a validation diagnostic, not a semantic rejection reason.

### 7.2 Language evidence

English is a first filter in both directions. For a Hebrew or Greek claim, record an independent source and locator for each relied-on reading. Verify rarity separately against a specified corpus. If a link depends on a word, name its transliteration in the label or note. Omit unsupported incidental claims. Hold essential unverified claims for review.

### 7.3 Form A, required for every resolution

Python formats human-readable references from the verified quote locations, then assembles the reason in final order. A quote’s locator need not span the full passage. The stored ranges use internal OSIS-style notation.

**Different quotes:** `{label}: "{source_quote}" ({source ref}) / "{target_quote}" ({target ref})[; {short note}]`

**Identical quotes:** `{label}: "{quote}" ({source ref} = {target ref})[; {short note}]`

Brackets indicate an optional note and are not printed. Count `len(reason.split())` **after formatting**, including references, standalone `/` or `=` separators and notes. Use one line, **30 words at most**. Labels and motifs are at most **six words each**. For THEME and TYPOLOGY, the label is the nonempty motif exactly. Return violations for correction, never truncate evidence.

Do not substitute “similar”, “related”, “both talk about” or “cf.” for evidence. No commentator names, URLs or claims of authorial intent in the reason.

**Form B is staging-only.** A rule may log `{method}: {evidence}; type pending` while gathering support. It never replaces two exact spans and Form A for a resolved judgment.

## 8. Confidence

Confidence concerns agreement with a careful annotator, not authorial intent, theological certainty or a count of sources.

| Field | Meaning | Record |
| --- | --- | --- |
| `confidence_raw` | Optional producer score in \[0, 1\], not calibrated. Null for humans. | proposal |
| `p_joint` | Probability of agreement that there is a link **with the proposed type and, if directed, orientation**. | calibrated proposal |
| `p_reject` | Probability of explicit agreement that no qualifying link exists. | calibrated proposal |
| `confidence` | Selected unrounded machine probability or identified human rating for the chosen outcome. | decision |

Allow small boundary differences when the evidence-bearing cores overlap as specified in the registered plan. A different type or direction is not joint agreement. Basis and evidence still require independent checks.

Estimate `p_reject` directly or from the rejection class of a calibrated distribution. **Never subtract a typed score from one.** Disagreement with one type can mean support for another genuine link.

> [!IMPORTANT]
> With 45% ALLUSION, 45% THEME and 10% REJECT, 90% support some link, but neither type reaches 60%. The 55% not choosing ALLUSION includes the 45% choosing THEME. Only 10% chose REJECT. Send the pair to review. These hypothetical votes are not calibrated probabilities.

**Machines.** Uncalibrated rule and model proposals stay in staging. Unavailable probabilities are null, not zero. Compare **unrounded** `p_joint` for a proposed positive or `p_reject` for an explicit negative against the **provisional 0.60 minimum**. Below it, review that outcome. A displayed 0.60 cannot rescue 0.5999. Exactly 0.60 clears only the score gate. Other checks and any stricter registered threshold still apply. A display grid must not change stored machine values.

**Humans.** A human may issue an independent judgment without a machine probability. Rate the chosen outcome from **0.05 to 0.95 in steps of 0.05**, with no default. This is judgment, not calibration. The same 0.60 minimum applies to both outcomes. Below it, review rather than invert the decision.

**Calibration.** Separate non-blind development, non-blind calibration and blind evaluation by pair. Specify the producer, target, support requirements, fitting procedure, thresholds and version before enabling each automatic path. If evidence is insufficient, leave it disabled. Cross-fitting for calibration stays within non-blind data. Freeze rules, prompts, calibrators and thresholds before opening blind labels. Blind labels measure performance only, never fit or tune the system.

## 9. Records, identity and adjudication

### 9.1 Fields and record boundaries

Keep these records logically distinct. A work item is not a partially filled decision.

| Record | Content |
| --- | --- |
| Raw intake | Source and version, source row ID, original orientation, raw references and fields, signed `votes` if supplied, mapping result or diagnostic. |
| Pair staging | Versification version, unordered `pair_key`, mapped ranges, all intake IDs and families. Use `candidate` or `needs_type` as applicable. |
| Proposal | Own `proposal_id`, pair key, method, input sides, suggestion or abstention, evidence, proposed fields and nullable `confidence_raw`, `p_joint`, `p_reject`. |
| Attempt and evidence log | Original output, timestamps, edition, quote and marker locations, validation results, corrections, errors and retries. Failed attempts are not votes. |
| Review | One open `needs_review` case per pair, with blockers, relevant proposals, evidence and related collisions. |
| Decision and revision | At most one current validated conclusion per pair. Preserve immutable revisions and predecessor revision IDs. |

**Resolved decision fields:**

| Field | Requirement |
| --- | --- |
| `pair_key`, `link_id`, `revision_id` | Pair, typed claim and decision version (§9.3). |
| `source_ref`, `target_ref` | Full internal references or ranges in final order. |
| `source_start_id`, `source_end_id`, `target_start_id`, `target_end_id` | Four valid IDs supplied by the versification module. |
| `directed` | Boolean, true exactly for QUOTATION, ALLUSION and TYPOLOGY. |
| `type`, `status` | Positive type with `accepted`, or REJECT with `rejected`. Never null or pending. |
| `rejection_reason` | One §2.6 value for REJECT; null otherwise. |
| `basis`, `basis_evidence` | `scriptural` or `tradition` and verified support for TYPOLOGY; both null otherwise. |
| `motif` | Required for THEME and TYPOLOGY; optional otherwise. Six words at most. |
| `source_quote`, `target_quote`, `quote_check` | Both quotes non-null with verified raw spans; `quote_check = exact`. |
| `reason` | Final Form A string, at most 30 whitespace tokens. |
| `confidence` | Selected probability or human rating under §8. |
| `method`, `provenance` | Nonempty selected producer string and audit metadata (§9.2). |
| `lineage`, `history` | Registered families and separate edit history. |
| `canon_layer` | `catholic73` or `orthodox_extra`, determined by both sides. |
| `updated_at`, `notes` | UTC ISO 8601 timestamp for this revision; optional notes not displayed on the diagram. |

Keep `votes` on intake. On consolidation retain the maximum **per source**, never a sum. Preserve every signed original, including negative votes, and all source row IDs. Missing votes are not zero.

### 9.2 Provenance

Record `guideline_version = v1.2`, versification and text versions, `kind`, selected `method`, agreeing `contributors` and references to supporting proposals and evidence. Keep dissent and invalid attempts distinguishable from contributors.

| Kind | Method | Additional metadata |
| --- | --- | --- |
| `import` | `import:{source}@{ver}` | Source name, version, original row IDs, orientations and diagnostics. Intake only. |
| `rule` | `rule:{id}@{ver}` | Rule ID and version, code commit, configuration and evidence. |
| `llm` | `model:{name}@{ver}/prompt:{prompt_id}_{version}` | Pinned model and prompt versions, temperature, run ID, masking mode, original attempt and checker records. |
| `human` | `human:{initials}` | Initials, session, rating and whether the judgment overrides a machine recommendation. |

For **acceptance only**, record `accept_policy` as `rule_evidence`, `model_quote_confidence` or `human` according to the selected producer. For rejection it is absent or null. Every machine resolution identifies its frozen calibrator and version. An import cannot resolve a pair.

`lineage` is the union of registered source families, or an empty list if none is present. OpenBible and the Treasury of Scripture Knowledge count as one family in this project. Models, prompts, votes and editing operations add no family.

### 9.3 Pair, claim and revision identity

**Pair:** within one versification version, sort the two complete `(start_id, end_id)` ranges by module order. The resulting unordered pair is `pair_key`. It excludes type, direction, basis, producer and score. Store rival proposals under this key. An invalid input has no pair key. An unresolved pair has no `link_id`.

**Claim:** only a resolved positive or explicit REJECT receives a `link_id`:

1. Use the uppercase resolved type token. Never mint an `UNTYPED` ID.
2. For QUOTATION, ALLUSION and TYPOLOGY use source then target. Otherwise use canonical order, including for REJECT.
3. Encode `{type}|{first_start_id}-{first_end_id}|{second_start_id}-{second_end_id}` as UTF-8 using the module’s ID representation.
4. Compute SHA-256. Prefix the first 16 lowercase hexadecimal characters with `L`.

A versification change can change every ID. Treat it as a new dataset version. Check the underlying claim before assuming matching hashes represent identical records.

**Revision:** a changed resolution creates a new immutable `revision_id` pointing to predecessor revisions. Revalidate and replace the current pointer atomically. Identical replay creates no revision.

- Retyping, reranging or reversing a directed claim changes `link_id`. Preserve replaced IDs in `history.parents` and record the operation in `history.op`, for example `retype` or `rerange`. A new creation has no parents. Preserve split, merge and deduplication history.
- A basis-only or wording edit keeps `link_id` and creates a new revision. Point to the preceding **revision**, never to the same link as its own parent.
- Supersede the old revision, not the stable identifier. Retain the original judgment in history. Changed ranges also require checking the destination pair and overlap collisions.

### 9.4 Resolution, conflict and human override

**Eligibility:** compare independent recommendations, not duplicate imports, individual rule hits, retries, abstentions or routing events. Keep technical failures for repair. An incomplete or uncalibrated proposal cannot resolve merely because no alternative exists.

**Conflict:** disagreement on accept versus reject, type, ordered direction, typology basis or rejection reason sends the **whole pair** to review. Record both values, proposal IDs and evidence. Withhold the current machine result. No producer priority, higher score or majority vote settles the disagreement. Retain all alternatives and attempts. A batch limit must never discard cases.

**Machine agreement:** only unanimous, individually eligible machine judgments may resolve automatically. After agreement select one complete record for attribution: rule before model, then stable proposal ID. Never combine one record’s score with another’s reason.

**Human adjudication:** apply the active recorded human override for that version and pair **last on every run**. It can resolve disagreement but cannot waive validation. Preserve the override and dissent. A stale or invalid override requires review, not silent replacement. Blind labels are not overrides.

**Evaluation:** sample unique pairs across registered strata using opaque random item IDs, not hashes derived from type or direction. Keep the key, population memberships and weights separate. A pair in both baseline and final data is labelled once. Exclude the six controls and exposed development or calibration pairs. Lock Pass 1, including judgment, type, direction and basis, before revealing predictions and reasons in Pass 2.

Report acceptance paths separately, distinguish existing candidates from new proposals, and report false rejections, unresolved coverage and missed controls as well as precision. Masking and label swaps measure sensitivity, not proof of memorisation or a mathematical upper bound on agreement.

### 9.5 Lifecycle and invariants

This is the single transition table. `superseded` describes an earlier revision in history, not a third current decision status.

| Input or event | Where the result belongs | Current decision and live effect |
| --- | --- | --- |
| Invalid import or unresolved mapping | Raw intake and failure log; correct and revalidate. | None from this input. |
| Valid import, including reciprocal duplicate | Pair staging: `candidate`; retain all source IDs. | No new link from import. |
| Evidence without type or uncalibrated prediction | `needs_type` for untyped rule/import support; otherwise staged proposal. | No machine decision. |
| Failed parse, timeout or malformed response | Attempt log; retry or repair. | No semantic decision. |
| Conflict, uncertain direction, failed evidence gate or sub-floor score | One `needs_review` case referencing all proposals. | Withhold the current result unless a valid override resolves it. |
| Valid positive resolution, including human adjudication | Current decision: `accepted` and one positive type. | One live link. |
| Valid negative resolution | Current decision: `rejected`, REJECT and one semantic reason. | No live link. |
| Valid replacement | Supersede the prior revision in history; install the replacement atomically. | At most one current decision. |

**Invariants for resolved decisions and their supporting records:**

1. `directed` is true if and only if `type` is QUOTATION, ALLUSION or TYPOLOGY.
2. An undirected decision puts the canonically earlier range first.
3. Only resolved claims have a `link_id`, exactly as computed in §9.3. Each current decision identifies its immutable revision.
4. `basis` and `basis_evidence` are present exactly for TYPOLOGY. The prefix matches the basis and the marker or human citation checks pass.
5. A positive type requires `status = accepted` and null `rejection_reason`.
6. REJECT requires `status = rejected` and exactly one §2.6 reason. Together with invariant 5 these are the only combinations. No null type or pending status.
7. The outcome clears §8 and all evidence gates. `accept_policy` is present only for acceptance. Machine resolutions identify their calibrator.
8. Machine `confidence` is the selected unrounded calibrated probability. Human `confidence` is an explicit grid rating. Raw scores are nullable proposal fields in \[0, 1\] and null for humans.
9. Both complete ranges exist, are unambiguous, each stays within one book and they do not overlap. A range longer than 60 verses requires PARALLEL.
10. Both quotes are non-null, independently located and `exact`. Scriptural markers require exact raw spans. Other checker states are non-final.
11. The reason follows Form A, contains both quotes in final order (once if identical) and has at most 30 whitespace tokens after formatting. The label has at most six words.
12. Any motif has at most six words. THEME and TYPOLOGY require a nonempty motif identical to the label.
13. Preserve all signed votes and intake IDs. Retain the maximum per source on consolidation, never the sum of duplicates.
14. `lineage` contains only distinct registered source families, never a model. Agreeing contributors and dissent are distinguishable.
15. `canon_layer` matches the books of both ranges.
16. At most one current revision exists per pair. Do not publish two same-type links whose ranges overlap on both sides, respecting direction for directed links and either alignment for undirected ones. Review nonidentical collisions; do not silently merge them.

### 9.6 Illustrative record layout

Take §2.5 with Genesis presented as A and 1 Peter as B. This is not a verified decision. No IDs, offsets or confidence values are assumed.

| Stage | What belongs here |
| --- | --- |
| Mapping | Preserve input order. Once mapped, group the complete ranges under one unordered `pair_key`. |
| Proposal | Suggested TYPOLOGY, `basis = scriptural`, motif `Flood rescue prefigures baptism`, the two side quotes and marker from §2.5. No typed ID. |
| Evidence | Verify the Genesis and 1 Peter quotes separately, plus the marker inside B. Record the edition, raw spans and any required language evidence. |
| Orientation | If supported, B becomes source `1Pet.3.20-1Pet.3.21`; A becomes target `Gen.6.14-Gen.7.23`. Move evidence with the sides. `directed = true`. |
| Pending | Missing marker evidence requires review. An uncalibrated machine stays in staging even if both quotes match. No live arc. |
| Conditional resolution | Only after all gates pass, assemble §2.5’s Form A, select confidence and method, record `guideline_version = v1.2`, compute the typed ID and create the first revision. |

A verified basis-only correction creates another revision of the same typed claim. A different type requires a new typed ID and a `retype` history entry.

## 10. Base text, references and canon layers

### 10.1 Base text

Use the World English Bible, Catholic Edition, distributed by eBible.org. Pin its files and fingerprints. Keep raw scripture, display text and `norm_text` separate. Preserve the mapping to raw scripture and distinguish it from editorial material.

Call a changed or normalized copy **xref73 verse text**, not WEBC. Normalized offsets are not raw coordinates. Another translation may suggest a candidate, never supply a substitute quote. WEBC is the project’s public-domain base text. Check the terms and attribution of other inputs separately.

### 10.2 References and numbering

Use the versioned versification module’s numbering. TVTMS Standard was the planned scheme in v1.1; the actual pinned module is authoritative. Do not infer IDs or canonical order from display strings.

Write OSIS-style `Book.Chapter.Verse` references such as `Matt.1.23`, with both endpoints for ranges such as `1Pet.3.20-1Pet.3.21`. Store the four master IDs separately. Use the module’s order key.

Validate both complete ranges: endpoints, intervening verses, order, mapping coverage, contiguity, book boundaries, canon and non-overlap.

| Intake condition | Action |
| --- | --- |
| Malformed reference or required endpoint absent from the master list | Quarantine as `bad_reference`. No invented ID for the bad reference. |
| Missing or ambiguous mapping, including an unproven split | Quarantine with the actual diagnostic. Uncertainty is not `out_of_scope`. |
| Excluded book or overlapping sides | Quarantine as `out_of_scope`. |
| Equivalent or reciprocal valid import | Consolidate under the same pair, retaining orientations, IDs and votes. `duplicate` is a consolidation event. |

A failed intake row yields neither `pair_key` nor `link_id`. Retain it for correction and reconciliation. The master list, not a printed example or model, decides whether a verse exists.

### 10.3 Places to check twice

These are warnings, not conversion rules.

- **Psalms:** superscriptions and Greek, Latin and English numbering vary. Check the actual passage, not a presumed offset.
- **Malachi and Joel:** check chapter boundaries around Malachi 3–4 and Joel 2–4 against the source mapping.
- **Sirach:** verify numbering and passage identity, especially for free proposals.
- **Daniel and Esther:** the earlier draft identified Greek-form codes `DAG` and `ESG`. Verify the actual files, additions and segment boundaries. A book-level flag does not identify every Greek addition.
- **Letter of Jeremiah:** check separate numbering versus inclusion with Baruch. Do not double count it.

### 10.4 Canon layers

`catholic73` covers the 46 Old Testament and 27 New Testament books, including the Greek portions of Esther and Daniel and the Letter of Jeremiah associated with Baruch 6. Both sides must be in the Catholic layer.

`orthodox_extra` applies when either side lies in an explicitly enabled extra book. Possibilities include 1 Esdras, 3 Maccabees, Prayer of Manasseh, Psalm 151, 4 Maccabees and 2 Esdras. This is not an adopted list. Keep this layer disabled until scope, text authority, mappings and mixed-edition evidence are defined. Never label other scripture as WEBC.

## 11. Date bands: `docs/book_dates.csv`

Use this file only for §5’s last direction step. A date is not evidence of textual dependence. This guideline assigns no books to bands.

| Column | Requirement |
| --- | --- |
| `book` | Master-list book code. One row per assigned book. |
| `date_band` | A band below for the book’s final form, supported by the cited source. |
| `source_citation` | Verifiable author, title, year and page or comparably precise locator. |
| `disputed` | `yes` or `no`. |

| Rank | `date_band` | Period |
| --- | --- | --- |
| 1 | `pre_exilic` | Before the fall of Jerusalem (587/586 BC) |
| 2 | `exilic` | 587/586 to 539 BC |
| 3 | `persian` | 539 to 332 BC |
| 4 | `hellenistic` | 332 to 63 BC |
| 5 | `roman` | From 63 BC for books outside the New Testament |
| 5 | `nt` | New Testament books |

`roman` and `nt` share rank 5 and cannot break a tie. Mark disputed dating when credible final-form dates or composition span multiple bands. Omit uncited rows. Missing, uncited or disputed assignments cannot decide direction through this fallback. A book-level table cannot resolve every composite passage.

## 12. Known uncertainties and decisions still open

- **Text and mapping:** pin the actual WEBC files, master list, versification version and segment mappings. Verify all six controls locally. The optional extra canon and mixed-text policy remain undecided.
- **Independent evidence:** obtain cited date rows, language locators, separate rarity checks and human verification of tradition. The suggested leads in §2 are not evidence records.
- **Heuristics:** roughly four content words, the three-other-passages challenge, the three-verse evidence gap and the 60-verse cap have distinct meanings. Do not turn retrieval heuristics into decisions. Version any approved changes.
- **Quote checks:** document the raw coordinate convention and fuzzy suggestion algorithm. A score of 90 or above only suggests a correction. Exact raw verification remains mandatory.
- **Scoring:** 0.60 is a provisional minimum for both outcomes, not permission to automate. The human grid does not govern machine gating. Preregister calibration targets, support requirements, splits, thresholds and freeze criteria.
- **Evaluation:** register blind allocation, handling of population overlap, core-boundary agreement, uncertain labels, intervals and missed-link reporting. Report unavailable estimates and disabled automation honestly.

## 13. Changelog

- **v1.2 (draft):** separates intake, proposals, review, decisions and revisions. Retains the five positive tests, §3 precedence and split rule, §6 granularity and §7 length limits. Requires raw evidence and Form A for every resolution. Replaces unresolved-direction fallback with review. Separates positive joint agreement from explicit rejection agreement. Keeps uncalibrated machines in staging, protects blind labels from fitting and preserves conflicts, human overrides and revision history.
- **v1.1 (2026-12-02):** adopted WEBC as the base text, delegated numbering to the versification module, separated source families from edit history and introduced typed hashes, producer provenance, reason fields and the date-band table.
- **v1 (2026-12-01):** first draft.
