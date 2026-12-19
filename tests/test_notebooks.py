"""Validasi struktur notebook setiap bab.

Memeriksa bahwa:
1. Setiap folder CH01..CH10 memiliki ``chapter_XX.ipynb`` dan ``README.md``.
2. Notebook valid menurut skema nbformat.
3. Notebook memuat ketujuh bagian wajib (Bagian 1..7) sesuai standar PRD.
4. Seluruh sel kode dapat di-*parse* sebagai Python (magic ``%``/``!`` diabaikan).
5. Tidak ada pola kredensial (token HF / kunci OpenAI) yang ikut tersimpan.
"""

import ast
import re
from pathlib import Path

import pytest

nbformat = pytest.importorskip("nbformat")

ROOT = Path(__file__).resolve().parents[1]
CHAPTERS = [f"CH{n:02d}" for n in range(1, 11)]
REQUIRED_SECTIONS = [f"Bagian {i}" for i in range(1, 8)]
SECRET_PATTERNS = [
    re.compile(r"hf_[A-Za-z0-9]{30,}"),
    re.compile(r"sk-[A-Za-z0-9_\-]{20,}"),
    re.compile(r"(?i)(api[_-]?key|token)\s*=\s*['\"][A-Za-z0-9_\-]{24,}['\"]"),
]


def _notebook_path(ch: str) -> Path:
    return ROOT / ch / f"chapter_{ch[2:]}.ipynb"


@pytest.mark.parametrize("ch", CHAPTERS)
def test_chapter_files_exist(ch):
    assert _notebook_path(ch).exists(), f"{ch}: notebook tidak ditemukan"
    assert (ROOT / ch / "README.md").exists(), f"{ch}: README.md tidak ditemukan"


@pytest.mark.parametrize("ch", CHAPTERS)
def test_notebook_valid_and_complete(ch):
    path = _notebook_path(ch)
    if not path.exists():
        pytest.skip("notebook belum dibuat")
    nb = nbformat.read(path, as_version=4)
    nbformat.validate(nb)

    markdown = "\n".join(c.source for c in nb.cells if c.cell_type == "markdown")
    missing = [s for s in REQUIRED_SECTIONS if s not in markdown]
    assert not missing, f"{ch}: bagian wajib hilang: {missing}"

    for i, cell in enumerate(nb.cells):
        if cell.cell_type != "code":
            continue
        src = "\n".join(
            "pass" if line.lstrip().startswith(("%", "!")) else line
            for line in cell.source.splitlines()
        )
        try:
            ast.parse(src)
        except SyntaxError as exc:  # pragma: no cover - pesan jelas saat gagal
            pytest.fail(f"{ch} sel #{i}: SyntaxError {exc}")


@pytest.mark.parametrize("ch", CHAPTERS)
def test_no_secrets_in_notebook(ch):
    path = _notebook_path(ch)
    if not path.exists():
        pytest.skip("notebook belum dibuat")
    text = path.read_text(encoding="utf-8")
    for pat in SECRET_PATTERNS:
        assert not pat.search(text), f"{ch}: pola kredensial terdeteksi ({pat.pattern})"
