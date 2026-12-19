# Bab 01 — The need for transformers

**Rujukan buku:** Bab 1, hal. cetak 3–10 (PDF 25–32) · **Jenis notebook:** Teori · **Notebook:** [chapter_01.ipynb](chapter_01.ipynb)

## Ringkasan materi
Bab ini menjelaskan mengapa transformer menggantikan RNN/LSTM dalam NLP:
- keterbatasan *context vector* tunggal dan pemrosesan sekuensial pada RNN *encoder–decoder*;
- intuisi mekanisme atensi dan *multihead attention* (contoh "The movie was not bad");
- pemakaian model *pretrained* lewat Hugging Face, *fine-tuning*, *zero-/few-shot*;
- keterbatasan LLM berukuran sangat besar;
- transformer 2017 sebagai cetak biru LLM modern.

## Tujuan pembelajaran
Menjelaskan alasan kemunculan transformer, intuisi atensi, serta kapan transformer layak dipilih.

## Status implementasi dan eksekusi
| Item | Status |
|---|---|
| Listing kode di buku | **Tidak ada** (0 listing). Repo resmi juga tidak memiliki CH01. |
| Kode di notebook | Tidak ada, sesuai PRD: bab teori tidak dipaksakan berkode. |
| Eksekusi | Tidak diperlukan (notebook hanya Markdown). |

## Isi notebook
Ketujuh bagian standar: pendahuluan, teori (RNN, atensi, multihead, *pretrained*, kapan memakai transformer, cetak biru LLM), peta konsep-ke-implementasi pada bab lain, analisis konseptual kompleksitas RNN vs. *self-attention*, analisis tambahan, rangkuman, dan 5 soal evaluasi beserta pembahasan.

## Dependensi
Tidak ada. Notebook dapat dibuka di Jupyter, VS Code, GitHub, atau Google Colab.
