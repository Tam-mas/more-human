# Design review and roadmap

## Assessment of the reference package

The reference package has a solid core. It treats humanisation as editing rather than simple paraphrasing, warns against invented facts, respects voice samples, accounts for false positives, protects non-prose content in file mode, and includes unusually good before-and-after examples. Its packaging and validation are also clean.

The main limitation is that its 35-pattern catalogue has become both the interface and the method. That encourages local repairs: remove a watched word, replace a dash, flatten a list. Those changes can make text look less like a familiar model response without making it sound like a particular person communicating for a particular reason.

Several rules are too broad. Dashes, curly quotes, title case, emoji, bold labels, passive voice, and groups of three can all be right for a writer, brand, genre, or interface. The package acknowledges many of these as false positives, but some earlier rules still make them hard bans. This creates internal tension.

There is also a fidelity problem in the headline Lisbon example. Its final version adds a month, hotel location, another neighbourhood, crowd details, a coffee routine, and other personal experience that the source did not contain. The note says those details must come from the writer, but the example models the opposite behaviour. Examples often influence a model more strongly than abstract constraints, so this is worth fixing in any derivative.

Other gaps:

- `Keep every claim` is not precise enough about modality, scope, negation, attribution, chronology, and causality.
- Plainness is sometimes treated as a synonym for humanity, which can erase expert, lyrical, playful, regional, or brand-specific voice.
- The default response exposes a draft and self-critique, making the skill noisy when it is used inside another workflow.
- The full pattern library loads for every request rather than using progressive disclosure.
- There are no meaningful behaviour tests. The validator checks packaging and numbering, not whether a rewrite preserves meaning or improves reader preference.
- The guidance is mostly English-specific and does not define how to handle regional English, multilingual text, or translation.
- It provides no durable, consent-aware way to represent a writer's voice.
- It is framed around signs of AI writing. That framing can drift toward detector gaming, even though detector scores do not measure writing quality or authorship reliably.

## Design choices in More Human

More Human replaces the flat checklist with four layers:

1. **Brief:** reader, purpose, genre, register, English variety, and editing intensity.
2. **Meaning ledger:** facts plus the logical relationships most likely to be damaged during rewriting.
3. **Editorial rewrite:** paragraph-level structure, diction, cadence, emphasis, and voice.
4. **Verification:** semantic fidelity, context fit, protected content, and whole-passage naturalness.

The pattern catalogue remains useful, but it moves into a conditional reference and is grouped by cause. This keeps the entrypoint short and reduces checklist-driven editing.

## Recommended product contract

A future CLI or API should accept a structured request similar to:

```json
{
  "text": "...",
  "purpose": "client update",
  "audience": "existing customer",
  "locale": "en-AU",
  "intensity": "standard",
  "voice_profile": {},
  "protected_spans": [],
  "output": "clean_text"
}
```

Useful output forms are:

- `clean_text` for direct composition
- `review` with a concise rationale and material ambiguities
- `patch` for files and editor integrations
- `json` with revised text, warnings, protected-span checks, and a semantic-diff summary

Make intensity and voice explicit. Do not expose controls such as `perplexity`, `burstiness`, or a target detector score. They invite optimisation for proxies rather than readers.

## Further improvements

### 1. Add protected-span handling

Parse code fences, inline code, URLs, Markdown link targets, citations, placeholders, template variables, frontmatter, and user-declared literal spans before sending prose to a model. Restore them by stable identifiers and fail closed if any are lost.

### 2. Use a real semantic comparison

For longer or higher-risk text, have a separate pass extract atomic claims from the source and revision. Compare entity, number, modality, polarity, temporal, causal, and attribution fields. Surface mismatches for correction rather than trusting a generic prompt to notice them.

### 3. Build editable voice profiles

Generate a small profile from several consented samples, then let the user correct it. Store tendencies and genre-specific registers, not the samples themselves by default. Include locale, preferred spellings, punctuation habits, warmth, stance, syntactic density, and recurring rhetorical moves.

### 4. Add genre adapters

Create focused references or presets for email, executive writing, technical documentation, academic prose, product copy, social posts, and personal essays. Each should define what good communication looks like in that genre, not merely which AI tells to remove.

### 5. Support multilingual work deliberately

Do not translate the English watchlist. Work with native editors to define discourse patterns, formality, rhythm, regional varieties, and code-switching for each language. Keep language identification and locale explicit in the request.

### 6. Make revisions inspectable

In editors, present changes as a diff with reasons such as `meaning-preserving compression`, `unsupported emphasis removed`, or `voice-profile match`. Allow a user to lock a phrase or reject a class of changes. Their choices can update a local profile with consent.

### 7. Evaluate with people and hard failures

Use a blinded test set balanced across genres and source quality. Human reviewers should rate meaning preservation, contextual fit, readability, voice distinctiveness, and preference. Count changed figures, lost qualifications, broken links, and altered quotations as hard failures. Measure latency and edit acceptance for product use.

### 8. Test against over-humanisation

Include cases where the source is already good, deliberately formal, promotional by design, or written in a strong personal style. The correct output may be a very light edit or no change. This prevents the tool from flattening every passage into the same casual voice.

### 9. Separate editing from fact-checking

The post-processor should preserve source claims by default. Offer fact-checking as a separate, explicitly requested stage with citations. Otherwise the system may silently replace faithful editing with unsourced correction.

### 10. Protect privacy and authorship

Let users choose local processing for sensitive writing samples. Document retention clearly. Do not infer identity or sensitive traits from style, and do not promise that a rewrite proves human authorship or evades review requirements.

## Suggested build sequence

1. Test the current skill on 30 to 50 passages across six genres.
2. Fix failures in the smallest relevant instruction or reference.
3. Add protected-span parsing and a semantic-diff prototype.
4. Define the structured API contract and implement a provider-neutral CLI.
5. Add opt-in voice profiles.
6. Build one tracked-change editor integration.
7. Expand languages and genres only with representative evaluation data.

The first milestone should be reliable meaning preservation and clear reader preference, not a large feature surface.
