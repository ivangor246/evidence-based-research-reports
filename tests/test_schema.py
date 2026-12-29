"""CLI validation and multilingual rendering, isolated per test."""
import json
import os
import subprocess
import sys
import unicodedata
from pathlib import Path

import pytest
from pypdf import PdfReader

RENDERER = Path(__file__).resolve().parents[1] / "scripts" / "render_pdf.py"


@pytest.fixture
def run(tmp_path):
    def invoke(report, *, render=False, error=None):
        source = tmp_path / "report.json"
        output = tmp_path / "report.pdf"
        data = report if isinstance(report, str) else json.dumps(report, ensure_ascii=False)
        source.write_text(data, encoding="utf-8")
        result = subprocess.run(
            [sys.executable, RENDERER, source, output if render else "--check-only"],
            capture_output=True, text=True, encoding="utf-8",
        )
        if error is not None:
            code, message = error
            assert result.returncode == code, result.stderr
            assert message in result.stderr
            assert not output.exists()
            return
        assert result.returncode == 0, result.stderr
        if render:
            return "\n".join(page.extract_text() or "" for page in PdfReader(str(output)).pages)
        assert not output.exists()

    return invoke


def valid_report(section_count=1, language="en"):
    return {
        "title": "Validation test",
        "language": language,
        "summary": ["A concise summary without mandatory evidence labels."],
        "sections": [{
            "title": f"Results {i + 1}",
            "blocks": [{
                "type": "paragraph",
                "text": "A factual statement [S1].",
                "sources": ["S1"]
            }]
        } for i in range(section_count)],
        "sources": [{
            "id": "S1",
            "title": "Test source",
            "publisher": "Test",
            "url": "https://example.org/source"
        }]
    }


def test_plain_summary_and_unclassified_paragraph_are_valid(run):
    run(valid_report())


def test_basis_is_optional_but_fact_requires_source_when_used(run):
    report = valid_report()
    report["sections"][0]["blocks"][0].update(basis="fact", sources=[])
    run(report, error=(2, "fact needs source"))


def test_unknown_source_fails(run):
    report = valid_report()
    report["sections"][0]["blocks"][0]["sources"] = ["S99"]
    run(report, error=(2, "unknown source"))


def test_unused_source_fails(run):
    report = valid_report()
    report["sources"].append({"id": "S2", "title": "Unused source", "publisher": "Test"})
    run(report, error=(2, "S2 is unused"))


def test_malformed_top_level_structure_returns_validation_error(run):
    report = valid_report()
    report["sources"] = 4
    run(report, error=(2, "sources: expected an array"))


def test_long_report_has_contents_and_no_basis_tags(run):
    report = valid_report(section_count=7)
    report["contents"] = True
    report["sources"][0]["locator"] = "Table 1"
    report["sections"][0]["blocks"][0]["basis"] = "inference"
    text = run(report, render=True)
    assert "Contents" in text
    assert "Results 7" in text
    assert "[Inference]" not in text
    assert "https://example.org/source" not in text


def test_short_report_does_not_get_contents_by_default(run):
    assert "Contents" not in run(valid_report(section_count=3), render=True)


@pytest.mark.parametrize("language, title, summary", [
    ("ja", "研究レポート", "これは日本語のPDFテストです。"),
    ("hi", "अनुसंधान रिपोर्ट", "यह देवनागरी लिपि के लिए पीडीएफ परीक्षण है।"),
    ("ar", "Arabic", "تقرير"),
])
def test_multilingual_text_is_extractable(run, language, title, summary):
    report = valid_report(language=language)
    report.update(title=title, summary=[summary])
    text = unicodedata.normalize("NFKC", run(report, render=True))
    assert title in text
    assert summary in text


def test_summary_has_no_fixed_word_limit(run):
    report = valid_report()
    report["summary"] = [" ".join(["summary"] * 140)]
    run(report)


def test_malformed_nested_source_reference_returns_error(run):
    report = valid_report()
    report["sections"][0]["blocks"][0]["sources"] = [["S1"]]
    run(report, error=(2, "malformed report structure"))


@pytest.mark.parametrize("missing", ["arabic_reshaper", "bidi"])
def test_rtl_missing_shaping_dependency(run, tmp_path, monkeypatch, missing):
    # Hide one module only in this test's child process, even on a full install.
    (tmp_path / f"{missing}.py").write_text("raise ImportError\n", encoding="utf-8")
    paths = [str(tmp_path), os.environ.get("PYTHONPATH", "")]
    monkeypatch.setenv("PYTHONPATH", os.pathsep.join(filter(None, paths)))
    run(valid_report(language="ar"), render=True,
        error=(1, "requires arabic-reshaper and python-bidi"))


def test_invalid_json_returns_clear_error(run):
    run("{not valid json", error=(2, "Cannot read report"))


def test_unsupported_glyph_fails_instead_of_silent_replacement(run):
    report = valid_report()
    report["title"] = "Unsupported glyph test \U0010ffff"
    run(report, render=True, error=(1, "No installed PDF font supports U+10FFFF"))
