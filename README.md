# More Human

More Human is an editorial skill for turning AI-assisted or generic prose into something that sounds intentional, natural, and fitted to its writer and reader. Meaning stays put; it doesn't invent experience, plant errors, or bolt on decorative slang to fake a pulse.

Current version: **0.3.0**

This first release ships as a portable Markdown skill, plus a small, dependency-free prose profiler for evaluation. The profiler reads for rhythm and repetition; it's not an AI-authorship detector, and it doesn't try to be.

## Why this differs from the baseline

The reference Humanizer project has a strong catalogue of recurring AI tells and solid safeguards against invented facts. More Human borrows those strengths but shifts where the weight sits:

- context and communicative purpose come before a fixed list of tells
- a semantic ledger protects modality, scope, attribution, causality, and other easy-to-damage meaning
- voice gets modelled from distributions and recurring choices, not copied phrases
- no word, punctuation mark, sentence length, or construction is universally banned
- revision happens at paragraph and argument level, not by synonym substitution
- the default response is the finished text, so the skill composes into other tasks
- diagnostics stay separate from authorship claims and detector evasion
- a defect of substance gets flagged, never smoothed over: polishing an unsound sentence only makes it harder to catch

## Package

```text
more-human/
├── SKILL.md
├── agents/openai.yaml
├── references/
│   ├── machine-residue.md
│   ├── quality-checks.md
│   ├── rewrite-guide.md
│   └── voice-matching.md
├── scripts/
│   ├── profile_prose.py
│   └── validate-package.py
├── AGENTS.md
├── DESIGN.md
├── LICENSE
└── NOTICE.md
```

## Quick start

Call it directly, with a prompt like:

```text
Use $more-human to give this a standard rewrite. Keep the facts and Markdown intact.
```

Or hand it two or three samples of your own writing and ask it to match your voice.

### Remove em dashes and decorative symbols

More Human runs two typography modes:

- **Natural typography**, the default, strips out conspicuous or repeated chatbot decoration but leaves punctuation alone where it actually fits the writer and the genre.
- **Clean typography** goes further: em dashes, en dashes, dash-like double hyphens, decorative emoji, arrows, stars, check marks, ornamental bullets, visual dividers, and unnecessary bold mini-headings all go. Symbols that carry real meaning (in mathematics, money, units, code, citations, quotations, trademarks, accessibility text) stay untouched.

Ask for the stricter mode with something like:

```text
Use More Human with clean typography. Remove em and en dashes, emoji,
decorative symbols, visual dividers, and unnecessary bold labels. Preserve
all facts, quotations, code, links, and symbols that carry meaning.
```

Add `Use plain ASCII punctuation` if you also want curly quotation marks and typographic apostrophes swapped out.

## Install in Claude

### Claude on the web or desktop

1. Zip the whole `more-human` folder, not just `SKILL.md`: the references and scripts are part of the skill.
2. In Claude, turn on **Code execution and file creation** if your plan requires it.
3. Open **Customize > Skills**.
4. Click **+**, then **Create skill**, then **Upload a skill**.
5. Upload `more-human.zip` and enable it.
6. Ask Claude to `Use More Human`, or just describe a matching editing task; Claude can pick the skill on its own.

Anthropic stores custom skills separately across claude.ai, Claude Code, and the Claude API, so installing it on one surface won't install it on the others. See Anthropic's [guide to using skills](https://support.claude.com/en/articles/12512180-use-skills-in-claude) and [Agent Skills overview](https://platform.claude.com/docs/en/agents-and-tools/agent-skills/overview).

### Claude Code

For your whole user account:

```bash
mkdir -p ~/.claude/skills
cp -R /path/to/more-human ~/.claude/skills/more-human
```

Or scoped to a single project:

```bash
mkdir -p .claude/skills
cp -R /path/to/more-human .claude/skills/more-human
```

If the skill doesn't show up, start a new session: Claude Code discovers folders under `~/.claude/skills/` and `.claude/skills/` automatically.

## Install in ChatGPT and Codex

### ChatGPT desktop app

Standalone skills work in the ChatGPT desktop app today. Open **Skills** in the sidebar, use whatever create-or-upload option your version shows, and select `more-human.zip`. Once it's enabled, type `@` and pick **More Human**, or just ask for a matching rewrite and let ChatGPT activate it on its own.

OpenAI treats standalone skills and plugin-packaged skills as separate things. Standalone skills work in the desktop app, Codex CLI, and the Codex IDE extension; to reach ChatGPT on web or mobile, package More Human as a plugin instead. See OpenAI's [Build skills](https://learn.chatgpt.com/docs/build-skills) guide.

### Codex CLI or IDE extension

For a single repository:

```text
.agents/skills/more-human/
```

For every project:

```text
~/.agents/skills/more-human/
```

Restart Codex if it doesn't pick up the skill. Invoke it explicitly:

```text
$more-human Rewrite this with clean typography and preserve every claim.
```

Per OpenAI's current guidance, Codex scans `.agents/skills` from the working directory up to the repository root, and uses `~/.agents/skills` for anything user-wide.

## Build the upload archive

From the directory containing `more-human`, run:

```bash
zip -r more-human.zip more-human \
  -x '*/.DS_Store' '*/__pycache__/*' '*.pyc'
```

## Validate

```bash
python3 scripts/validate-package.py
```

The validator checks the package structure and runs a smoke test of the profiler.

See [DESIGN.md](DESIGN.md) for the full baseline assessment, product contract, risks, and recommended build sequence.

## Product directions

A skill is the right first form: it's transparent, portable, easy to edit, and it works inside a larger task without getting in the way. The likely next steps:

1. **A model-agnostic CLI.** Take stdin, files, or a diff; call whichever model you point it at; return clean text, a patch, or structured JSON. Add protected-span parsing and a `--check` mode for CI.
2. **A style-profile builder.** Turn a consented set of writing samples into a small, editable profile, keeping stable voice separate from email, essay, documentation, and social registers.
3. **An API or middleware service.** Slot More Human in after generation in a content pipeline, with structured fields for source text, audience, genre, intensity, protected spans, and a factual ledger.
4. **Editor integrations.** A VS Code extension, browser extension, Google Docs or Word add-in, or CMS action, each offering `light`, `standard`, and `strong` edits as tracked changes.
5. **A local application.** Useful for private writing samples and regulated text: it could run a local model, or redact sensitive spans before anything reaches a hosted one.
6. **An evaluation harness.** Blinded, genre-balanced regression cases that measure semantic defects separately from reader preference, and never optimise around AI-detector scores.

For a production system, run a two-stage pipeline: build a meaning ledger first, then rewrite, then check the revision against that ledger. High-stakes or long-form work is worth a separate verification pass on top.

## Limits

More Human can't prove who wrote a passage, and it shouldn't be marketed as a way to dodge AI detection or misrepresent authorship. What it actually offers is narrower and more useful: better editing, a stronger voice, more natural rhythm, fewer generic model habits, without touching what the writer meant to say.
