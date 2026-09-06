# Changelog

### [2026-09-06 19:51] Added

**Tech:** `SKILL.md`, `references/machine-residue.md`, `references/rewrite-guide.md`, `references/quality-checks.md` — v0.3.0: anti-laundering rule, tool-residue reference, attribution and copula patterns  
**Dev:** Learnings imported from Wikipedia's *Signs of AI writing* (WikiProject AI Cleanup). New `machine-residue.md` covers vendor citation markup (`oaicite`, `citeturn0search0`, `[cite: 1]`, `grok_card`, lenticular brackets, `[attached_file:1]`), `utm_source` tracking parameters, unfilled placeholders, knowledge-cutoff disclaimers, and structural formatting tells; it is deliberately split from `rewrite-guide.md` because these are unambiguous artifacts to delete rather than judgement calls, and because vendor-specific strings stale fastest. `SKILL.md` gains a "Do not launder a defect" section, source-count tracking in the meaning ledger, placeholder handling in the rewrite steps, an over-correction caution on curly quotes and dashes, and a rule against canned procedural change summaries. Validator enforces the new reference link, so `SKILL.md` routing and `references/` stay in sync.  
**Plain:** The skill now spots more machine-writing habits, strips leftover chatbot code, and speaks up when text has a real problem instead of just making it read nicely  
**Why:** The worry with any de-AI-ing tool is that it becomes a way to hide sloppy work rather than fix it. Wikipedia's editors had already worked out that polishing the surface can bury the actual problem underneath, so the skill now refuses to do that quietly

### [2026-09-06 10:02] Added

**Tech:** `README.md` — rewrote prose and published the package to GitHub  
**Dev:** Initial commit of the v0.2.0 package to `Tam-mas/more-human`; README revised for voice and later stripped of em dashes to match the package's own house style  
**Plain:** Put the project online with documentation that reads like a person wrote it  
**Why:** A tool about natural writing should not ship with documentation that sounds machine-generated, which the original README rather did
