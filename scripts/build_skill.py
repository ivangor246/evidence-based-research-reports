"""Build the installable skill from an explicit list of runtime files."""
import re
from pathlib import Path
from zipfile import ZIP_DEFLATED, ZipFile, ZipInfo

NAME = "evidence-based-research-reports"
FILES = (
    "SKILL.md", "VERSION", "agents/openai.yaml", "assets/icon.svg",
    "LICENSE", "LICENSE-APACHE", "LICENSE-MIT", "requirements.txt",
    "scripts/render_pdf.py",
    "references/research-core.md",
    "references/research-routing.md",
    "references/source-evaluation.md",
    "references/report-schema.md",
    "references/methods/business.md",
    "references/methods/data-analysis.md",
    "references/methods/economics-finance.md",
    "references/methods/engineering.md",
    "references/methods/law-regulation.md",
    "references/methods/science-health.md",
    "references/methods/society-policy-education.md",
    "references/methods/technology-products.md",
)


def build(root, destination):
    root = root.resolve()
    files = {}
    for name in FILES:
        path = root / name
        if path.resolve() != path or not path.is_file() or not path.stat().st_size:
            raise ValueError(f"Missing, empty or linked skill file: {name}")
        files[name] = path.read_bytes()
    version = files["VERSION"].decode().strip()
    if not re.fullmatch(r"[0-9]+\.[0-9]+\.[0-9]+", version):
        raise ValueError("VERSION must contain a numeric major.minor.patch version")

    destination.mkdir(parents=True, exist_ok=True)
    target = destination / f"{NAME}-{version}-skill.zip"
    with ZipFile(target, "w") as archive:
        for name, data in files.items():
            # Fixed timestamps and modes keep local and CI builds reproducible.
            entry = ZipInfo(f"{NAME}/{name}")
            entry.create_system = 3
            entry.external_attr = 0o100644 << 16
            archive.writestr(entry, data, compress_type=ZIP_DEFLATED)
    return target


if __name__ == "__main__":
    base = Path(__file__).resolve().parents[1]
    print(build(base, base / "dist"))
