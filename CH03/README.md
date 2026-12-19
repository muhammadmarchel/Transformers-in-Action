# Bab 03 — Model families and architecture variants

**Rujukan buku:** Bab 3, hal. cetak 37–55 (PDF 59–77) · **Jenis notebook:** Hybrid · **Notebook:** [chapter_03.ipynb](chapter_03.ipynb)

## Ringkasan materi
Varian arsitektur (Tabel 3.1): **decoder-only** (atensi kausal, autoregresif, *next-token prediction*, BPE, KV cache), **encoder-only** (atensi dua arah, MLM, BERT/RoBERTa/ModernBERT), **model embedding** (embedding kontekstual, *cosine similarity*, RAG, MTEB), dan **Mixture of Experts** (Pers. 3.1–3.3, *gating* top-k, *load balancing*, kapasitas, GShard).

## Status eksekusi
**Dieksekusi penuh secara LOKAL** (CPU) tanpa error. Unduhan otomatis: berkas tokenizer `openai-community/gpt2` (±2 MB) dan `Qwen/Qwen3-Embedding-0.6B` (±1,2 GB). Durasi ±3–6 menit di CPU (tergantung unduhan).

## Matriks keterlacakan listing
| Listing | Isi | Status | Catatan |
|---|---|---|---|
| 3.1 | Encoder BPE GPT-2 | LOKAL — [ADAPTASI] | `bpe()`, `bytes_to_unicode()`, dan konversi byte di `decode()` tidak dicetak, sehingga dilengkapi. Hasil identik dengan tokenizer HF (6/6). |
| 3.2 | Causal mask (TensorFlow) | LOKAL — [ADAPTASI] | Diterjemahkan ke PyTorch. **Bug buku:** `w + b*-1e10*(1-b)` tidak me-mask (b(1−b)=0), diganti rumus asli GPT-2 `w*b - 1e10*(1-b)`; `shape_list` 4 dimensi. |
| 3.3 | Blok transformer GPT-2 (TensorFlow) | LOKAL — [ADAPTASI] | Diterjemahkan ke PyTorch + KV cache; diverifikasi setara dengan perhitungan penuh |
| 3.4 | Encoder Fairseq | LOKAL — [ADAPTASI] | Dependensi Fairseq diganti modul PyTorch; struktur keluaran dipertahankan |
| 3.5 | Kepala MLM | LOKAL — [ADAPTASI] | `__init__` dilengkapi (*weight tying*); ditambah pelatihan MLM mini |
| 3.6 | Embedding kalimat | LOKAL — [ADAPTASI] | **Salah ketik di buku:** `Owen/Owen3-Embedding-0.6B` → `Qwen/Qwen3-Embedding-0.6B`. Bentuk `(2, 1024)` sama dengan buku. |
| 3.7 | Similarity query–dokumen | LOKAL — [REPRODUKSI] | Selisih maks 0,0029 dari keluaran buku; peringkat identik |
| 3.8 | NativeGate top-k (FastMoE) | LOKAL — [ADAPTASI] | `BaseGate` dilengkapi dengan PyTorch murni |
| 3.9 | GshardGate top-2 (FastMoE) | LOKAL — [ADAPTASI] | Kernel CUDA *capacity pruning* diganti PyTorch. **Bug buku:** `masked_fill` tidak *in-place*, sehingga random routing tidak terjadi; diganti `masked_fill_` (5,5% → 20,7% slot-2 di-drop) |

## Eksperimen tambahan
Validasi tokenizer vs. HF, uji atensi dua arah vs. kausal, pelatihan MLM mini (prediksi dua arah), embedding kontekstual kata *bank*, dan lapisan MoE lengkap (parameter total vs. aktif).

## Catatan
Notebook resmi penulis untuk Bab 3 tidak memuat kode MoE (Listing 3.8–3.9), sehingga bagian ini disusun langsung dari listing buku.

## Dependensi
`torch`, `transformers`, `sentence-transformers`, `huggingface_hub`, `regex`, `numpy`, `matplotlib`.
