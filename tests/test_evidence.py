"""Focused regressions for research output. No network or test framework required."""
import json
import re
import runpy
from pathlib import Path
from tempfile import TemporaryDirectory

from pypdf import PdfReader

ROOT = Path(__file__).resolve().parents[1]
pdf = runpy.run_path(str(ROOT / "scripts/render_pdf.py"))
validate = pdf["validate"]


def example():
    guide = (ROOT / "references/report-schema.md").read_text(encoding="utf-8")
    return json.loads(guide.split("```json")[1].split("```")[0])


def test_documented_report():
    assert not validate(example())


def test_unattributed_percentages():
    doc = example()
    for claim in ["Рост на 35 %", {"text": "Рост на 35%"}]:
        doc["summary"] = [claim]
        assert any("percentage" in err for err in validate(doc))
    doc["summary"] = [{"text": "Assume 35% for this scenario.", "basis": "hypothesis"}]
    assert not validate(doc)


def test_published_inputs_and_results():
    doc = example()
    claim = doc["summary"][0]
    for op, inputs, result in [
        ("sum", [0.1, 0.2, 0.3], "0.6"), ("ratio", [1, 8], "0,13"),
        ("product", [21, 2], "42"), ("change_pct", [10, 12], "20.0"),
        ("difference", [8, 10], "-2"), ("share_pct", [1, 3], "33.3")
    ]:
        claim["calc"] = {"op": op, "inputs": inputs, "result": result}
        assert not validate(doc), validate(doc)
        assert f"{result}%" in pdf["checked_text"](claim)
        claim["calc"]["result"] = "9999"
        assert any("calculation mismatch" in e for e in validate(doc))


def test_unverifiable_calculations():
    doc = example()
    claim = doc["summary"][0]
    for op, inputs in [("change_pct", [0, 7]), ("ratio", [1, 0]), ("sum", ["NaN"]),
                       ("different", [10, 12]), ("product", [42])]:
        claim["calc"] = {"op": op, "inputs": inputs, "result": "0"}
        assert validate(doc)
    del claim["calc"]
    claim["text"] = "From 10 to 12, an increase of 2%."
    assert any("needs calc" in e for e in validate(doc))


def test_source_location_and_origin():
    for changes in [{"origin": ""}, {"locator": ""}, {"accessed": "2025-02-29"},
                    {"published": "2020-13"}, {"url": "https://a b.example/test"},
                    {"published": "2025-02-03", "accessed": "2025-01-03"}]:
        doc = example()
        doc["sources"][0].update(changes)
        assert validate(doc), changes
    doc = example()
    doc["sources"][0].update(published="2024-02", accessed="2024-02-29")
    assert not validate(doc)


def test_unknown_references_in_headings_and_tables():
    doc = example()
    section = doc["sections"][0]
    table = section["blocks"][0]
    for obj, field in [(doc, "title"), (doc, "scope"), (doc, "subtitle"), (section, "title"),
                       (table, "caption"), (table["headers"], 0), (table["rows"][0], 0)]:
        previous = obj[field] if isinstance(obj, list) or field in obj else ""
        obj[field] = "Text [S99]"
        assert any("unknown source S99" in e for e in validate(doc))
        obj[field] = previous
    assert not validate(doc)


def test_empty_content():
    doc = example()
    doc["summary"] = [{}]
    doc["sections"][0]["blocks"] = []
    errors = validate(doc)
    assert len(errors) >= 2


def test_references_survive_rendering():
    doc = example()
    doc["sources"].append({"id": "S2", "title": "Online", "url": "https://example.org/a?x=3&y=2"})
    doc["sections"][0]["blocks"].insert(0, {"type": "subheading", "text": "Details", "sources": ["S2"]})
    assert not validate(doc)
    with TemporaryDirectory() as work:
        path = Path(work) / "report.pdf"
        pdf["render"](doc, path)
        reader = PdfReader(str(path))
        pdf["check_pdf"](doc, reader)
        body = "".join(page.extract_text() for page in reader.pages)
        assert "20%" in body and "{result}" not in body and "B2:B3" in body
        assert re.search(r"Details\s*\[S2\]", body)
        for key, wrong in [("url", "https://example.org/wrong"), ("id", "S404")]:
            original = doc["sources"][1][key]
            doc["sources"][1][key] = wrong
            try:
                pdf["check_pdf"](doc, reader)
            except RuntimeError:
                pass
            else:
                raise AssertionError(f"Undetected loss of {key}")
            doc["sources"][1][key] = original
