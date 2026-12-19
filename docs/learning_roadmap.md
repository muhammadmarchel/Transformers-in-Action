# Peta Pembelajaran

Urutan belajar mengikuti urutan buku. Setiap tahap membangun di atas tahap sebelumnya.

```
Bagian 1 — Fondasi
  Bab 1  Mengapa transformer? (intuisi atensi)
    └─▶ Bab 2  Arsitektur lengkap + matematika (PE, atensi, MHA, FFN, gradien)
Bagian 2 — Transformer generatif
  Bab 3  Keluarga model: decoder-only · encoder-only · embedding · MoE
    ├─▶ Bab 4  Memilih token (decoding/sampling) + mengarahkan model (prompting)
    └─▶ Bab 5  Mengubah perilaku (RLHF, DPO, GRPO) + menambah pengetahuan (RAG)
Bagian 3 — Model khusus & produksi
  Bab 6  Multimodal (gambar, video, audio, RAG multimodal)
  Bab 7  Small language models (klasifikasi, SFT nada & terjemahan)
    └─▶ Bab 8  Melatih secara efisien (hyperparameter, PEFT, kuantisasi)
          └─▶ Bab 9  Men-deploy secara efisien (pruning, distilasi, sharding, KV cache, FlashAttention, RoPE)
                └─▶ Bab 10 Bertanggung jawab (bias, explainability, guardrail)
```

## Ketergantungan konsep antarbab
| Konsep | Diperkenalkan | Dipakai lagi di |
|---|---|---|
| Atensi, softmax, $\sqrt{d_k}$ | Bab 1–2 | Semua bab; FlashAttention (Bab 9) |
| Positional encoding sinusoidal | Bab 2 | RoPE/PI/YaRN (Bab 9), TMRoPE (Bab 6) |
| Causal mask & KV cache | Bab 2–3 | Decoding (Bab 4), optimasi inferensi (Bab 9) |
| Embedding & cosine similarity | Bab 3 | RAG (Bab 5), RAG multimodal & CLIP (Bab 6), mini-guard (Bab 10) |
| Distribusi token berikutnya | Bab 3–4 | Alignment (Bab 5), penalisasi token (Bab 10) |
| SFT & LoRA | Bab 5 | Bab 7 (praktik), Bab 8 (teori PEFT) |
| Metrik klasifikasi | Bab 7 | Guard model (Bab 10) |
| Kuantisasi | Bab 8 | Deployment (Bab 9), Llama 3 4-bit (Bab 10) |

## Saran jalur belajar
1. **Minggu 1–2 (fondasi):** Bab 1–3. Jalankan notebook Bab 2–3 secara lokal; semua berjalan di CPU.
2. **Minggu 3 (generasi):** Bab 4. Bandingkan strategi decoding pada model kecil.
3. **Minggu 4 (alignment & RAG):** Bab 5. DPO mini dan RAG lokal di CPU; versi 7B di Colab.
4. **Minggu 5 (spesialisasi):** Bab 6–7. Multimodal (CLIP, deteksi tabel) dan fine-tuning ModernBERT/Gemma.
5. **Minggu 6 (efisiensi):** Bab 8–9. PEFT, kuantisasi, pruning, distilasi, FlashAttention.
6. **Minggu 7 (etika):** Bab 10. Toksisitas, Captum, LIME, guardrail.

## Prasyarat
Aljabar linear (perkalian matriks, norma, dekomposisi), probabilitas dasar (softmax, cross-entropy, KL), Python dan PyTorch dasar.
