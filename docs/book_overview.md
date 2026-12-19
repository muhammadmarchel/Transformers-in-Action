# Ikhtisar Buku — *Transformers in Action*

## Informasi buku
| Item | Keterangan |
|---|---|
| Judul | *Transformers in Action* |
| Penulis | Nicole Koenigstein (Königstein); kata pengantar oleh Luis Serrano |
| Penerbit | Manning Publications Co., Shelter Island, NY — ©2026 |
| ISBN | 9781633437883 |
| Bidang | Arsitektur transformer & LLM, generasi teks dan *prompting*, *preference alignment* & RAG, model multimodal, *small language models*, pelatihan/PEFT/kuantisasi, optimasi & *scaling*, etika dan keamanan |
| Struktur | 3 bagian, **10 bab**, referensi (hal. 227), indeks (hal. 231) |
| Kode | 137 listing bernomor; kode lengkap tersedia di repositori penulis (notebook per bab dengan tombol Colab) |

**Konvensi halaman di repo ini:** nomor halaman yang dikutip adalah **halaman cetak**. Pada PDF yang dipakai penyusun, **halaman PDF = halaman cetak + 22** (Bab 1 dimulai di hal. cetak 3 = PDF 25).

## Daftar isi dan pemetaan
| Bagian | Bab | Judul | Hal. cetak | Listing | Gambar* | Tabel |
|---|---|---|---|---|---|---|
| 1. Foundations of modern transformer models | 1 | The need for transformers | 3–10 | 0 | 4 | 0 |
|  | 2 | A deeper look into transformers | 11–34 | 6 | 18 | 0 |
| 2. Generative transformers | 3 | Model families and architecture variants | 37–55 | 9 | 4 | 1 |
|  | 4 | Text generation strategies and prompting techniques | 56–79 | 7 | 11 | 0 |
|  | 5 | Preference alignment and retrieval-augmented generation | 80–102 | 25 | 2 | 0 |
| 3. Specialized models | 6 | Multimodal models | 105–128 | 19 | 8 | 1 |
|  | 7 | Efficient and specialized small language models | 129–154 | 27 | 7 | 1 |
|  | 8 | Training and evaluating large language models | 155–181 | 14 | 15 | 1 |
|  | 9 | Optimizing and scaling large language models | 182–202 | 5 | 11 | 2 |
|  | 10 | Ethical and responsible large language models | 203–226 | 25 | 7 | 1 |

\* Dihitung dari keterangan gambar yang diekstrak dari PDF; dapat berselisih ±1.

## Subbab per bab
- **Bab 1:** 1.1 The transformers breakthrough (Translation before transformers; How are transformers different?; Unveiling the attention mechanism; The power of multihead attention) · 1.2 How to use transformers · 1.3 When and why to use transformers · 1.4 From transformer to LLM: The lasting blueprint
- **Bab 2:** 2.1 From seq-2-seq models to transformers (difficulty of training RNNs; attention mechanisms; vanishing gradients; exploding gradients) · 2.2 Model architecture (encoder/decoder stacks; positional encoding; attention; position-wise FFNs)
- **Bab 3:** 3.1 Decoder-only models · 3.2 The decoder-only architecture · 3.3 Encoder-only models (MLM) · 3.4 Embedding models and RAG (What is an embedding?) · 3.5 MoE in LLMs (How MoE works)
- **Bab 4:** 4.1 Decoding and sampling (greedy, beam, top-k, nucleus, temperature) · 4.2 The art of prompting (zero-shot, one/few-shot, CoT, structured CoT with Instructor, contrastive CoT, CoVe, ToT, ThoT)
- **Bab 5:** 5.1 RLHF (MDP → RL; human feedback + RL) · 5.2 DPO (SFT; DPO; inference; optimized versions; GRPO) · 5.3 MixEval · 5.4 RAG (first look; why/when; core components)
- **Bab 6:** 6.1 Getting started · 6.2 Combining modalities · 6.3 Modality-specific tokenization (images; image analysis with an MLLM; patches to video cubes; video extraction; audio embeddings; audio-only pipeline) · 6.4 Multimodal RAG
- **Bab 7:** 7.1 The power of small · 7.2 Small models as agents · 7.3 Classification with SLMs (evaluation; accuracy & F1; Financial PhraseBank) · 7.4 Gemma 3 270M for prosocial tone · 7.5 Gemma 3 270M for EN–ES translation · 7.6 Broader use cases
- **Bab 8:** 8.1 Hyperparameters (gradient descent) · 8.2 Tuning & HPO (tracking experiments) · 8.3 PEFT (LoRA; DoRA; quantization; QLoRA; QA-LoRA; LQ-LoRA; choosing a strategy)
- **Bab 9:** 9.1 Model optimization (pruning; distillation) · 9.2 Sharding · 9.3 Inference optimization · 9.4 GPU-level optimization (FlashAttention) · 9.5 Long-context windows (RoPE; YaRN, PI, iRoPE)
- **Bab 10:** 10.1 Biases (identifying bias; interpretability) · 10.2 Transparency & explainability (Captum; LIME) · 10.3 Responsible use (transparency index) · 10.4 Safeguarding (jailbreaks; hazardous abuse)

## Karakter kode di buku
- Listing sengaja dipangkas: *import* dihapus, banyak yang "simplified/abstracted", dan sebagian berisi *placeholder* (`your_dataset_name`, `<your model id>`, `LLM`).
- Sebagian listing ditulis dalam TensorFlow 1.x (GPT-2, Bab 3) atau bergantung pada pustaka khusus (Fairseq, FastMoE, trlX, Unsloth, vLLM, LLM Guard).
- Banyak contoh memerlukan GPU (T4 hingga H100) atau API berbayar (OpenAI, Novita, Jina) dan model *gated* (Llama, Gemma).
- Repositori resmi penulis (`Nicolepcx/Transformers-in-Action`) tidak sepenuhnya sinkron dengan edisi 2026: tidak ada CH01, pin dependensinya lama, dan kode MoE Bab 3 tidak ada. Lisensinya hanya untuk penggunaan pribadi, sehingga repo ini **tidak menyalin** kodenya; implementasi ditulis ulang dari listing buku.

## Ringkasan per bab
| Bab | Inti materi | Jenis notebook |
|---|---|---|
| 1 | Mengapa transformer menggantikan RNN; atensi; multihead; model *pretrained*; LLM sebagai turunan transformer | Teori |
| 2 | Gradien RNN; encoder/decoder; positional encoding; scaled dot-product & multihead attention; FFN | Hybrid (kode dari nol) |
| 3 | Decoder-only (BPE, causal mask, KV cache); encoder-only (MLM); embedding & RAG; MoE | Hybrid |
| 4 | Greedy/beam/top-k/top-p/temperature; zero/few-shot, CoT, CoVe, ToT, ThoT | Hybrid |
| 5 | RLHF/PPO, SFT, DPO (+IPO/KTO), GRPO, MixEval, RAG | Kode berat + teori |
| 6 | MLLM; ViT; video/audio tokenization; RAG multimodal (PDF, tabel) | Kode berat + teori |
| 7 | SLM; metrik klasifikasi; ModernBERT; SFT Gemma 3 270M (prososial & terjemahan) | Kode + teori |
| 8 | Hyperparameter; Ray Tune/ASHA; W&B; LoRA, DoRA, kuantisasi, QLoRA, QA-LoRA, LQ-LoRA | Kode + teori |
| 9 | Pruning, distilasi, sharding, KV cache, vLLM, tiling, FlashAttention, RoPE/YaRN/iRoPE | Teori dominan + kode terbatas |
| 10 | Bias, toksisitas, Captum, LIME, disclaimer, penalisasi token, LLM Guard, Prompt/Llama Guard | Kode + teori |

## Daftar temuan kritis (errata) terhadap buku
Semua temuan diverifikasi dari halaman cetak dan/atau eksekusi. Rinciannya ada di README dan notebook bab terkait.

| Bab | Lokasi | Temuan |
|---|---|---|
| 2 | Listing 2.1 | `RELU(input_size, output_size)` bukan kelas PyTorch; dimensi `2*dim_feedforward` tidak konsisten |
| 2 | Listing 2.4 | `self.d_v` tidak didefinisikan, sehingga `AttributeError` |
| 2 | hal. 12 | Makalah *On the Difficulty of Training RNNs* diatribusikan ke "Glorot et al.", padahal penulisnya Pascanu, Mikolov & Bengio |
| 2 | hal. 25–26 | Penekanan "mencegah gradien meledak"; efek langsung pada softmax adalah gradien yang **mengecil** (saturasi) |
| 3 | Listing 3.2 | `w + b*-1e10*(1-b)` tidak pernah me-*mask* (b(1−b)=0); `shape_list` 3 vs. 4 dimensi |
| 3 | Listing 3.6–3.7 | Nama model salah ketik `Owen/Owen3-Embedding-0.6B` (seharusnya `Qwen/…`) |
| 3 | Listing 3.9 | `masked_fill` tidak *in-place*, sehingga *random routing* GShard tidak pernah terjadi |
| 4 | Gambar 4.4 | Angka untuk "T = 2" bersifat ilustratif (eksak: 0,427/0,382/0,191) |
| 4 | Listing 4.1 | `model_id` tidak dicetak; `use_auth_token` sudah dihapus di transformers 5 |
| 5 | Listing 5.4 | Teks menyebut PPO, kode memakai `default_ilql_config` (ILQL) |
| 5 | Ringkasan bab | GRPO dideskripsikan sebagai "group-robust"; isi 5.2.5 benar: *Group Relative* PO |
| 5, 7 | Listing 5.1, 7.x | `load_dataset('financial_phrasebank', …)` gagal pada `datasets` ≥ 4 (skrip dataset) |
| 6 | Gambar 6.3 vs. hal. 110 | Grid dan ukuran patch tertukar (16×16 grid/14 px vs. 14×14 grid/16 px) |
| 6 | Listing 6.5 | `urlretrieve` dipakai untuk path lokal |
| 6 | Listing 6.12 | Anotasi "*bufio.Scanner*" (bahasa Go) di listing Python |
| 6 | Listing 6.13–6.14 | Nama `client` dipakai untuk Qdrant dan OpenAI sekaligus |
| 6 | Listing 6.16 | Regex `page_(d+).png` tidak pernah cocok (seharusnya `page_(\d+)\.png`) |
| 7 | hal. 151 | Contoh terjemahan setelah SFT disebut "akurat", padahal ada kata tak gramatikal ("enviasaré") dan makna bergeser |
| 7 | hal. 152 | Llama Guard disebut *encoder-based*; Llama Guard adalah LLM generatif (decoder) |
| 7 | Listing 7.22 | Perplexity dihitung atas seluruh teks chat (termasuk *system prompt* berpola), sehingga penurunan PPL berpotensi terlalu optimistis (diuji di notebook) |
| 8 | hal. 168 | $A\in\mathbb R^{d\times k}$, seharusnya $\mathbb R^{r\times k}$ |
| 8 | Listing 8.1 | `load_dataset("super_glue","cb")` gagal di `datasets` 5; variabel `datasets` vs. `hf_dataset`; `.to('cuda')` tanpa syarat |
| 8 | hal. 176 | NF4 disebut memberi "kode lebih pendek"; NF4 berpanjang tetap 4 bit |
| 8 | hal. 175 | PTQ disebut "terbatas pada 8/6-bit" (usang: GPTQ/AWQ 4-bit) |
| 9 | hal. 187 | "175B membutuhkan 700 GB dalam FP16" (FP16 ≈ 350 GB; 700 GB = FP32) |
| 9 | Sharding | `no_split_module_classes=['Block']` adalah nama kelas Falcon versi lama |
| 9 | Listing 9.2 | Server `vllm.entrypoints.api_server` bukan API OpenAI; `message["content"]` gagal di SDK v1; `google/gemma-3-4b` tidak ada di Hub |
| 9 | Listing 9.4 | Judul Qwen3-8B tetapi kode Gemma; skala `linear` vs. rekomendasi `yarn` |
| 10 | Listing 10.3 | `HfFolder.save_token` dan `use_auth_token` sudah usang/dihapus |
| 10 | Listing 10.14 | Penalisasi tidak bekerja (mengubah ID keluaran, bukan logits; `ForcedBOSTokenLogitsProcessor`; `encode(word)[0]`=BOS) |
| 10 | Listing 10.16 | Scanner `Toxicity` dibuat tetapi tidak dimasukkan ke `input_scanners` |
