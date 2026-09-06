# Quality checks

Use these checks for diagnosis, strong rewrites, high-stakes prose, or comparison testing.

## Semantic fidelity

Compare source and revision for:

- entities, figures, dates, units, quotations, citations, and links
- polarity and negation
- modal force: `can`, `may`, `should`, `must`, `will`
- quantities and scope: `some`, `most`, `all`, `only`, `at least`
- chronology and conditions
- cause, correlation, contrast, and attribution
- promised actions and deadlines

Check attribution strength as carefully as the claims themselves. A revision that turns one named source into `researchers`, widens a closed list with `such as`, or upgrades a single review into `critics`, has changed the evidence even though every fact survives. Count the sources the source text actually supports.

Any unsupported change is a defect, even if the new sentence reads better.

## Defects the rewrite must not hide

Check that editing has not removed the reader's ability to see a problem:

- unsupported claims that now read as settled
- attributions that were vague and are now merely fluent
- citations that cannot be resolved, or that do not support the sentence attached to them
- placeholders and missing values silently filled
- speculation about what sources do not say, presented as a finding

A passage can improve on every stylistic measure and get worse overall. Where the source is unsound, the correct output is a clear rewrite plus a note about the defect, never a smoother version of the same error.

## Context fit

Ask whether the revision fits the actual job:

- Can the intended reader understand and act on it?
- Does it retain necessary formality and domain terminology?
- Is the level of warmth credible for the relationship?
- Does formatting still serve scanning and accessibility?
- Would the writer plausibly choose this degree of confidence?

## Naturalness

Judge the passage as a whole:

- Is there a discernible point rather than a polished cloud of abstraction?
- Does each paragraph do new work?
- Do sentence boundaries follow emphasis and thought?
- Is repetition purposeful?
- Are details concrete only where the source earns them?
- Does personality come from stance and selection, not decoration?

Do not score a text by counting banned words. Clusters and context matter.

## Useful evaluation protocol

For product testing, create a blinded set across several genres. Ask reviewers to rate:

1. meaning preservation
2. contextual appropriateness
3. ease and pleasure of reading
4. distinctiveness of voice
5. preference between source and revision

Also record factual defects and protected-format breakage as hard failures. Keep reviewer preference separate from claims about whether text was written by a person. AI detectors are not a reliable quality metric.

## Why authorship claims stay out of scope

The separation is not squeamishness. It reflects what the evidence supports:

- automated detectors beat chance but carry error rates high enough to ruin an individual case, and paraphrasing or reformatting degrades them further
- people are close to chance at the same task, and readers who are confident are not reliably better
- human and machine prose are converging, because writers read model output all day and some of them adjust toward it, or away from it, on purpose
- the specific markers move: a word that flagged a model in 2023 may say nothing in 2026

None of this makes the patterns useless. It makes them evidence about how a passage reads, not about who produced it. Report what the prose does. Do not report a verdict on its origin, and do not let a reviewer's guess about authorship stand in for a judgement about quality.

Run regression cases for numbers, citations, hedged claims, negative statements, technical terms, quotations, Markdown links, code fences, tables, and very short copy.

## Using the prose profiler

`scripts/profile_prose.py` gives descriptive signals such as sentence-length spread and repeated openings. Compare a source and revision with:

```bash
python3 scripts/profile_prose.py source.md revision.md
```

Use the output to notice sameness, not to chase target numbers. Healthy values change by genre, writer, and text length.
