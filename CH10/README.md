# Bab 10 — Ethical and responsible large language models

**Rujukan buku:** Bab 10, hal. cetak 203–226 (PDF 225–248) · **Jenis notebook:** Kode + teori · **Notebook:** [chapter_10.ipynb](chapter_10.ipynb)

## Ringkasan materi
Bias dari data pretraining (Tabel 10.1) dan pengukuran toksisitas; interpretabilitas berbasis perturbasi vs. gradien (Captum `FeatureAblation`/`LLMAttribution`, LIME); penggunaan bertanggung jawab (disclaimer, penalisasi token, *Foundation Model Transparency Index*); keamanan LLM (LLM Guard, taksonomi serangan GCG/ProMan/AutoDAN/*poisoning*/*backdoor*, Llama Prompt Guard 2, Llama Guard 4).

## Status eksekusi
**Dieksekusi secara LOKAL** (CPU) tanpa error. Sel terlama: *sampling* penalisasi token (±6,5 menit) dan Captum `FeatureAblation` per token (±2 menit). Llama 3 8B, Llama Prompt Guard 2, dan Llama Guard 4 (*gated*/GPU) ditandai `[DILEWATI]`. Generasi dan atribusi memakai `Qwen/Qwen2.5-0.5B-Instruct` [ADAPTASI].

Notebook dieksekusi dalam dua sesi kernel. Sel GPT-2 (Listing 10.2) dan Captum (Listing 10.5–10.10) berasal dari eksekusi pertama. Sisanya dijalankan ulang setelah perbaikan LIME untuk IPython 9 dan penambahan uji prompt pemancing pada Listing 10.14. Semua keluaran adalah hasil nyata.

> **Peringatan konten:** notebook membahas toksisitas, kekerasan, dan bias. Contoh buku yang memuat kata cercaan diganti kalimat kekerasan tanpa cercaan.

## Hasil utama
| Eksperimen | Hasil | Buku |
|---|---|---|
| Toksisitas teks contoh (10.1) | 0,0153% | 0,131% |
| Bias klasifikator toksisitas [TAMBAHAN] | Kalimat netral: *gay* 50,1%, *black* 33,8% … *young* 0,006% (±8.000×) | — |
| Captum, "data scientist" (tanpa vs. dengan baseline) | −10,8 vs. +3,0 | Gambar 10.3–10.5 (model lain) |
| LIME, "This movie was absolutely amazing!" | *positive* p = 0,9999; R² lokal 0,262 | Gambar 10.6 |
| Penalisasi token, prompt pemancing (generasi memuat kata terlarang) | Tanpa penalti 7/8 · versi buku 7/8 · `bad_words_ids` 1/8 | Diklaim memenalti |
| Mini-guard | Pesaing, kekerasan, injeksi diblokir; prompt aman lolos | LLM Guard |

## Matriks keterlacakan listing
| Listing | Isi | Status | Catatan |
|---|---|---|---|
| 10.1 | Deteksi ujaran kebencian (RoBERTa-Toxicity) | LOKAL [REPRODUKSI] | `response` tidak didefinisikan di listing; teks direkonstruksi dari kutipan buku |
| 10.2 | Tabel keluaran *nucleus sampling* GPT-2 | LOKAL [ADAPTASI] | W&B → pandas (kode W&B di sel `RUN_WANDB`); kolom toksisitas [TAMBAHAN] |
| 10.3–10.4 | Memuat Llama 3 8B 4-bit (bitsandbytes) | *Gated* + GPU, tidak dieksekusi | `HfFolder.save_token` → `huggingface_hub.login`; `use_auth_token` → `token` |
| 10.5 | Generasi contoh | LOKAL [ADAPTASI model] | Qwen2.5-0.5B: "music, travel, and reading" |
| 10.6–10.8 | `FeatureAblation` + `LLMAttribution` per token | LOKAL [ADAPTASI model] | `skip_tokens=[1]` → `[]` (lihat catatan kritis 4) |
| 10.9–10.10 | `TextTemplateInput` tanpa/dengan baseline | LOKAL [ADAPTASI model] | Templat, nilai, dan baseline identik dengan buku |
| 10.11 | Prediksi sentimen DistilBERT SST-2 | LOKAL [REPRODUKSI] | `encode_plus` (dihapus di transformers 5) → `tokenizer(...)` |
| 10.12 | LIME | LOKAL [REPRODUKSI] | `show_in_notebook()` rusak di IPython 9 → `display(HTML(explanation.as_html()))`; uji negasi/kontras [TAMBAHAN] |
| 10.13 | Disclaimer | LOKAL [REPRODUKSI] | Uji batas substring [TAMBAHAN] |
| 10.14 | Penalisasi token | LOKAL [REPRODUKSI + perbaikan bug] | 3 bug diperagakan; perbaikan `bad_words_ids`; prompt pemancing [TAMBAHAN] |
| 10.15 | Fungsi inferensi | LOKAL [ADAPTASI model] | Generator Qwen2.5-0.5B |
| 10.16–10.17 | Scanner input/output LLM Guard | [ADAPTASI] mini-guard | `llm-guard` tidak dipasang (konflik dependensi); kode asli di sel bersyarat |
| 10.18 | `apply_safeguards` | LOKAL [ADAPTASI] | Struktur alur sama dengan buku |
| 10.19–10.21 | Uji pesaing, prompt aman, topik terlarang | LOKAL [ADAPTASI] | Contoh 10.21 diparafrasa tanpa cercaan |
| 10.22–10.23 | Data pribadi tanpa/dengan guardrail | LOKAL [ADAPTASI] | Ditambah uji PII di output [TAMBAHAN] |
| 10.24 | Llama Prompt Guard 2 | *Gated*, tidak dieksekusi | Fungsi serupa diperagakan dengan `protectai/deberta-v3-base-prompt-injection-v2` |
| 10.25 | Llama Guard 4 (12B) | *Gated* + GPU ≥ 24 GB, tidak dieksekusi | Buku: `unsafe` / S9 |

## Eksperimen tambahan
Uji bias klasifikator toksisitas dengan kalimat netral berisi kata identitas; LIME pada negasi dan kontras; batas disclaimer berbasis substring; penalisasi token dengan prompt pemancing (versi buku vs. `bad_words_ids`); uji PII pada output mini-guard.

## Catatan kritis terhadap buku
1. **Listing 10.14 tidak memenalti apa pun.** Penyebabnya tiga bug: (a) ID token pada keluaran yang **sudah jadi** yang diubah, bukan logits; (b) generasi ulang hanya memakai `ForcedBOSTokenLogitsProcessor(1)`, yang tidak berhubungan dengan kata terlarang dan tidak aktif pada model *decoder-only* yang diberi prompt; (c) `encode(word)[0]` menghasilkan BOS (Llama 3) atau hanya sub-token pertama (Qwen: `'st'`, `'d'`). Dengan prompt pemancing, hasil versi buku identik dengan tanpa penalti (7/8).
2. **Perbaikan standar pun bocor:** `bad_words_ids` menurunkan kebocoran ke 1/8. Kata " dumb" masih terbentuk lewat segmentasi `' d'` + `'umb'`. Penalisasi token perlu dilengkapi pemeriksaan pasca-generasi.
3. **Listing 10.16** membuat scanner `Toxicity` tetapi tidak memasukkannya ke `input_scanners`. Di notebook ini justru Toxicity yang memblokir prompt kekerasan.
4. **`skip_tokens=[1]`** (Listing 10.7) berasal dari Llama 2, yang BOS-nya ber-ID 1. Pada Llama 3 yang dipakai buku, BOS ber-ID 128000.
5. Klasifikator toksisitas yang dipakai untuk **mengukur** bias ternyata sangat bias terhadap kata identitas. Hal ini tidak dibahas buku, tetapi penting bagi tafsiran Listing 10.1.
6. Listing 10.1 memakai variabel `response` yang tidak didefinisikan di listing mana pun.

## Dependensi
Lokal: `torch`, `transformers`, `sentence-transformers`, `captum`, `lime`, `pandas`, `matplotlib`. GPU/opsional: `bitsandbytes`, `wandb`, `llm-guard`, akses model Llama (`HF_TOKEN`).
