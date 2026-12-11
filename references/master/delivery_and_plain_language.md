# Delivery format and plain-language layer (normative; SKILL.md §10.1–10.2)

Vocabulary: `plain_language.yaml`. Renderer: `scripts/render_memo.py`.

### 10.1 Delivery format

The Markdown memo above is the **source of truth**; the delivered document is its rendered form.

1. Write the memo in Markdown exactly per §10 (headings may be in the user's language; keep the section numbers 0–10, 3.5, 4.3, because the renderer colours sections by number). Keep the header lines as `**Label:** value`; the classification line is shown as the top badge, and the confidence line must start with the band word (HIGH/MEDIUM/LOW or بالا/متوسط/پایین).
2. Render: `python3 scripts/render_memo.py memo.md -o memo.html` (dependency-free; embeds Vazirmatn from `assets/fonts/`, OFL). The renderer adds no content: same text, styled. Placeholders `{{...}}` are highlighted as open gaps. Other formats: `--format checklist` (5–10 action items from the CHECKLIST section, Section 7 and information requests; no dependencies), `--format pdf|docx|pptx` (optional `weasyprint` / `python-docx` / `python-pptx`; if missing the script exits with code 3 and «وابستگی نصب نیست» — then deliver HTML and say so, never a traceback).
3. Deliver: `memo.html` (screen and print; A4 print-ready via the browser), `memo.md` (source, diffable) and `memo.checklist.md`. Where the client can publish a page (artifact), publish `memo.html` and give the link; otherwise send the file. Never deliver only a rendered page without its Markdown source.
4. Rendered design (fixed, from the Az-No palette): plum header with classification badge and confidence band (LOW = orange, MEDIUM = light gold, HIGH = forest green); one colour bar per section; Section 0 (In Plain Words) as a large-type ivory card with a gold border, the Bottom Line section on a full red field, the Glossary in a quiet slate; tables headed in the section colour; Persian digits. Do not restyle per memo: a stable look lets readers find sections by colour.



### 10.2 Plain-language layer (v5.2)

The memo has two reading levels. **Level 1** (Section 0 and Section 1) must be understood by a non-specialist reader: a minister, a journalist, a citizen. **Level 2** (Sections 2–10) keeps full technical rigour, but stays readable. Rules (the vocabulary for them lives in `plain_language.yaml`):

1. **Language.** Write in the user's language. Tag codes, field names and formulas stay in English inside `code`, always after a plain label: «شکاف مالی آموزش (`EDUCATION_FINANCING_GAP`)». Never a bare code in prose.
2. **Short sentences.** Level 1: at most ~20 words a sentence, one idea a sentence, active voice, no nested clauses. Level 2: at most ~30 words.
3. **Numbers with meaning.** Every key number carries its unit and one comparison a reader can feel ("۴٫۸ برابر", "از هر ۱۰ نفر ۴ نفر"), plus its source type (document / calculation / estimate).
4. **Confidence in words.** Translate the band with `plain_language.yaml` → `confidence_words`, and add the single biggest reason it is not higher. The numeric ledger stays in the header.
5. **Section lead line.** Sections 2–9 open with one italic line `*به زبان ساده: …*` saying what the section found, before any table.
6. **Glossary.** Every term of art used in the memo appears in Section 10, explained in one line taken from or consistent with `plain_language.yaml` → `glossary`. Add new terms in the same style.
7. **No new content.** Section 0, lead lines and glossary only restate findings from Sections 1–9; they add no claim, number or recommendation. A plain sentence that changes meaning is an error (check QG22).
8. **Respect the evidence.** Simplicity never upgrades certainty: "may", "evidence is weak", "untested" survive the translation. `SPECULATIVE` becomes «حدس آزموده‌نشده».
