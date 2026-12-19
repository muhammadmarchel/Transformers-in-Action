# Bab 08 — Training and evaluating large language models

**Rujukan buku:** Bab 8, hal. cetak 155–181 (PDF 177–203) · **Jenis notebook:** Kode + teori · **Notebook:** [chapter_08.ipynb](chapter_08.ipynb)

## Ringkasan materi
Parameter vs. *hyperparameter* dan *gradient descent*; Ray Data/Train/Tune dengan ASHA; pelacakan eksperimen dan *sweep* W&B; PEFT: LoRA (Pers. 8.1–8.2), DoRA (Pers. 8.3–8.4); kuantisasi (Tabel 8.1, Pers. 8.5–8.7); QLoRA (NF4, *double quantization*, *paged optimizers*, bfloat16); QA-LoRA; LQ-LoRA; memilih strategi PEFT.

## Status eksekusi
**Dieksekusi secara LOKAL** (CPU, ±10 menit) tanpa error. Sel Falcon diperbaiki (pengikatan `lm_head`) dan dijalankan ulang tanpa mengulang pencarian *hyperparameter*. Ray, W&B, Unsloth, dan bitsandbytes ditandai `[DILEWATI]`.

## Matriks keterlacakan listing
| Listing | Isi | Status | Catatan |
|---|---|---|---|
| 8.1 | HF → Ray Dataset (SuperGLUE CB) | Data: LOKAL [ADAPTASI] · Ray: COLAB/Linux | `load_dataset("super_glue","cb")` gagal di `datasets` 5, diganti `aps/super_glue`; **bug** `datasets` vs. `hf_dataset` |
| 8.2 | `tokenize_fn` | LOKAL [ADAPTASI] | `.to('cuda')` tanpa syarat diganti perangkat yang tersedia |
| 8.3–8.8 | `train_func`, TorchTrainer, Tuner, model terbaik, checkpoint, push Hub | COLAB/Linux, tidak dieksekusi | Konsep ASHA diperagakan dengan *successive halving* [TAMBAHAN] |
| 8.9–8.10 | W&B sweep | Butuh akun, tidak dieksekusi | Konfigurasi ditampilkan |
| 8.11 | LoRA ilustratif (SVD) | LOKAL [REPRODUKSI] | Seed ditambahkan |
| 8.12 | LoRA dengan Unsloth (Qwen3-4B-Base) | COLAB GPU, tidak dieksekusi | Ukuran adaptor dihitung dari konfigurasi (±66 juta parameter) |
| 8.13–8.14 | Falcon-7B dengan/tanpa bitsandbytes | COLAB GPU, tidak dieksekusi | Memori direkonstruksi analitis: 25,79 / 4,02 GiB vs. buku 25,88 / 4,07 GB |

## Eksperimen tambahan
Rekonstruksi Gambar 8.1–8.2 (+ kasus *overshoot*/divergen), *successive halving* 16 trial (40 vs. 128 epoch), galat LoRA vs. rank, verifikasi DoRA, kuantisasi absmax/blok/NF4 dari nol beserta entropi kode, dan memori Falcon-7B dari arsitektur *meta device*.

## Catatan kritis terhadap buku
1. Hal. 168: $A\in\mathbb R^{d\times k}$ seharusnya $\mathbb R^{r\times k}$.
2. Hal. 176: NF4 disebut memberi "kode lebih pendek"; NF4 berpanjang tetap 4 bit (yang dioptimalkan adalah posisi level).
3. Hal. 175: PTQ disebut "terbatas pada 8/6-bit"; GPTQ/AWQ rutin 4-bit.
4. Baseline "tanpa kuantisasi" (25,88 GB) adalah FP32, sehingga penghematan 4-bit terhadap bf16 praktis hanya ±3,2×.
5. Anotasi Listing 8.13–8.14 menyebut "float16 for computation", padahal kode memakai `bfloat16`.

## Dependensi
Lokal: `torch`, `transformers`, `datasets`, `accelerate`, `scipy`. Colab: `ray[data,train,tune]`, `wandb`, `unsloth`, `vllm`, `bitsandbytes`.
