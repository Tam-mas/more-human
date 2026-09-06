# Machine residue

Read this when a passage carries artifacts of the tool that produced it rather than habits of the writer.

The patterns in [rewrite-guide.md](rewrite-guide.md) need judgement: a word or construction is only a problem in context. The patterns here are different. They are leftovers from a chat interface, a citation pipeline, or a copy-paste, and they were never intended to be part of the text. Remove them.

The exception matters more than the rule. Residue frequently marks a passage where something worse went wrong, so read the surrounding sentences before deleting the evidence. See the laundering rule in `SKILL.md`.

## Tool and citation markup

These strings are emitted by chat and search interfaces and survive copy-paste. None of them belong in finished prose.

- **ChatGPT:** `:contentReference[oaicite:0]{index=0}`, `oai_citation`, `oaicite`, `citeturn0search0`, `turn0image0`, `citeturn0news0`, trailing `+1`, and JSON of the form `({"attribution":{"attributableIndex":"0-1"}})`
- **Gemini:** `[cite: 1]`, `[cite: 3, 12, 13]`, `[span_1](start_span)`, `[span_1](end_span)`
- **Grok:** `grok_card`, `grok-card data-id`, `grok_render_citation_card_json`
- **DeepSeek:** lenticular brackets with a dagger, such as `【85†L261-269】`
- **Perplexity:** `[attached_file:1]`, `[web:1]`, and source URLs containing `ppl-ai-file-upload`
- **Unclassified:** `:::writing{variant="document" id="12345"}`, usually closed by a bare `:::`

Some markers are wrapped in private-use Unicode points and may look like blank boxes or vanish entirely depending on the font. Search the raw text, not the rendered version.

A footnote marked with a return arrow (`↩`) is interface furniture from a chat transcript, not a citation convention.

## Tracking parameters in links

Chatbots append their own tracking parameter to URLs they retrieved: `utm_source=chatgpt.com`, `utm_source=openai`, `utm_source=copilot.com`, `referrer=grok.com`.

These are analytics parameters, not part of the address, and the link resolves without them. Remove the parameter and leave the rest of the URL byte for byte. If removing it would change anything else about the link, flag it instead.

The parameter shows that a chatbot fetched the page. It does not show that a chatbot wrote the sentence: writers legitimately use AI search to find real sources. Never treat it as proof of authorship.

## Unfilled placeholders

Generated drafts often contain slots the writer was meant to complete:

- bracketed prompts such as `[Company Name]`, `[Entertainer's Name]`, `(Add your channel URL here)`, `(If available)`
- placeholder dates such as `2025-xx-xx`, most often in an access-date field
- instructions to the writer left inside comments, such as a note to add an image once one exists

Leave the gap visible and say it is there. Filling it with a plausible value is fabrication, and it is the most damaging thing this skill can do, because the invented value inherits the credibility of the surrounding edit.

## Correspondence and advice to the user

Text meant for the person at the keyboard sometimes ends up inside the document: `Certainly!`, `I hope this helps`, `You're absolutely right`, `Would you like me to`, `Here is a`, `let me know if`, `I hope this message finds you well`, or a closing offer to produce another version.

Related residue includes advice about how to use the text, restated rules the writer supposedly must follow, and claims about what the text complies with. Delete all of it. It is addressed to a reader who is not the reader.

## Knowledge-gap disclaimers

Statements about the limits of the generating model, not about the subject: `as of my last knowledge update`, `up to my last training update`, `while specific details are limited`, `not widely documented`, `based on available information`, `in the provided sources`.

Newer tools produce a subtler version when a search returns nothing: they assert that information is unavailable, then speculate about what it probably is and why it matters. Applied to a person, this becomes the claim that they `maintain a low profile` or `keep personal details private`.

Every part of this is invented, including the claim that the information is undocumented. Cut the speculation. Keep a real limitation only where the source itself establishes it.

## Structure and formatting residue

- a heading at the top repeating the document's own title
- Title Case headings where the house style is sentence case
- headings whose only content is more headings
- a jump straight to third-level headings, or level-one headings used throughout
- a thematic break between every section
- boldface applied to every occurrence of a term, or a run of key-takeaway bolding
- vertical lists where each item is a bold inline header, a colon, then a clause, used where prose would read better
- small tables holding two or three values that belong in a sentence
- stock `X and Y` headings: `Challenges and Future Directions`, `Awards and Recognition`, `Legacy and Impact`

Fix these against the destination format and the writer's own conventions. A bold inline header is a normal way to write a glossary, and a table is right when the data has more than one dimension. The tell is mechanical repetition, not the device.

Mixed markup is worth noticing on its own. Markdown syntax stranded inside a document written in some other markup, or an unclosed code fence around the body, means the text was pasted out of a chat window without conversion.

## Do not over-correct

None of the following is evidence of anything by itself, and removing it on suspicion damages real writing:

- **Curly quotation marks and apostrophes.** Word, macOS, iOS, and standard typesetting produce them by default, and professional publishing uses them as house style. Some models do not use them at all.
- **Em dashes.** Professional writers use them freely. Model usage varies by vendor and has fallen since 2025, when several were tuned to suppress them. Repetition and formulaic placement are the signal, never a single dash.
- **Markdown.** Developers, researchers, and note-taking apps all use it deliberately.

Judge these against the writer's other work and the genre. Where no such evidence exists, leave them alone.

## Maintenance note

This file dates quickly. Vendors change their markup, fix the bugs that leak it, and tune away the habits listed here, while new tools introduce their own. Treat every specific string as an observation with a shelf life, and the categories above as the durable part.
