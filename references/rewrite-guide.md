# Rewrite guide

Use this guide when a passage needs more than a light copy-edit. These are diagnostic clusters, not a checklist of forbidden words.

## What makes prose feel generic

### Inflated framing

Watch for ordinary facts presented as pivotal, transformative, enduring, iconic, or part of a sweeping landscape. Remove the claim of importance unless the source establishes it. State what happened and why it matters in this context.

Also question:

- promotional adjectives that do not help the reader picture or judge anything
- name-dropping used as a substitute for relevant evidence
- endings that announce a bright future without giving a concrete next step
- stock sections about challenges, opportunities, or broader implications

### Simulated analysis

AI-assisted prose often attaches interpretation without earning it: trailing `-ing` clauses, abstract nouns, grand metaphors, false `from X to Y` ranges, or claims about what something symbolises. Keep an interpretation only when the source gives a reason for it.

Do not replace one decorative abstraction with another. Turn it into a specific relationship, or cut it.

### Inflated attribution

Generated prose credits opinions to an authority it cannot name, and inflates how many people hold them: `experts argue`, `observers have noted`, `industry reports suggest`, `several publications`, `critics have described`, `scholars generally agree`. One source becomes a consensus. A closed list acquires a `such as` and becomes an open one.

Treat this as a meaning defect, not a style defect. `Some researchers question the finding` and `one 2019 paper questions the finding` are different claims, and the second is the one the source can support.

The repair depends on what the source actually contains:

- if it names the holder of the view, name them
- if it supports one source, say one
- if it supports nothing, keep the claim as it stands and flag it

Do not resolve the vagueness by inventing an attribution that sounds plausible. Do not quietly delete a hedge to sidestep the problem either, because that converts an unsupported opinion into a bare assertion.

### Coverage in place of content

A related habit substitutes evidence that a subject was written about for evidence about the subject: the profile appeared in trade publications, the work received independent coverage, the person maintains an active social media presence, the study was widely cited. The reader learns that attention exists but nothing about what the attention said.

Where the source gives the substance, use it. Where it gives only the fact of coverage, keep that fact small and specific rather than letting it stand in for a description.

### Model-shaped discourse

Common clusters include:

- announcing the explanation before explaining it
- restating a heading in the first sentence
- forcing parallel lists or groups of three
- repeating the conclusion in slightly different words
- raising an implausible objection or alternative only to dismiss it
- using `not only X but Y`, `it is not X, it is Y`, `X rather than Y`, or a row of clipped fragments for drama
- correcting a misconception the reader never held
- conceding that a subject is minor, then explaining its importance anyway
- closing with an offer to continue, a reassurance, or a generic summary

Keep real objections, meaningful contrasts, useful signposting, and deliberate repetition. The issue is empty structure, not the construction itself.

### Lexical averaging

Words such as `crucial`, `pivotal`, `vibrant`, `delve`, `showcase`, `underscore`, `landscape`, `tapestry`, `foster`, `enhance`, and `leverage` can accumulate in generated prose. A single occurrence may be exact. Rewrite the cluster, not the token.

Prefer the verb that names the action. `Is`, `has`, and `does` are often better than `serves as`, `boasts`, or `facilitates`, but variety is not a reason to flatten precise language.

The vocabulary drifts, which is the strongest argument against keeping a fixed list. `Delve` was the notorious marker of 2023 and early 2024 and had largely disappeared by 2025. Output from the middle of that decade leans instead on `emphasising`, `highlighting`, `showcasing`, `enhance`, and `align with`, and different vendors have different favourites. Any specific list, including this one, describes a moment rather than a rule, so read for density and co-occurrence: several of these in one short passage says more than any single word ever does.

### Avoided copulas

Generated prose reaches past `is` and `has` for something that sounds weightier: `serves as`, `stands as`, `functions as`, `represents`, `marks`, `boasts`, `features`, `offers`, `maintains`. Definitions acquire `refers to` as though the subject were the word rather than the thing. Plain statements grow into small narratives, so `was a candidate` becomes `ventured into politics as a candidate`.

The effect is a sentence that promises more than it delivers. Restore the copula where the source supports the simpler claim. Keep the fuller verb when it carries real information: a building that genuinely functions as something other than what it was built for is worth saying that way.

### Vague association

Related habit, different mechanism: rather than stating a relationship, the prose gestures at one. Someone is `associated with` an organisation, `connected to` a project, `linked with` a movement, or `identified as being involved in` leadership.

Ask what the actual relationship is. If the source says a person ran a company, say so. If the source is genuinely vague, keep the vagueness but make it visible as vagueness rather than dressing it as a finding, and flag it if the imprecision looks load-bearing.

### Unnaturally even rhythm

Generated prose often settles into paragraphs of similar size and sentences with the same clause pattern. Change the rhythm by following the thought:

- combine steps that belong together
- give an important qualification its own sentence
- allow one short sentence to land, but avoid a procession of punchlines
- vary paragraph length when the argument changes gear
- use transitions only when the relationship is not already obvious

Do not add fragments, parentheticals, slang, contractions, or rhetorical questions by quota.

### Punctuation and decorative symbols

Generated responses often overuse em dashes, emoji, arrows, check marks, sparkle icons, ornamental bullets, horizontal dividers, and bold mini-headings. Remove them when they are decorative, repeated, or out of character for the source.

An em dash is not inherently artificial. Keep occasional dashes when the writer uses them naturally or the sentence benefits from the interruption. When clean typography is requested, replace every unprotected em dash, en dash, and dash-like double hyphen with ordinary punctuation or a recast sentence.

Never remove a meaningful symbol merely to simplify the page. Mathematical operators, negative signs, currency symbols, units, citations, trademarks, accessibility marks, code, and literal quotations may be part of the content.

Symbols that arrived with the tool rather than the writer are a separate matter, and so are stray citation markers, unfilled placeholders, and copied interface formatting. See [machine-residue.md](machine-residue.md).

### False warmth or counterfeit personality

Remove automatic praise, instant agreement, stagey candour, and borrowed intimacy. Do not manufacture a personal anecdote, sensory detail, joke, strong preference, or emotional reaction.

When the source already contains personality, retain its texture: mixed feelings, self-correction, dry understatement, a specific aside, or a phrase the writer clearly chose on purpose.

## Context changes the edit

### Technical and reference writing

Optimise for precision, navigability, and stable terminology. Repetition can be useful when synonyms would blur a technical distinction. Keep real warnings and explicit scope. Prefer examples over personality.

### Academic, policy, legal, and medical writing

Preserve qualifications, attribution, defined terms, citation placement, and the difference between evidence and interpretation. Do not simplify away uncertainty. Natural does not mean casual.

### Business writing

Name the decision, owner, constraint, or next action when the source provides it. Remove ceremonial language and vague momentum. Keep conventional headings when readers use them to scan.

### Marketing and product writing

Persuasion is allowed. Replace unsupported superlatives with evidence, concrete benefits, or a clear point of view. Do not neutralise a deliberate brand voice merely because it is polished.

### Personal and creative writing

Preserve idiosyncrasy and unevenness that carries intention. Strong recasting is safe only when the user's voice is known. Never invent lived experience.

### Short interface text

Judge the text by the action it supports. Consistency, space, accessibility, and established product terminology matter more than sentence variety.

## Editing intensity

- **Light:** correct obvious stiffness and residue while retaining structure and most wording.
- **Standard:** rebuild sentences and some paragraphs while preserving order, register, and all meaning. Use this by default.
- **Strong:** reorganise the piece around its argument and voice. Use when requested or when the current structure is the main problem.

Intensity controls editorial freedom, not factual freedom.
