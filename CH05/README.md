# Bab 05 — Preference alignment and retrieval-augmented generation

**Rujukan buku:** Bab 5, hal. cetak 80–102 (PDF 102–124) · **Jenis notebook:** Kode berat + teori · **Notebook:** [chapter_05.ipynb](chapter_05.ipynb)

## Ringkasan materi
MDP → RL dan PPO (*clipping*), RLHF; SFT; DPO (+IPO, KTO); GRPO (advantage relatif dalam grup); MixEval; RAG (retriever, generator, basis data vektor, *reranker*, *contextual compression*, varian agentic/corrective/self/fusion).

## Status eksekusi
**Dieksekusi secara LOKAL** (CPU, ±35 menit; DPO mini ±15 menit) tanpa error. Pelatihan model 7B, trlX, GRPO, dan versi API ditandai `[DILEWATI]`.

## Matriks keterlacakan listing
| Listing | Isi | Status | Catatan |
|---|---|---|---|
| 5.1 | GPT-2 + Financial PhraseBank | Data: LOKAL [ADAPTASI] · Model: COLAB | `load_dataset('financial_phrasebank')` gagal pada `datasets` ≥ 4; data asli dimuat via `utils.data` |
| 5.2–5.3 | Fungsi reward & praproses | LOKAL [REPRODUKSI] | Reward ≈ panjang kalimat (r = 0,997) |
| 5.4–5.5 | Pelatihan trlX & inferensi | COLAB, tidak dieksekusi | **Teks: PPO; kode: `default_ilql_config` (ILQL)** |
| 5.6–5.7, 5.10–5.12 | SFT Unsloth Mistral-7B 4-bit | COLAB T4, tidak dieksekusi | `dataset_text_field`/`max_seq_length` pindah ke `SFTConfig` di TRL baru |
| 5.8–5.9 | Templat & data Alpaca | LOKAL [REPRODUKSI] | 51.760 contoh |
| 5.13–5.16 | Data DPO UltraFeedback | LOKAL [REPRODUKSI] | 611/20 pasangan (fraksi 1%) |
| 5.17–5.21 | Pelatihan DPO, simpan, inferensi | COLAB, tidak dieksekusi | `beta`, `max_length` → `DPOConfig`; `tokenizer` → `processing_class` di TRL baru |
| 5.22 | GRPO dengan TRL | Reward & advantage: LOKAL · Pelatihan: COLAB | Listing berisi *placeholder*; parameter yang benar `num_generations` |
| 5.23 | RAG LangChain + OpenAI | API, tidak dieksekusi; pipeline setara LOKAL [ADAPTASI] | `LLM` tidak didefinisikan di listing |
| 5.24 | Flashrank rerank | LOKAL [ADAPTASI] | Pustaka `flashrank` langsung; dokumen "Amazon 2023" di listing tidak didefinisikan, sehingga dipakai artikel yang sama dengan L5.23 |
| 5.25 | JinaRerank | API, tidak dieksekusi | Butuh `JINA_API_KEY` |

## Eksperimen tambahan
- Visualisasi objektif PPO ter-*clip*.
- **DPO dari nol** (Qwen2.5-0.5B + LoRA): latih 100% (margin +2,18) vs. uji 41,7%, yaitu *overfitting* pada 48 pasangan.
- RAG lokal: embedding Qwen3 + Flashrank + generator 0,5B, dibandingkan dengan dan tanpa konteks.

## Catatan kritis terhadap buku
1. RLHF: teks menyebut PPO, tetapi kode memakai konfigurasi ILQL (trlX dengan `samples` + `rewards`).
2. GRPO: subbab 5.2.5 benar (*Group Relative* PO), tetapi "This chapter covers" dan ringkasan bab mendeskripsikannya sebagai *group-robust*/*worst-case across user groups*.
3. Deskripsi KL pada DPO (hal. 85): KL diregularisasi terhadap **model acuan**, bukan terhadap "distribusi preferensi manusia".

## Dependensi
Lokal: `torch`, `transformers`, `datasets`, `peft`, `sentence-transformers`, `flashrank`. Colab: `unsloth`, `trl`, `wandb`, `trlx` (lingkungan lama), `langchain*`, `openai`.
