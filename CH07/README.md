# Bab 07 — Efficient and specialized small language models

**Rujukan buku:** Bab 7, hal. cetak 129–154 (PDF 151–176) · **Jenis notebook:** Kode + teori · **Notebook:** [chapter_07.ipynb](chapter_07.ipynb)

## Ringkasan materi
Peran SLM (spesialis, *enabler*, *guardrail*, agen); kapan tidak memakai SLM; metrik klasifikasi (*confusion matrix*, presisi, recall, spesifisitas, akurasi, F1 makro); ketidakseimbangan kelas; ModernBERT; SFT Gemma 3 270M untuk nada prososial (ProsocialDialog) dan terjemahan EN→ES (OPUS-100); perplexity; Tabel 7.1; guard model.

## Status eksekusi
**Dieksekusi secara LOKAL** (CPU) tanpa error. Durasi total ±3 jam: ModernBERT ±44 menit, SFT prososial ±25 menit, SFT terjemahan ±1,7 jam. Bagian ModernBERT dan Gemma dieksekusi dalam dua sesi kernel, karena konfigurasi Gemma perlu diperbaiki untuk transformers 5/TRL 1.x tanpa mengulang pelatihan ModernBERT; keduanya keluaran nyata. Gemma dimuat dari salinan publik `unsloth/gemma-3-270m-it` (lisensi Gemma Terms of Use).

## Hasil utama
| Eksperimen | Lokal | Buku |
|---|---|---|
| ModernBERT, akurasi uji | **0,9559** | 0,9559 |
| ModernBERT, F1 makro uji | 0,9423 | 0,9365 |
| Gemma prososial, PPL seluruh teks | 259,31 → 8,49 | 239,75 → 7,31 |
| Gemma prososial, PPL respons saja [TAMBAHAN] | 62,02 → 13,26 | — |
| Gemma terjemahan, chrF [TAMBAHAN] | 22,4 → 45,3 | (kualitatif) |

## Matriks keterlacakan listing
| Listing | Isi | Status | Catatan |
|---|---|---|---|
| 7.1–7.2 | Plot confusion matrix | LOKAL [REPRODUKSI] | Urutan label (0,1) vs. nama kelas dibuat eksplisit |
| 7.3–7.5 | Split, undersampling, DatasetDict | LOKAL [ADAPTASI pemuatan data] | `financial_phrasebank` dimuat via `utils.data` |
| 7.6–7.10 | ModernBERT + Trainer | LOKAL [REPRODUKSI] | `tokenizer`→`processing_class`; `overwrite_output_dir`, `logging_dir` dihapus (transformers 5) |
| 7.11–7.14 | Konfigurasi & data ProsocialDialog | LOKAL [ADAPTASI skala] | 300/100 sampel (buku 10.000/1.000) |
| 7.15 | Probe model dasar | LOKAL | — |
| 7.16 | SFT TRL | LOKAL [ADAPTASI] | LoRA r=16 (buku: full FT), `max_length` 256, batch 2, `bf16=False, use_cpu=True` |
| 7.17 | Perbandingan generasi | LOKAL | — |
| 7.18–7.23 | Perplexity | LOKAL [REPRODUKSI] + PPL respons saja [TAMBAHAN] | Batch 1 (RAM) |
| 7.24–7.27 | Terjemahan OPUS-100 | LOKAL [ADAPTASI skala] | *Streaming* 1.500 pasangan; LoRA; `warmup_ratio`→`warmup_steps` (TRL 1.x); `bf16=False` |

## Catatan kritis terhadap buku
1. Perplexity Listing 7.22 dihitung atas seluruh teks chat, termasuk *system prompt* berpola, sehingga penurunannya membesar-besarkan pembelajaran respons empatik (diuji: 30,6× vs. 4,7×).
2. Contoh terjemahan setelah SFT di buku (hal. 151) disebut "koheren dan akurat", padahal "enviasaré" bukan kata Spanyol dan "al mundo" menggeser makna.
3. Llama Guard disebut *encoder-based* (hal. 152); Llama Guard adalah LLM generatif.

## Dependensi
`transformers`, `datasets`, `trl`, `peft`, `scikit-learn`, `pandas`, `seaborn`, `matplotlib`.
