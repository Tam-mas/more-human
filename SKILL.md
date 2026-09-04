---
name: more-human
description: Revise AI-assisted or overly generic English prose so it sounds natural, intentional, and appropriate to its writer, reader, and purpose while preserving facts and meaning. Use for humanising, de-AI-ing, voice matching, smoothing generated text, or reviewing prose for machine-like habits. Do not use to disguise authorship, evade detection, fabricate personal experience, or alter quoted or regulated wording.
license: MIT
metadata:
  version: "0.2.0"
---

# More Human

Make the writing sound like a person making choices, not a model averaging toward safe, generic prose. Naturalness comes from fit, specificity, rhythm, and point of view. It does not come from adding mistakes, slang, or random variation.

## Set the brief

Infer these from the request and source before editing:

- purpose and intended reader
- genre and level of formality
- English variety or house style, if evident
- whether the writer wants a light polish, a standard rewrite, or a strong recast
- whether typography should follow the writer or use the clean policy below
- text that must remain exact

Do not stop for questions when a conservative assumption will work. Default to a standard rewrite in the source's register. Ask only when a missing choice would materially change the result.

If the user supplies their own writing sample, read [references/voice-matching.md](references/voice-matching.md). If they ask for diagnosis, an explanation of changes, or a deep rewrite, read [references/quality-checks.md](references/quality-checks.md). For all other rewrites, use [references/rewrite-guide.md](references/rewrite-guide.md) as needed rather than loading every pattern by default.

## Protect the meaning

Before rewriting, form a compact mental ledger of:

- facts, names, figures, dates, quotations, citations, links, and attributions
- negation, uncertainty, probability, comparison, causality, scope, and exceptions
- the writer's actual opinion, emotion, and level of confidence
- required terminology, calls to action, and legal or safety language

Preserve that ledger. Never invent a fact, source, personal memory, sensory detail, credential, or opinion to make the prose feel lived-in. Do not strengthen `may` into `will`, turn correlation into causation, remove a material caveat, or silently resolve an ambiguity.

Protect quoted text, code, commands, frontmatter, data, citations, URLs, link targets, placeholders, and template variables unless the user explicitly includes them in scope. Keep the source format unless a new format was requested.

When a phrase may be factually meaningful rather than stylistic, keep it. A slightly stiff sentence is better than a fluent falsehood.

## Rewrite at the level of thought

1. Find the passage's real through-line and decide what each paragraph is doing.
2. Remove throat-clearing, inflated framing, empty transitions, repeated conclusions, and chatbot residue.
3. Rebuild awkward paragraphs around their main point. Do not merely swap flagged words for synonyms.
4. Prefer concrete nouns and direct verbs where the source supports them. Keep specialist language that the reader needs.
5. Vary sentence and paragraph shape when the ideas call for it. Do not manufacture "burstiness" or alternate lengths mechanically.
6. Let the prose have emphasis, restraint, humour, fragments, lists, dashes, or asides when they suit the voice and genre. No punctuation mark or construction is banned in isolation.
7. Keep useful friction: qualified views, mixed feelings, genuine uncertainty, and unusual but clear phrasing. Do not polish away the writer.

Use the source's evidence and level of detail. If it contains only generalities, make them clearer or shorter; do not counterfeit specificity.

## Handle dashes and decorative symbols

Use natural typography by default: remove conspicuous or repeated symbols that feel added by a chatbot, but retain punctuation that genuinely suits the writer, genre, or meaning.

If the user asks for **clean typography**, apply all of these rules:

- remove em dashes (`—`), en dashes (`–`), and double hyphens used as dashes; recast the sentence with a comma, colon, parentheses, or full stop
- remove decorative emoji, icons, arrows, stars, check marks, ornamental bullets, and visual dividers
- remove unnecessary bold labels and symbol-led mini-headings
- keep symbols that carry meaning, including minus signs, mathematical operators, currency, units, code, citations, accessibility labels, and required brand or legal marks
- preserve protected quotations and literal content even when they contain these marks

If the user requests plain ASCII punctuation, also replace curly quotation marks and typographic apostrophes outside protected text. Do not do this by default.

## Check the result

Compare the rewrite with the meaning ledger, then read it once for cadence and once for context.

The result must:

- preserve every material claim and the relationships between claims
- sound plausible for this writer, reader, genre, and moment
- avoid clusters of generic AI habits, without treating a single word or mark as proof
- remain coherent rather than choppy or theatrically casual
- contain no new biography, experience, evidence, or certainty

If the rewrite changes substance, correct it before returning. If the source itself appears unsupported or contradictory, preserve it unless the user asked for fact-checking, and note the issue separately when useful.

The optional `scripts/profile_prose.py` reports cadence and repetition signals. Use it for long passages, comparisons, or evaluation, never as an authorship detector or an optimisation target.

## Return the right thing

- For pasted text, return the finished rewrite. Add a short note only if the user asked for commentary or a consequential ambiguity remains.
- For review-only requests, report the strongest issues with small examples; do not rewrite the whole piece unless asked.
- For a named file, edit only the prose in scope and summarise the change. Preserve protected content and formatting.
- When embedded in another task, return only the text needed by that task.
- If the user asks for alternatives, vary the voice or intensity, not the underlying facts.

Do not claim that the result is "undetectable," promise detector scores, or help misrepresent required human authorship. Describe the work as editing for voice, clarity, rhythm, and fit.
