# Bab 06 — Multimodal models

**Rujukan buku:** Bab 6, hal. cetak 105–128 (PDF 127–150) · **Jenis notebook:** Kode berat + teori · **Notebook:** [chapter_06.ipynb](chapter_06.ipynb)

## Ringkasan materi
LLM vs. MLLM (Tabel 6.1); penyelarasan *converter-based* vs. *perceiver-based*; tokenisasi per modalitas: patch gambar (ViT), video (tubelet vs. *frame-first*, Pers. 6.1, *token merging*, TMRoPE), audio (STFT, mel spectrogram); RAG multimodal atas PDF (render halaman, indeks CLIP, GPT-4o, ekstraksi tabel, Table Transformer).

## Status eksekusi
**Dieksekusi secara LOKAL** (CPU, ±5 menit) tanpa error. Unduhan: CLIP ViT-B/32 (±600 MB), Table Transformer (±110 MB), PDF Qwen3 Technical Report (arXiv 2505.09388). Berkas turunan disimpan di `CH06/outputs/` (di-`.gitignore`).

## Matriks keterlacakan listing
| Listing | Isi | Status | Catatan |
|---|---|---|---|
| 6.1 | Llama 4 Scout via Novita | API, tidak dieksekusi | Fungsi `to_data_url` diuji lokal |
| 6.2–6.4 | Qwen2.5-Omni-7B untuk video | COLAB GPU besar, tidak dieksekusi | Media contoh berasal dari repo penulis |
| 6.5 | Ekstraksi WAV 16 kHz | COLAB, tidak dieksekusi | `urlretrieve` pada path lokal akan gagal, sehingga diganti `shutil.copy` |
| 6.6–6.9 | Inferensi audio Qwen2.5-Omni | COLAB, tidak dieksekusi | — |
| 6.10 | Mel spectrogram | LOKAL [ADAPTASI] | NumPy menggantikan librosa; sinyal sintetis; parameter sama |
| 6.11 | Unduh PDF | LOKAL [ADAPTASI] | `urllib` menggantikan `wget` |
| 6.12 | PDF → PNG | LOKAL [REPRODUKSI] | Anotasi "*bufio.Scanner*" (Go) di buku tidak relevan |
| 6.13 | Indeks multimodal | LOKAL [ADAPTASI] | Embedding CLIP langsung, tanpa LlamaIndex/Qdrant |
| 6.14–6.17 | GPT-4o + indeks teks | API, tidak dieksekusi | **Bug buku:** nama `client` ganda; regex `page_(d+).png` tidak pernah cocok (dibuktikan); variabel tak didefinisikan |
| 6.18 | Deteksi & pemotongan tabel | LOKAL [REPRODUKSI] | `id2label` disalin agar konfigurasi model tidak termodifikasi |
| 6.19 | Perbandingan tabel GPT-4o | API, tidak dieksekusi | — |

## Eksperimen tambahan
Patching ViT dari nol (197 token, atensi ±64.900× lebih hemat daripada piksel), ruang bersama CLIP, perhitungan token video (Pers. 6.1), dan deteksi tabel di seluruh halaman (28/35 halaman, termasuk *false positive* di halaman judul).

## Catatan kritis
- Keterangan Gambar 6.3 (grid 16×16, patch 14×14 px) tertukar dengan teks hal. 110 (14×14 patch berukuran 16×16 px).
- Retrieval berbasis CLIP hampir tidak membedakan halaman dokumen (cosine 0,226–0,257), sebuah keterbatasan pilihan encoder dalam pipeline buku.

## Dependensi
Lokal: `torch`, `torchvision`, `transformers`, `pymupdf`, `pillow`, `scipy`. Colab/API: `qwen-omni-utils`, `soundfile`, `ffmpeg`, `openai`, `llama-index`, `qdrant-client`.
