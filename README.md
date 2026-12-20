# Transformers-in-Action — Reproduksi Kode dan Pembahasan Teoritis

> Proyek tugas individu mata kuliah **Deep Learning**: *Code Reproduction + Theoretical Deep-Dive from "Transformers in Action"*.
> Repositori ini **bukan** repositori resmi penulis buku. Isinya adalah notebook pembelajaran yang ditulis ulang secara mandiri, dalam Bahasa Indonesia.

## 1. Deskripsi proyek
Repositori ini mereproduksi kode dan membahas teori dari setiap bab buku *Transformers in Action* (Nicole Koenigstein, Manning, 2026). Setiap bab memiliki satu notebook Jupyter dengan tujuh bagian standar:
1. pendahuluan;
2. teori mendalam beserta persamaan;
3. implementasi kode;
4. analisis hasil;
5. analisis tambahan;
6. rangkuman;
7. evaluasi pemahaman beserta pembahasan.

Setiap blok kode diberi label asal-usulnya:

| Label | Arti |
|---|---|
| **[REPRODUKSI]** | Mengikuti listing buku |
| **[ADAPTASI]** | Diubah agar benar atau dapat dijalankan (model pengganti, versi pustaka, perbaikan bug), selalu dengan alasan |
| **[REKONSTRUKSI]** | Eksperimen yang dibahas buku tetapi kodenya tidak dicetak |
| **[TAMBAHAN]** | Eksperimen atau penjelasan di luar buku untuk memperdalam pemahaman |

## 2. Tujuan pengerjaan
- **Reproduksi kode:** menjalankan ulang 137 listing buku dengan memperhitungkan setiap listing. Yang tidak dapat dijalankan karena GPU, API berbayar, atau model *gated* dicatat terbuka beserta alasannya.
- **Pendalaman teori:** menjelaskan konsep, motivasi, mekanisme, dan persamaan secara bertahap.
- **Analisis kritis:** menguji perilaku kode dan klaim buku secara empiris. Lebih dari 30 temuan errata didokumentasikan di [docs/book_overview.md](docs/book_overview.md).
- **Reproduksibilitas:** seed tetap, versi pustaka tercatat, panduan lokal dan Colab.

## 3. Informasi buku
| | |
|---|---|
| Judul | *Transformers in Action* |
| Penulis | Nicole Koenigstein (kata pengantar: Luis Serrano) |
| Penerbit | Manning Publications, ©2026 (ISBN 9781633437883) |
| Bidang | Transformer & LLM, generasi teks, alignment & RAG, multimodal, SLM, PEFT & kuantisasi, optimasi, etika |
| Jumlah bab | 10 bab dalam 3 bagian |

## 4. Peta pembelajaran
Bab 1–2 (fondasi), lalu Bab 3–5 (transformer generatif), lalu Bab 6–10 (model khusus, efisiensi, etika). Rincian ketergantungan antarbab ada di [docs/learning_roadmap.md](docs/learning_roadmap.md).

## 5. Struktur repositori
```text
Transformers-in-Action/
├── README.md                 dokumentasi utama (berkas ini)
├── requirements.txt          dependensi dasar yang dipakai untuk eksekusi lokal (versi dipin)
├── environment.yml           lingkungan conda (Python 3.12)
├── .gitignore                mengecualikan PDF, data, model, checkpoint, rahasia
├── CH01/ … CH10/             satu notebook (chapter_XX.ipynb) + README per bab
├── utils/                    utilitas bersama
│   ├── environment.py        deteksi CPU/GPU/Colab, versi paket, akses rahasia
│   ├── common.py             seed, hitung parameter, timer, softmax, estimasi memori
│   └── data.py               pemuat Financial PhraseBank (pengganti skrip dataset usang)
├── data/README.md            daftar model & dataset beserta cara memperolehnya
├── docs/
│   ├── book_overview.md      daftar isi, pemetaan, errata buku
│   ├── learning_roadmap.md   peta & jalur belajar
│   ├── references.md         referensi
│   ├── validation_report.md  status eksekusi & validasi setiap notebook
│   └── checklist.md          checklist penyelesaian tugas
└── tests/
    ├── test_utils.py         uji unit utilitas
    └── test_notebooks.py     validasi struktur 7 bagian, sintaks, dan pemindaian kredensial
```

## 6. Ringkasan setiap bab
| Bab | Materi | Jenis | Listing | Status | Notebook |
|---|---|---|---|---|---|
| 1 | Kebutuhan akan transformer: RNN/LSTM, atensi, sejarah, ekosistem | Teori | 0 | Teori murni (tanpa sel kode; buku tidak memuat listing) | [CH01](CH01/chapter_01.ipynb) |
| 2 | Arsitektur transformer: embedding, *positional encoding*, *scaled dot-product* & *multi-head attention*, encoder–decoder | Hybrid | 6 | **LOKAL** (implementasi dari nol) | [CH02](CH02/chapter_02.ipynb) |
| 3 | Keluarga model: encoder/decoder/encoder–decoder, tokenisasi BPE, KV cache, embedding, MoE | Hybrid | 9 | **LOKAL** | [CH03](CH03/chapter_03.ipynb) |
| 4 | Strategi decoding & teknik *prompting* (CoT, *self-consistency*, ToT, CoVe) | Hybrid | 7 | **LOKAL** [ADAPTASI model]; sel OpenAI = API | [CH04](CH04/chapter_04.ipynb) |
| 5 | *Preference alignment* (RLHF, DPO, GRPO) & RAG | Kode berat | 25 | **LOKAL** (DPO mini, RAG lokal); pelatihan 7B = COLAB/API | [CH05](CH05/chapter_05.ipynb) |
| 6 | Model multimodal: ViT, CLIP, video, audio, pemrosesan PDF & tabel | Kode berat | 19 | **LOKAL** (CLIP, Table Transformer); Qwen2.5-Omni-7B = COLAB | [CH06](CH06/chapter_06.ipynb) |
| 7 | *Small language models*: ModernBERT, Gemma 3 270M + LoRA | Kode | 27 | **LOKAL** (akurasi ModernBERT 0,9559 = buku) | [CH07](CH07/chapter_07.ipynb) |
| 8 | Pelatihan & evaluasi: *hyperparameter tuning*, LoRA/DoRA, kuantisasi (NF4) | Kode | 14 | **LOKAL** (rekonstruksi); Ray/W&B/QLoRA GPU = COLAB | [CH08](CH08/chapter_08.ipynb) |
| 9 | Optimasi & *scaling*: pruning, distilasi, sharding, KV cache, FlashAttention, RoPE | Teori + kode terbatas | 5 | **LOKAL**; vLLM/FlashAttention-3 = GPU Linux/H100 | [CH09](CH09/chapter_09.ipynb) |
| 10 | Etika & keamanan: bias, Captum, LIME, disclaimer, penalisasi token, *guardrail* | Kode + teori | 25 | **LOKAL** [ADAPTASI model]; Llama 3/Llama Guard 4 = *gated*/GPU | [CH10](CH10/chapter_10.ipynb) |

Total **137 listing**. Matriks keterlacakan per listing ada di README setiap bab; status eksekusi dan durasi di [docs/validation_report.md](docs/validation_report.md).

Keterangan status: **LOKAL** = dieksekusi di mesin penyusun (CPU), keluaran nyata tersimpan. **COLAB/API** = kode disiapkan tetapi memerlukan GPU besar, API berbayar, atau model *gated* (lihat README bab).

## 7. Panduan instalasi
```bash
git clone <url-repo-ini> Transformers-in-Action
cd Transformers-in-Action
python -m venv .venv
# Windows: .venv\Scripts\activate   |   Linux/macOS: source .venv/bin/activate
python -m pip install -r requirements.txt                # termasuk peft, trl, FlashRank, captum, lime
python -m pytest -q                                      # uji utilitas + struktur notebook
```
- **GPU NVIDIA:** pasang PyTorch versi CUDA dari https://pytorch.org/get-started/locally/ sebelum `requirements.txt`.
- **Conda:** `conda env create -f environment.yml` (belum divalidasi; lihat catatan di berkas).
- **Windows:** bila muncul galat sertifikat TLS saat `pip`/unduhan Hugging Face, periksa variabel lingkungan `CURL_CA_BUNDLE`/`REQUESTS_CA_BUNDLE` yang menunjuk berkas yang tidak ada.

## 8. Panduan menjalankan notebook
- **Jupyter lokal:** `pip install jupyterlab`, lalu `jupyter lab` dan buka `CHxx/chapter_xx.ipynb`. Jalankan dari dalam folder bab agar paket `utils/` ditemukan.
- **Google Colab:** unggah notebook dan folder `utils/` (atau *clone* repo), lalu *Runtime → Change runtime type → GPU*. Pada sel *setup*, ubah saklar `RUN_GPU = True` dan/atau `RUN_API = True` sesuai sumber daya.
- **Kunci & token:** simpan di variabel lingkungan atau *Colab Secrets* (`HF_TOKEN`, `OPENAI_API_KEY`, `NOVITA_API_KEY`, `JINA_API_KEY`, `WANDB_API_KEY`). Jangan menulisnya di notebook.
- **Kebutuhan GPU per bab:** Bab 5 (T4 untuk SFT/DPO 7B 4-bit), Bab 6 (≥24 GB untuk Qwen2.5-Omni-7B), Bab 8 (T4 untuk QLoRA; ≥32 GB untuk Falcon-7B FP32), Bab 9 (vLLM/Linux; H100 untuk FlashAttention-3), Bab 10 (T4 untuk Llama 3 8B 4-bit; ≥24 GB untuk Llama Guard 4).

## 9. Teknologi yang digunakan
Python 3.14 (diuji), PyTorch 2.12 (CPU), Hugging Face Transformers 5.27, Datasets 5.2, Sentence-Transformers 6.3, Accelerate, PEFT, TRL, scikit-learn, NumPy, SciPy, pandas, Matplotlib/Seaborn, PyMuPDF, FlashRank, Captum, LIME, nbformat/nbclient, pytest. Kode untuk pustaka yang tidak dapat dijalankan lokal (Unsloth, trlX, bitsandbytes, vLLM, Ray, W&B, LLM Guard, LangChain, LlamaIndex, OpenAI SDK) tersedia di sel bersyarat.

## 10. Referensi
Lihat [docs/references.md](docs/references.md). Sumber utama: Koenigstein, N. (2026). *Transformers in Action*. Manning.

## 11. Keterangan akademik
- Repositori ini adalah **proyek pembelajaran**: reproduksi dan pembahasan berdasarkan buku sebagai referensi utama. Seluruh teks penjelasan adalah parafrasa penyusun; kutipan langsung dibatasi pada potongan kode/istilah pendek dengan rujukan halaman.
- **Tidak ada** PDF, gambar halaman, atau teks panjang buku yang disertakan. Kode tidak disalin dari repositori resmi penulis, yang lisensinya membatasi untuk penggunaan pribadi. Implementasi ditulis ulang dari listing buku dengan atribusi nomor listing.
- Semua angka hasil di notebook adalah **keluaran nyata** dari eksekusi. Angka buku dikutip dengan atribusi dan tidak diklaim sebagai hasil penyusun. Bagian yang tidak dieksekusi ditandai `[DILEWATI]` beserta alasannya.
- Disarankan menyimpan repositori ini sebagai **privat** (dibagikan kepada dosen) mengingat hak cipta buku.
