"""Check the installable ZIP independently of the working directory."""
import re
import runpy
from pathlib import Path, PurePosixPath
from zipfile import ZipFile

import yaml

ROOT = Path(__file__).resolve().parents[1]
build = runpy.run_path(str(ROOT / "scripts/build_skill.py"))["build"]


def test_skill_archive(tmp_path):
    path = build(ROOT, tmp_path)
    version = (ROOT / "VERSION").read_text(encoding="utf-8").strip()
    with ZipFile(path) as archive:
        assert archive.testzip() is None
        files = {key: archive.read(key).decode("utf-8") for key in archive.namelist()}
        assert len(files) == len(archive.namelist())

    skill = (ROOT / "SKILL.md").read_text(encoding="utf-8")
    assert skill.startswith("---\n")
    front, body = skill[4:].split("\n---\n", 1)
    meta = yaml.safe_load(front)
    name = meta["name"]
    assert meta["description"].strip() and body.strip()
    assert path.name == f"{name}-{version}-skill.zip"
    assert files[f"{name}/VERSION"].strip() == version
    assert files[f"{name}/SKILL.md"] == skill

    interface = yaml.safe_load(files[f"{name}/agents/openai.yaml"])["interface"]
    assert f"${name}" in interface["default_prompt"]
    required = {
        "SKILL.md", "VERSION", "agents/openai.yaml", "scripts/render_pdf.py",
        "requirements.txt", "LICENSE", "LICENSE-MIT", "LICENSE-APACHE",
        interface["icon_small"], interface["icon_large"],
    }
    for source in ("SKILL.md", "references/research-routing.md"):
        links = re.findall(r"`([\w./-]+\.md)`", files[f"{name}/{source}"])
        assert links
        required.update(str(PurePosixPath(source).parent / link) for link in links)
    assert set(files) == {f"{name}/{item}" for item in required}
