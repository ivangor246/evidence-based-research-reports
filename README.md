# Evidence-Based Research & Reports

Check a claim, trace a quotation, compare options or analyze supplied data. The skill answers in the language of your question, cites important claims and explains which assumptions could change the conclusion. Choose a short answer, comparison table, decision brief or PDF report.

## Install

1. Download the file ending in `-skill.zip` from the [latest release](https://github.com/ivangor246/evidence-based-research-reports/releases/latest).
2. Import the ZIP in an environment that supports skill uploads. For a folder-based installation, extract it into your skills directory. Keep `evidence-based-research-reports/SKILL.md` and its supporting folders together.
3. Select **Evidence-Based Research & Reports** and ask your question. Specify dates, location or source restrictions when they matter.

## Try it

- **Fact-check** — “Did Voltaire write the line about defending another person's right to speak? Find the earliest wording you can verify and suggest a museum caption.”
- **Compare** — “Using only the two attached offers, compare costs at 12 and 24 months. Show when the cheaper option changes.”
- **Investigate** — “Our overall conversion rate rose, but it fell in each sales channel. Use the attached figures to explain the change and identify what we can conclude about the new form.”

The [research guide](references/research-routing.md) covers eight subject areas and explains how to approach questions outside them. Web research requires access to the relevant sources.

## PDF reports

Only PDF generation requires the Python packages in [requirements.txt](requirements.txt). Install them with `python -m pip install -r requirements.txt`. Use fonts that cover the report language, such as Noto. Set `RESEARCH_REPORT_FONTS` for additional TrueType fonts.

For an existing JSON report, see the [input format and worked example](references/report-schema.md). Older reports with classified claims may need a source location (`locator`) or calculation inputs (`calc`). The renderer checks structure, citation IDs, declared arithmetic and links in the PDF. Verify that each source supports the claim separately.

## Test and package

From the repository root, use Python 3.11 and install Noto fonts with Devanagari and Arabic coverage.

```sh
python -m pip install -r requirements-dev.txt
python -m pytest -q
python scripts/build_skill.py
```

The installer is written to `dist/`. [Research cases](tests/research_cases.md) are separate exercises for comparing answers. GitHub Actions checks the package on each change and attaches it to a published release when the tag matches `v` followed by [VERSION](VERSION).

## License

Choose [MIT](LICENSE-MIT) or [Apache 2.0](LICENSE-APACHE). Third-party materials and dependencies retain their own licenses.
