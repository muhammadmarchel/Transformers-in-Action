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

### Penjelasan umum setiap bab

**Bab 1 — The need for transformers.** Bab pembuka ini menjelaskan mengapa arsitektur transformer menggantikan RNN dan LSTM dalam pemrosesan bahasa. Model *encoder–decoder* berbasis RNN memampatkan seluruh kalimat ke satu *context vector* dan memprosesnya token demi token, sehingga sulit menangkap hubungan jarak jauh dan lambat dilatih. Mekanisme atensi mengatasi kedua masalah itu: setiap token dapat langsung "melihat" token lain dan seluruh urutan diproses paralel. Bab ini juga memperkenalkan ekosistem model *pretrained* (Hugging Face), *fine-tuning*, *zero/few-shot*, serta keterbatasan LLM berukuran sangat besar. Buku tidak memuat kode untuk bab ini, sehingga notebooknya berisi pembahasan konsep.

**Bab 2 — A deeper look into transformers.** Bab ini membedah komponen transformer satu per satu: embedding token, *positional encoding* sinusoidal, *scaled dot-product attention*, *multi-head attention*, jaringan *feed-forward*, koneksi residual, dan normalisasi lapisan, lalu merangkainya menjadi encoder dan decoder. Notebook membangun semuanya dari nol di PyTorch. Implementasi *multi-head attention* buatan sendiri terbukti identik dengan `nn.MultiheadAttention` (selisih ±10⁻⁷). Eksperimen tambahan memperlihatkan mengapa skor atensi dibagi $\sqrt{d_k}$: tanpa penskalaan, varians skor tumbuh sebesar $d_k$ dan gradien softmax mengecil sekitar 10×. Eksperimen juga membandingkan aliran gradien LSTM dan transformer pada urutan panjang.

**Bab 3 — Model families and architecture variants.** Bab ini memetakan tiga keluarga transformer: *encoder-only* (BERT, untuk pemahaman teks), *decoder-only* (GPT, untuk generasi), dan *encoder–decoder* (T5), beserta tokenisasi BPE, *masked language modeling*, embedding kalimat, dan *Mixture of Experts* (MoE). Notebook mengimplementasikan BPE sendiri (hasilnya cocok dengan tokenizer Hugging Face pada 6/6 contoh), mengukur percepatan KV cache (1,5–2,8×), dan melatih MLM mini. Notebook juga memperagakan bahwa rumus *mask* di buku membocorkan atensi ke token masa depan. Pada MoE, hanya ±25% parameter yang aktif per token, inilah sumber efisiensinya.

**Bab 4 — Text generation strategies and prompting techniques.** Bab ini membahas cara model memilih token berikutnya (*greedy*, *beam search*, *top-k*, *nucleus sampling*, *temperature*) dan teknik *prompting* untuk penalaran: *chain-of-thought*, *self-consistency*, *tree-of-thoughts*, dan *chain-of-verification*. Karena model Llama 3 di buku memerlukan izin dan GPU, notebook memakai Qwen2.5-0.5B-Instruct secara lokal. Hasilnya memperlihatkan bahwa *beam search* menemukan urutan dengan log-probabilitas lebih tinggi daripada *greedy*, bahwa ukuran "nukleus" berubah drastis antarlangkah (1–132 token), dan bahwa teknik penalaran seperti CoVe kurang efektif pada model sekecil ini.

**Bab 5 — Preference alignment and retrieval-augmented generation.** Bab ini membahas cara menyelaraskan model dengan preferensi manusia, yaitu RLHF dengan *reward model* dan PPO, DPO yang langsung mengoptimalkan pasangan jawaban "dipilih vs. ditolak", dan GRPO, serta RAG yang mengambil dokumen relevan sebelum menjawab. Notebook menjalankan DPO mini di CPU: akurasi preferensi pada data latih naik dari 0% menjadi 100%, tetapi pada data uji hanya 41,67%. Ini contoh nyata *overfitting* pada data kecil. Pipeline RAG lokal (embedding Qwen3, *re-ranking* FlashRank) menghasilkan jawaban yang berpijak pada dokumen. Pelatihan model 7B dan versi berbasis API disiapkan untuk Colab.

**Bab 6 — Multimodal models.** Bab ini memperluas transformer ke gambar, video, audio, dan dokumen. *Vision Transformer* memecah gambar menjadi *patch*, CLIP menyelaraskan gambar dan teks dalam satu ruang embedding, dan model *omni* memproses beberapa modalitas sekaligus. Notebook menghitung mengapa *patch* diperlukan: atensi per piksel membutuhkan ±2,5 miliar pasangan, sedangkan per *patch* hanya 38.809. Notebook juga menjalankan CLIP untuk mencocokkan gambar dengan *caption* dan memproses PDF laporan teknis Qwen3 (35 halaman) dengan deteksi tabel otomatis, termasuk analisis *false positive*-nya. Model Qwen2.5-Omni-7B memerlukan GPU besar sehingga disiapkan untuk Colab.

**Bab 7 — Efficient and specialized small language models.** Bab ini berargumen bahwa model kecil yang dispesialisasikan sering lebih praktis daripada LLM raksasa, sebagai spesialis tugas, *guardrail*, atau komponen agen. Bab ini juga membahas metrik klasifikasi dan masalah ketidakseimbangan kelas. Notebook melatih ModernBERT untuk klasifikasi sentimen berita keuangan dan mencapai akurasi uji **0,9559, sama persis dengan buku**. Notebook juga melakukan *fine-tuning* Gemma 3 270M dengan LoRA untuk menghasilkan jawaban bernada prososial dan untuk terjemahan Inggris–Spanyol (skor chrF naik dari 22,4 menjadi 45,3).

**Bab 8 — Training and evaluating large language models.** Bab ini membahas pelatihan yang efisien: pencarian *hyperparameter* (termasuk *successive halving* dengan Ray Tune), *parameter-efficient fine-tuning* (LoRA, DoRA), dan kuantisasi (8-bit, 4-bit, NF4, *double quantization*) untuk menghemat memori. Notebook merekonstruksi *successive halving*, yang hanya memakai 40 epoch pelatihan secara total dibanding 128 epoch bila semua konfigurasi dilatih penuh, mengimplementasikan LoRA dan DoRA, dan menunjukkan mengapa NF4 memberi galat terkecil di antara format 4-bit. Notebook juga menghitung kebutuhan memori Falcon-7B dari konfigurasinya tanpa mengunduh bobot (FP32 25,79 GiB vs. 25,88 GiB di buku).

**Bab 9 — Optimizing and scaling large language models.** Bab ini berfokus pada cara membuat model lebih kecil dan lebih cepat: *pruning*, distilasi pengetahuan, *sharding* lintas perangkat, optimasi inferensi (KV cache, *paged attention*, vLLM), optimasi tingkat GPU (*tiling*, akses memori *coalesced*), FlashAttention, dan perluasan konteks (RoPE, YaRN). Kode buku pada bab ini sedikit, sehingga notebook menambahkan eksperimen pendukung. Hasilnya: *pruning* tak-terstruktur tidak mempercepat inferensi tanpa kernel khusus; distilasi paling bermanfaat saat data terbatas (akurasi 0,819 → 0,878); KV cache mempercepat generasi 5,1×; dan FlashAttention terbukti eksak, bukan aproksimasi.

**Bab 10 — Ethical and responsible large language models.** Bab penutup ini membahas bias dari data latih, interpretabilitas (Captum untuk atribusi fitur, LIME untuk penjelasan lokal), praktik penggunaan bertanggung jawab (disclaimer otomatis, penalisasi token), dan keamanan (LLM Guard, *jailbreak*, *prompt injection*, Llama Guard). Notebook menemukan bahwa klasifikator toksisitas yang dipakai buku sangat bias: kalimat netral yang menyebut identitas tertentu mendapat skor hingga ±8.000× lebih tinggi. Notebook juga membuktikan bahwa kode penalisasi token di buku (Listing 10.14) tidak memblokir apa pun, lalu memperbaikinya. Pipeline *guardrail* lokal berhasil memblokir prompt tentang pesaing, kekerasan, dan *injection*.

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
