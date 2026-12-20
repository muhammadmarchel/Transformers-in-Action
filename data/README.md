# Data dan model

Folder ini sengaja **kosong di repositori**. Dataset dan bobot model **tidak di-commit** (ukuran besar dan lisensi pihak ketiga; lihat `.gitignore`). Semua sumber diunduh otomatis oleh notebook dari Hugging Face Hub ke *cache* lokal (`~/.cache/huggingface`) atau dari tautan yang tercantum. Berkas turunan yang dihasilkan notebook (misalnya gambar halaman PDF di Bab 6, *checkpoint* pelatihan di Bab 5/7, *shard* model di Bab 9) disimpan di folder `outputs/` bab masing-masing, yang juga di-`.gitignore`.

## Model yang benar-benar dieksekusi secara lokal (CPU)

| Bab | Model | Peran | Akses | Ukuran perkiraan |
|---|---|---|---|---|
| 3 | `openai-community/gpt2` (tokenizer saja) | Pembanding BPE | Publik | ±2 MB |
| 3, 5, 10 | `Qwen/Qwen3-Embedding-0.6B` | Embedding (Bab 3), retriever RAG (Bab 5), deteksi topik mini-guard (Bab 10) | Publik | ±1,2 GB |
| 4, 5, 9, 10 | `Qwen/Qwen2.5-0.5B-Instruct` | **[ADAPTASI]** pengganti Llama 3 / model 7B di buku | Publik | ±1 GB |
| 6 | `openai/clip-vit-base-patch32` | CLIP (kemiripan teks–gambar, halaman PDF) | Publik | ±600 MB |
| 6 | `microsoft/table-transformer-detection` | Deteksi tabel pada halaman PDF | Publik | ±110 MB |
| 7 | `answerdotai/ModernBERT-base` | Klasifikasi sentimen Financial PhraseBank | Publik | ±600 MB |
| 7 | `unsloth/gemma-3-270m-it` | **[ADAPTASI]** salinan publik `google/gemma-3-270m-it` (*gated*), SFT + LoRA | Publik (Gemma Terms of Use) | ±550 MB |
| 8 | `google/bert_uncased_L-4_H-256_A-4` | BERT-mini untuk *hyperparameter tuning* (buku tidak mencetak *checkpoint*-nya) | Publik | ±45 MB |
| 8 | `tiiuae/falcon-7b`, `Qwen/Qwen3-4B` | **Hanya konfigurasi** (*meta device*, tanpa unduh bobot) untuk hitung parameter/memori | Publik | <1 MB |
| 10 | `s-nlp/roberta_toxicity_classifier` | Deteksi toksisitas | Publik | ±500 MB |
| 10 | `gpt2` | Tabel keluaran *nucleus sampling* (Listing 10.2) | Publik | ±550 MB |
| 10 | `distilbert-base-uncased-finetuned-sst-2-english` | Klasifikasi sentimen untuk LIME | Publik | ±270 MB |
| 10 | `protectai/deberta-v3-base-prompt-injection-v2` | Deteksi *prompt injection* (model default LLM Guard) | Publik | ±740 MB |

## Model buku yang TIDAK dieksekusi lokal (kode tersedia di sel bersyarat)

| Bab | Model | Alasan |
|---|---|---|
| 4, 10 | `meta-llama/Meta-Llama-3-8B-Instruct` (Bab 4: `model_id` tidak dicetak buku) | *Gated* (token HF + lisensi Meta), GPU |
| 5 | `unsloth/mistral-7b-bnb-4bit`, `unsloth/zephyr-sft-bnb-4bit`, `Qwen/Qwen3-4B` (GRPO) | GPU CUDA (Unsloth, bitsandbytes) |
| 6 | `Qwen/Qwen2.5-Omni-7B`; Llama 4 Scout via API Novita | GPU ≥ 24 GB / kunci API |
| 8 | `tiiuae/falcon-7b` (bobot), `unsloth/Qwen3-4B-Base` | GPU (bitsandbytes, Unsloth) |
| 9 | `meta-llama/Llama-3.2-3B-Instruct`, `google/gemma-3-4b-it`, `Qwen/Qwen3-8B`, kernel `vllm-flash-attn3` | *Gated* / vLLM Linux / H100 |
| 10 | `meta-llama/Llama-Prompt-Guard-2-86M`, `meta-llama/Llama-Guard-4-12B` | *Gated*; Llama Guard 4 perlu GPU ≥ 24 GB |

## Dataset

| Bab | Dataset | Sumber | Dipakai lokal? | Catatan |
|---|---|---|---|---|
| 5, 7 | Financial PhraseBank (`Sentences_AllAgree`) | `takala/financial_phrasebank`, berkas `data/FinancialPhraseBank-v1.0.zip` | Ya | `datasets` ≥ 4 tidak lagi menjalankan skrip dataset; dimuat dari zip mentah oleh `utils/data.py` |
| 5 | UltraFeedback binarized (`HuggingFaceH4/ultrafeedback_binarized`) | Hugging Face Hub | Ya (subset kecil untuk DPO mini) | |
| 5 | Alpaca-cleaned (`yahma/alpaca-cleaned`) | Hugging Face Hub | Ya (dimuat dan diformat) | Pelatihan SFT 7B-nya tidak dijalankan (Colab GPU) |
| 7 | ProsocialDialog (`allenai/prosocial-dialog`) | Hugging Face Hub | Ya (subset) | SFT Gemma 3 270M |
| 7 | OPUS-100 en–es (`Helsinki-NLP/opus-100`) | Hugging Face Hub | Ya (subset) | SFT terjemahan |
| 8 | SuperGLUE CB (`aps/super_glue`, `cb`) | Hugging Face Hub | Ya | Pengganti `super_glue` yang berbasis skrip |
| 5, 6 | Halaman web / PDF / video contoh (mis. Qwen3 Technical Report, arXiv 2505.09388) | Tautan di notebook | Sebagian | Rawan berubah/hilang |

## Token dan kunci API
Simpan sebagai **variabel lingkungan** (atau *Colab Secrets*), jangan pernah di dalam notebook:
`HF_TOKEN`, `OPENAI_API_KEY`, `NOVITA_API_KEY`, `JINA_API_KEY`, `WANDB_API_KEY`.
