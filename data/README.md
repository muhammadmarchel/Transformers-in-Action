# Data dan model

Folder ini sengaja **kosong di repositori**. Dataset dan bobot model **tidak di-commit** (ukuran besar dan lisensi pihak ketiga; lihat `.gitignore`). Semua sumber diunduh otomatis oleh notebook dari Hugging Face Hub ke *cache* lokal (`~/.cache/huggingface`) atau dari tautan yang tercantum.

## Model yang dipakai notebook

| Bab | Model | Akses | Ukuran perkiraan | Dieksekusi lokal? |
|---|---|---|---|---|
| 3 | `openai-community/gpt2` (berkas tokenizer saja) | Publik | ±2 MB | Ya |
| 3, 5 | `Qwen/Qwen3-Embedding-0.6B` | Publik | ±1,2 GB | Ya |
| 4, 5, 9 | `Qwen/Qwen2.5-0.5B-Instruct` (pengganti model Llama 3 di buku, [ADAPTASI]) | Publik | ±1 GB | Ya |
| 4 | Llama 3 (buku tidak menyebut `model_id`) | *Gated* (token HF + lisensi Meta) | 3–16 GB | Tidak (Colab) |
| 5 | `gpt2`, `unsloth/mistral-7b-bnb-4bit`, `unsloth/zephyr-sft-bnb-4bit`, `Qwen/Qwen3-4B` | Publik | 0,5–8 GB | Tidak (Colab) |
| 6 | `Qwen/Qwen2.5-Omni-7B`, `microsoft/table-transformer-detection`; Llama 4 Scout via API Novita | Publik / API | ±20 GB | Tidak (Colab/API) |
| 7 | `answerdotai/ModernBERT-base`, `google/gemma-3-270m-it` | Publik / *gated* | 0,3–0,6 GB | Lihat README Bab 7 |
| 8 | `tiiuae/falcon-7b`, `unsloth/Qwen3-4B-Base` | Publik | 8–15 GB | Tidak (Colab) |
| 9 | `meta-llama/Llama-3.2-3B-Instruct`, `google/gemma-3-4b`, `Qwen/Qwen3-8B` | *Gated* / publik | 6–16 GB | Tidak (Colab) |
| 10 | `s-nlp/roberta_toxicity_classifier`, `meta-llama/Meta-Llama-3-8B-Instruct`, `meta-llama/Llama-Prompt-Guard-2-86M`, `meta-llama/Llama-Guard-4-12B` | Publik / *gated* | 0,5–24 GB | Sebagian |

## Dataset yang dirujuk buku

| Bab | Dataset | Sumber | Catatan |
|---|---|---|---|
| 5, 7 | Financial PhraseBank (`sentences_allagree`) | Hugging Face Hub | Versi lama dimuat lewat skrip dataset; `datasets` ≥ 4 tidak lagi menjalankan skrip, lihat catatan di notebook Bab 7 |
| 5 | Alpaca-cleaned (`yahma/alpaca-cleaned`) | Hugging Face Hub | SFT |
| 5 | UltraFeedback binarized (`HuggingFaceH4/ultrafeedback_binarized`) | Hugging Face Hub | DPO |
| 7 | ProsocialDialog (`allenai/prosocial-dialog`) | Hugging Face Hub | SFT Gemma 3 270M |
| 7 | OPUS-100 (en–es) | Hugging Face Hub | Terjemahan |
| 8 | SuperGLUE CB (`super_glue`, `cb`) | Hugging Face Hub | Ray Tune |
| 5, 6 | Halaman web / PDF / video contoh dari penulis | Tautan di notebook | Rawan berubah/hilang |

## Token dan kunci API
Simpan sebagai **variabel lingkungan** (atau *Colab Secrets*), jangan pernah di dalam notebook:
`HF_TOKEN`, `OPENAI_API_KEY`, `NOVITA_API_KEY`, `JINA_API_KEY`, `WANDB_API_KEY`.
