"""Pemuat dataset bersama.

Financial PhraseBank (dipakai Bab 5 dan Bab 7)
----------------------------------------------
Buku memuat dataset ini dengan ``load_dataset('financial_phrasebank', 'sentences_allagree')``.
Sejak ``datasets`` 4.x, *dataset loading script* tidak lagi dijalankan, sehingga
panggilan tersebut gagal dengan ``RuntimeError: Dataset scripts are no longer supported``.

Fungsi di bawah mengambil arsip data ASLI yang sama dari repositori
``takala/financial_phrasebank`` di Hugging Face Hub, lalu mem-*parse* berkasnya
dengan aturan yang sama seperti skrip resmi (format ``kalimat@label``, encoding
latin-1, label negative=0, neutral=1, positive=2). Isi datanya identik; hanya cara
memuatnya yang berbeda.
"""

from __future__ import annotations

import zipfile

LABELS = ["negative", "neutral", "positive"]
_SUBSETS = {"allagree": "AllAgree", "75agree": "75Agree", "66agree": "66Agree", "50agree": "50Agree"}


def parse_phrasebank_lines(lines):
    """Ubah baris ``kalimat@label`` menjadi dict kolom ``sentence`` dan ``label`` (int)."""
    sentences, labels = [], []
    for line in lines:
        line = line.strip()
        if not line or "@" not in line:
            continue
        text, label = line.rsplit("@", 1)
        sentences.append(text.strip())
        labels.append(LABELS.index(label.strip()))
    return {"sentence": sentences, "label": labels}


def load_financial_phrasebank(subset: str = "allagree"):
    """Kembalikan ``datasets.DatasetDict`` dengan satu split ``train`` (seperti versi asli).

    ``subset``: ``allagree`` | ``75agree`` | ``66agree`` | ``50agree`` (tingkat kesepakatan anotator).
    """
    from datasets import ClassLabel, Dataset, DatasetDict, Features, Value
    from huggingface_hub import hf_hub_download

    key = subset.lower().replace("sentences_", "")
    if key not in _SUBSETS:
        raise ValueError(f"subset tidak dikenal: {subset}")
    path = hf_hub_download("takala/financial_phrasebank", "data/FinancialPhraseBank-v1.0.zip",
                           repo_type="dataset")
    with zipfile.ZipFile(path) as zf:
        raw = zf.read(f"FinancialPhraseBank-v1.0/Sentences_{_SUBSETS[key]}.txt").decode("latin-1")
    features = Features({"sentence": Value("string"), "label": ClassLabel(names=LABELS)})
    return DatasetDict({"train": Dataset.from_dict(parse_phrasebank_lines(raw.splitlines()), features=features)})
