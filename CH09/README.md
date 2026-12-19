# Bab 09 — Optimizing and scaling large language models

**Rujukan buku:** Bab 9, hal. cetak 182–202 (PDF 204–224) · **Jenis notebook:** Teori dominan + kode terbatas + eksperimen tambahan · **Notebook:** [chapter_09.ipynb](chapter_09.ipynb)

## Ringkasan materi
Pruning terstruktur/tak-terstruktur; distilasi (Tabel 9.1, *distilling step-by-step*); sharding (Tabel 9.2, ZeRO/FSDP); optimasi inferensi (KV cache, *paged attention*, *operator fusion*, vLLM); optimasi tingkat GPU (GEMM, tiling, *coalesced access*, grid–block–thread); FlashAttention & FlashAttention-3 (Hadamard); konteks panjang (RoPE, PI, YaRN, iRoPE, *needle in a haystack*).

## Status eksekusi
**Dieksekusi secara LOKAL** (CPU, ±10 menit) tanpa error. vLLM, FlashAttention-3, dan Qwen3-8B ditandai `[DILEWATI]`.

## Matriks keterlacakan listing
| Listing | Isi | Status | Catatan |
|---|---|---|---|
| (tanpa nomor) | `shard_and_load_model` | LOKAL [ADAPTASI] | Qwen2.5-0.5B, shard 200 MB; `no_split_module_classes` dibaca dari model (buku: `['Block']`, nama kelas Falcon lama); `tie_weights()`; `offload_folder` |
| 9.1 | Benchmark KV cache | LOKAL [ADAPTASI model] | Qwen2.5-0.5B (buku: Llama-3.2-3B, *gated*); `min_new_tokens` agar adil. Hasil 5,1× (buku 2,1× di GPU) |
| 9.2 | Gemma 3 via vLLM | Linux+GPU, tidak dieksekusi | **Bug buku:** server non-OpenAI; `message["content"]`; ID `google/gemma-3-4b` tidak ada; perintah memblokir sel |
| 9.3 | FlashAttention-3 | H100, tidak dieksekusi | *Placeholder* `<your model id>`; algoritma blok diverifikasi eksak secara lokal |
| 9.4–9.5 | RoPE scaling (vLLM/HF) | GPU, tidak dieksekusi | Judul Qwen3-8B vs. kode Gemma; `linear` vs. rekomendasi `yarn` |

## Eksperimen tambahan
Pruning (akurasi & latensi), distilasi (data penuh vs. 5%: 0,819 → 0,878), tiling dan pola akses memori, FlashAttention dari nol, transformasi Hadamard, RoPE/PI, dan simulasi *needle in a haystack*.

## Catatan kritis terhadap buku
1. Hal. 187: "175B membutuhkan 700 GB dalam FP16"; FP16 ≈ 350 GB (700 GB = FP32).
2. Kode sharding memakai nama kelas modul Falcon lama (`Block`).
3. Empat masalah pada Listing 9.2 dan ketidakcocokan judul/model pada Listing 9.4 (lihat tabel).
4. Proses distilasi untuk model komersial di Tabel 9.1 tidak selalu dipublikasikan penyedianya.

## Dependensi
Lokal: `torch`, `transformers`, `accelerate`, `scikit-learn`, `scipy`. GPU: `vllm`, `kernels`, `openai`.
