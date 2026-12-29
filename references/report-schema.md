# Printable research reports

Use this route only for PDF delivery. Put the answer and its most important qualification first. Keep the summary short, let the body supply evidence without repeating it and omit process narration. For many options cover the full set in a compact table or appendix, then examine the strongest candidates in depth. Cite facts near the text.

## Input
Create a UTF-8 JSON object in the working directory. Use the user's language throughout. Include the relevant date, language tag and translated `labels` when needed. This example uses illustrative numbers.

```json
{
  "title": "Orders",
  "summary": [
    {"text":"Orders rose by {result}%.", "basis":"calculation", "sources":["S1"],
     "calc":{"op":"change_pct","inputs":[10,12],"result":"20"}}
  ],
  "sections": [{"title":"Evidence","blocks":[
    {"type":"table","headers":["Year","Orders"],"rows":[["2024","10 [S1]"],["2025","12 [S1]"]],"sources":["S1"]}
  ]}],
  "sources":[{"id":"S1","title":"Orders","origin":"Supplied workbook","locator":"Annual, B2:B3"}]
}
```

- Require a title, a nonempty summary array and sections with titles and nonempty blocks. Optional fields include `subtitle`, `date` (YYYY-MM-DD), `scope`, `language`, `contents` (boolean, automatic by length), `findings` (claims with titles), `methodology` and `limitations` (arrays of strings).
- Use plain text for ordinary summary items and bullets. For decision-critical claims in summaries, findings, paragraphs, callouts or bullets supply `text`, `basis` and `sources`. Use `fact`, `inference` or `calculation` with source IDs and precise source locators. State a `hypothesis` explicitly as unverified. Keep these technical labels out of the prose. Cite percentages locally.
- List only used sources. Give each a unique ID such as `S1`, a title, and enough information to retrieve it. For web publications give the original HTTP(S) `url`, `publisher`, `published` (known year, month or full ISO date) and `accessed` (YYYY-MM-DD). Omit unavailable dates. For supplied or print material give `origin` or publisher. Use `locator` for a section, page, clause, table, time or cell range. If several passages apply, identify the matching one in the prose too. The title becomes the link.

## Blocks
```json
{"type":"paragraph","text":"Observation.","basis":"fact","sources":["S1"]}
{"type":"bullets","items":["Context",{"text":"Implication.","basis":"inference","sources":["S1"]}]}
{"type":"table","headers":["Option","Evidence"],"rows":[["A","... [S1]"]],"caption":"Scope","sources":["S1"],"col_widths":[2,1]}
{"type":"subheading","text":"Details"}
{"type":"callout","title":"Recommendation","text":"...","basis":"inference","sources":["S1"]}
```

Use 1–5 columns. Cite factual cells inline. Include IDs from cells, headers and captions in the table's `sources`. Optional `col_widths` are relative. Translate label keys `kicker`, `date`, `scope`, `summary`, `findings`, `methodology`, `limitations`, `sources`, `published`, `accessed`, `page`, `contents` through the `labels` object. Labels default to English.

## Arithmetic and verification
- For a derived figure use the summary example. Supply raw inputs and the independently calculated decimal result as a string. The renderer recomputes it, rounds half up to the stated decimal places, and substitutes the single `{result}` in the text. Decimal commas are allowed in the result. Write units in the text.
- Supported operations are `sum`, `product`, `difference` (a − b), `ratio` (a / b), `share_pct` (100 × part / total) and `change_pct` (old, new with positive baseline). Only sum accepts more than two numbers. For other analyses recompute separately, document the formula, inputs and assumptions, and cite the resulting table or analysis. Check all numbers in prose and tables against their origins.
- Run `python3 <skill-directory>/scripts/render_pdf.py report.json --check-only`, then `python3 <skill-directory>/scripts/render_pdf.py report.json report.pdf` with the actual installed path. Fix errors at their source. These checks cover structure, citation IDs, declared arithmetic and the rendered presence of references. Independently verify the meaning, source availability and actual input values.
- Open the file, extract text, render and inspect each page when possible. Check links, glyphs, headings, tables, page breaks and blank pages. Provide the verified file and a short answer with material limitations. Disclose unavailable checks. If generation fails, give the best supported text answer and explain the issue.
