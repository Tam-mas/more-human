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

Any unsupported change is a defect, even if the new sentence reads better.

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

Run regression cases for numbers, citations, hedged claims, negative statements, technical terms, quotations, Markdown links, code fences, tables, and very short copy.

## Using the prose profiler

`scripts/profile_prose.py` gives descriptive signals such as sentence-length spread and repeated openings. Compare a source and revision with:

```bash
python3 scripts/profile_prose.py source.md revision.md
```

Use the output to notice sameness, not to chase target numbers. Healthy values change by genre, writer, and text length.
