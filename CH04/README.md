# Bab 04 — Text generation strategies and prompting techniques

**Rujukan buku:** Bab 4, hal. cetak 56–79 (PDF 78–101) · **Jenis notebook:** Hybrid · **Notebook:** [chapter_04.ipynb](chapter_04.ipynb)

## Ringkasan materi
*Decoding*: greedy (Pers. 4.1) dan beam search. *Sampling*: top-k, nucleus/top-p, temperature, dan kombinasinya. *Prompting*: zero-/one-/few-shot, CoT (+ self-consistency), structured CoT (Instructor), contrastive CoT, CoVe, ToT (Game of 24), ThoT, serta konsep *context engineering*.

## Status eksekusi
**Dieksekusi secara LOKAL** (CPU, ±30 menit karena generasi teks di CPU) tanpa error, dengan model [ADAPTASI] `Qwen/Qwen2.5-0.5B-Instruct`. Sel yang memerlukan OpenAI API **tidak dieksekusi** dan menampilkan pesan `[DILEWATI]`.

## Matriks keterlacakan listing
| Listing | Isi | Status | Catatan |
|---|---|---|---|
| 4.1 | Memuat model + greedy search | LOKAL — [ADAPTASI] | `model_id` tidak dicetak di buku (templat prompt menunjukkan Llama 3, *gated*). Diganti Qwen2.5-0.5B-Instruct; templat via `apply_chat_template`; `use_auth_token`→`token`, `torch_dtype`→`dtype` (transformers 5) |
| 4.2 | Beam search | LOKAL — [REPRODUKSI] | Parameter sama dengan buku |
| 4.3 | Top-k sampling | LOKAL — [REPRODUKSI] | Konfigurasi generasi bawaan model dinetralkan agar hanya `top_k` yang aktif |
| 4.4 | Nucleus sampling | LOKAL — [REPRODUKSI] | Sama |
| 4.5 | Temperature sampling | LOKAL — [REPRODUKSI] | Sama |
| 4.6 | Structured CoT dengan Instructor (gpt-4) | **API — tidak dieksekusi** | Kode siap (`RUN_API`). Pengganti lokal [TAMBAHAN]: JSON + validasi Pydantic |
| 4.7 | ToT dengan GPT-4 | **API — tidak dieksekusi** | Biaya ±US$1,50 (buku). Pengganti [TAMBAHAN]: algoritma BFS ToT dengan penilai deterministik |

## Eksperimen tambahan
Implementasi top-k/top-p/temperature/greedy/beam dari nol (greedy manual identik dengan HF; beam −8,51 vs. greedy −10,00 log-prob), sifat adaptif top-p (1–132 kandidat), entropi vs. temperatur, zero/few-shot, CoT + self-consistency (7 → 11), contrastive CoT, CoVe 4 langkah, dan metrik keragaman/kepastian antarstrategi.

## Catatan kritis terhadap buku
- Angka Gambar 4.4 untuk "T = 2" (±0,34/0,33/0,33) bersifat ilustratif; perhitungan eksak memberi 0,427/0,382/0,191.
- Buku menyebut top-k "keeps track of multiple hypotheses (beams)" lalu "maintains a single hypothesis" pada paragraf yang sama (hal. 62). Yang benar adalah yang kedua: top-k mempertahankan satu hipotesis.

## Menjalankan versi asli buku
- **Llama 3 di GPU:** set `MODEL_ID` (mis. `meta-llama/Llama-3.2-3B-Instruct`) dan `HF_TOKEN` setelah menyetujui lisensi Meta.
- **API:** `pip install instructor openai tree-of-thoughts-llm`, set `OPENAI_API_KEY`, ubah `RUN_API = True` (berbayar).

## Dependensi
`torch`, `transformers`, `accelerate`, `pydantic`, `numpy`, `matplotlib`; opsional `openai`, `instructor`, `tree-of-thoughts-llm`.
