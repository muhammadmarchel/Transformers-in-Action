# Bab 02 — A deeper look into transformers

**Rujukan buku:** Bab 2, hal. cetak 11–34 (PDF 33–56) · **Jenis notebook:** Hybrid (teori + kode dari nol) · **Notebook:** [chapter_02.ipynb](chapter_02.ipynb)

## Ringkasan materi
Masalah pelatihan RNN (*vanishing/exploding gradient*, *gradient clipping*), *encoder/decoder stack* ($N=6$, residual + LayerNorm, *masking*), *positional encoding* sinusoidal (Pers. 2.1), atensi (Pers. 2.2), *scaled dot-product attention* (Pers. 2.3), *multihead attention* (Pers. 2.4–2.5), dan FFN *position-wise*.

## Status eksekusi
**Dieksekusi penuh secara LOKAL** (CPU, Python 3.14.6, torch 2.12.1+cpu) tanpa error. Semua keluaran di notebook adalah hasil nyata dengan seed tetap. Tidak ada model *pretrained* atau unduhan.

## Matriks keterlacakan listing
| Listing | Isi | Status | Catatan |
|---|---|---|---|
| 2.1 | Encoder layer | LOKAL — [ADAPTASI] | `RELU(input_size, output_size)` bukan kelas PyTorch dan dimensi `2*dim_feedforward` tidak konsisten, diganti `Linear→ReLU→Dropout→Linear`; `batch_first=True` |
| 2.2 | Positional encoding | LOKAL — [REPRODUKSI] | Diverifikasi terhadap Pers. 2.1; Gambar 2.8 direproduksi |
| 2.3 | Scaled dot-attention (NumPy) | LOKAL — [REPRODUKSI] | Import ditambahkan (tidak dicetak di buku), seed ditetapkan |
| 2.4 | Multihead attention | LOKAL — [ADAPTASI] | **Bug buku:** `self.d_v` tidak didefinisikan, diganti `self.d_k` (sesuai Pers. 2.4). Diverifikasi setara `nn.MultiheadAttention` |
| 2.5 | Contoh pemakaian MHA | LOKAL — [REPRODUKSI] | Output `(32, 100, 512)` sama dengan buku |
| 2.6 | Position-wise FFN | LOKAL — [REPRODUKSI] | Sifat *position-wise* diuji |

## Eksperimen rekonstruksi dan tambahan
- [REKONSTRUKSI] Gambar 2.4: gradien LSTM vs. transformer per posisi token (kode tidak dicetak di buku).
- [REKONSTRUKSI] Gambar 2.13: varians *dot product* dan saturasi softmax dengan/tanpa $\sqrt{d_k}$.
- [TAMBAHAN] Sifat posisi relatif PE, verifikasi MHA vs. PyTorch, *causal/padding mask*, *gradient clipping*, encoder 6 lapis, dan biaya atensi terhadap panjang urutan.

## Catatan kritis terhadap buku
1. Bug `self.d_v` pada Listing 2.4 dan komponen non-standar pada Listing 2.1 (lihat tabel).
2. Buku menekankan bahwa penskalaan $\sqrt{d_k}$ mencegah gradien *meledak*. Eksperimen menunjukkan efek langsung pada softmax berupa gradien yang *mengecil* (saturasi), sesuai paper asli. Kesimpulan praktisnya sama: penskalaan menstabilkan pelatihan.
3. Hal. 12 mengatribusikan *On the Difficulty of Training Recurrent Neural Networks* kepada "Glorot et al.", padahal penulisnya Pascanu, Mikolov & Bengio (2013).

## Dependensi
`numpy`, `scipy`, `torch`, `matplotlib` (lihat [requirements.txt](../requirements.txt)). Waktu eksekusi di CPU: ±1–2 menit.
