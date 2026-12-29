# User guide

## Start with a private profile
Use a stable candidate ID, approved CV, confirmed employment and education, skills with concrete evidence, verified links and preferred document style. Record source, date and scope for each material claim. Ask before storing new facts. Use a different chat and private candidate folder for each individual.

## Process one vacancy
1. Paste a role or link.
2. Select assessment only, exact changes and/or cover letter in chat, Google Docs, or Word/PDF.
3. Check employer, eligibility, salary and evidence; answer the missing-evidence questions.
4. Review the YAY / CONDITIONAL YAY / NAY decision.
5. Only when authorised and feasible, review tailored copy. For full files inspect final formatting after all edits and conversion.
6. Manually decide whether to apply.

A licence or registration does not guarantee sponsorship for a particular job. A score is a judgement, not a probability. Verify immigration requirements with current official sources or qualified advisers.

## Optional checker format
See examples/assessment.json. Select the active candidate and match every evidence record ID. evidence status: direct, transferable, unknown, gap. essential is a boolean. hard_gates values: pass, fail, unknown; include all applicable gates or set not-applicable explicitly by omitting with documented rationale in your private worksheet. Scores are integer category judgements within bounds. output is assessment, amendments, google_docs, or files. For files/docs, final_checks is a map of true/false/null assertions (identity, font, header_links, hierarchy, spacing, page_count, visual_review, data_privacy). Null means unverified. Confirm every applicable check yourself, including whether the candidate has approved the actual final file. Setting true does not independently prove a real check passed. For non-applicability (e.g. no links requested), check absence against the approved master before asserting true.

The checker blocks drafting when gates are unresolved or essential evidence is missing; it also prevents release of selected full documents with incomplete/failed checks. For conditional fit without blocked evidence, human review is still needed. It does not automatically judge content quality or generate application text.
