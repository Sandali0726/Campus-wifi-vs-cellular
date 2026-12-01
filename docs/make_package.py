"""Build the data package ZIP for Moodle (works on Windows, macOS and Linux).

Contents: README, AI-usage log, docs folder (protocol, data dictionary, report figures and the
report PDF if present), raw data and walk logs, analysis script and output, server and app source. Build folders,
caches and synthetic test data are left out.

Run from anywhere, after `python analysis/analyse.py`:
    python docs/make_package.py
"""
import sys
import zipfile
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / "CS4473_Group11_data_package.zip"
INCLUDE = ["README.md", "AI_USAGE_LOG.md", "docs", "data",
           "analysis/analyse.py", "analysis/make_test_data.py", "analysis/requirements.txt",
           "analysis/README.md", "analysis/output",
           "server/probe_server.py", "server/self_test.py", "server/README.md", "android-app"]
SKIP_DIRS = {"build", ".gradle", "__pycache__", ".idea", "test_data", "output_test"}
SKIP_FILES = {"local.properties", ".gitkeep", OUT.name}
SKIP_SUFFIXES = {".apk", ".aab", ".keystore", ".pyc", ".zip"}


def wanted(p: Path) -> bool:
    rel = p.relative_to(ROOT)
    return (not SKIP_DIRS.intersection(rel.parts[:-1]) and p.name not in SKIP_FILES
            and p.suffix not in SKIP_SUFFIXES)


def main() -> None:
    if not (ROOT / "analysis/output/summary.md").exists():
        sys.exit("analysis/output is missing: run `python analysis/analyse.py` first")
    if not any((ROOT / "docs").glob("*.pdf")):
        print("note: no report PDF in docs/ yet - the package will not contain the report")
    files = []
    for item in INCLUDE:
        p = ROOT / item
        files += [p] if p.is_file() else sorted(q for q in p.rglob("*") if q.is_file())
    files = [f for f in files if wanted(f)]
    with zipfile.ZipFile(OUT, "w", zipfile.ZIP_DEFLATED) as z:
        for f in files:
            z.write(f, f.relative_to(ROOT).as_posix())
    print(f"wrote {OUT.name}: {len(files)} files, {OUT.stat().st_size / 1e6:.1f} MB")


if __name__ == "__main__":
    main()
