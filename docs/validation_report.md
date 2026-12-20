# Laporan Validasi

Laporan ini mencatat **apa yang benar-benar dijalankan dan diperiksa**, di lingkungan apa, dan apa yang belum tervalidasi. Semua angka di notebook adalah keluaran nyata dari eksekusi yang dicatat di sini.

## 1. Lingkungan eksekusi

| Komponen | Nilai |
|---|---|
| OS | Windows 11 Home (64-bit) |
| CPU / RAM | AMD Ryzen 5 7535HS / 7,3 GB (tekanan memori tinggi selama eksekusi) |
| GPU | RTX 3050 Laptop 4 GB, **tidak dipakai** (PyTorch build CPU) |
| Python | 3.14.6 (venv proyek) |
| Pustaka utama | torch 2.12.1+cpu, transformers 5.27.1, datasets 5.2.0, sentence-transformers 6.3.0, accelerate 1.16.0, peft 0.22.0, trl 1.20.0, captum 0.9.0, lime 0.2.0.1 (versi lengkap di `requirements.txt`) |
| Eksekutor | `nbclient` 0.11.0 (kernel `python3`, direktori kerja = folder bab) |

Setiap notebook mencetak versi pustakanya sendiri pada sel *setup* pertama.

## 2. Status eksekusi per notebook

| Bab | Sel kode | Sel `[DILEWATI]` | Error | Durasi (CPU) | Tingkat eksekusi | Catatan |
|---|---|---|---|---|---|---|
| 1 | 0 | — | — | — | Teori | Buku tidak memuat listing |
| 2 | 16 | 0 | 0 | 14 s (diukur ulang) | LOKAL penuh | Tanpa unduhan |
| 3 | 16 | 0 | 0 | ±3–6 menit | LOKAL penuh | Unduh Qwen3-Embedding-0.6B |
| 4 | 20 | 2 | 0 | ±30 menit | LOKAL + API dilewati | Generasi CPU dengan Qwen2.5-0.5B |
| 5 | 17 | 6 | 0 | ±35 menit | LOKAL + GPU/API dilewati | DPO mini ±15 menit |
| 6 | 14 | 4 | 0 | ±5 menit | LOKAL + GPU/API dilewati | CLIP, Table Transformer, PDF arXiv |
| 7 | 16 | 0 | 0 | ±3 jam | LOKAL penuh | Pelatihan ModernBERT + 2× SFT Gemma 270M |
| 8 | 13 | 4 | 0 | ±10 menit | LOKAL + GPU/Ray/W&B dilewati | Falcon/Qwen3 hanya konfigurasi |
| 9 | 12 | 3 | 0 | ±10 menit | LOKAL + GPU dilewati | vLLM, FlashAttention-3, Qwen3-8B |
| 10 | 17 | 4 | 0 | Sel terlama ±6,5 dan ±2 menit | LOKAL + *gated*/GPU dilewati | Llama 3, Prompt Guard 2, Llama Guard 4 |

Hitungan diperoleh otomatis dari berkas `.ipynb` yang di-commit. "Sel `[DILEWATI]`" adalah sel yang mencetak pesan `[DILEWATI]` beserta alasan dan cara menjalankannya. Sebagian sel itu tetap menjalankan bagian lokalnya (misalnya model pengganti). Durasi Bab 3–10 adalah perkiraan dari log eksekusi, dan bergantung pada kecepatan unduh serta beban memori.

### Eksekusi dua sesi kernel
Bab 2, 3, 4, 5, 6, dan 9 dieksekusi akhir dalam satu sesi kernel penuh (Bab 5 dan 9 setelah perbaikan memori). Pada bab di bawah ini, sebagian sel diperbaiki setelah eksekusi pertama. Agar pelatihan panjang tidak diulang, hanya sel yang terdampak yang dijalankan ulang dengan kernel baru; keluaran sel lain dipertahankan dari eksekusi pertama. Semua keluaran tetap hasil nyata, dan `execution_count` dinomori ulang berurutan.

| Bab | Sel dari eksekusi pertama | Alasan |
|---|---|---|
| 7 | Pelatihan & evaluasi ModernBERT | Konfigurasi Gemma (transformers 5/TRL 1.x) diperbaiki tanpa melatih ulang ModernBERT (±44 menit) |
| 8 | Pencarian *hyperparameter* | Perhitungan parameter Falcon diperbaiki (`tie_weights`) |
| 10 | GPT-2 (Listing 10.2), Captum (Listing 10.5–10.10) | Perbaikan LIME untuk IPython 9 dan penambahan uji prompt pemancing pada Listing 10.14 |

## 3. Pengujian otomatis

Perintah: `python -m pytest -q` → **38 passed** (lingkungan pada bagian 1).

| Berkas | Yang diuji |
|---|---|
| `tests/test_utils.py` (8 uji) | `set_seed`, `count_parameters`, estimasi memori, `softmax`, `format_bytes`, `skip_notice`, deteksi lingkungan, parser Financial PhraseBank |
| `tests/test_notebooks.py` (30 uji) | Per bab: notebook dan README ada; notebook valid menurut skema `nbformat`; Markdown memuat **Bagian 1–7**; setiap sel kode lolos `ast.parse` (baris `%`/`!` diabaikan); tidak ada pola kredensial (`hf_…`, `sk-…`, literal `api_key`/`token`) |

`ast.parse` memastikan **sintaks** sel yang tidak dieksekusi (GPU/API) benar, tetapi tidak membuktikan sel itu berjalan. Lihat bagian 5.

## 4. Pemeriksaan isi
- **Konsistensi angka:** setiap angka di sel analisis dan README bab disalin dari keluaran sel yang bersangkutan setelah eksekusi akhir, bukan dari eksekusi uji coba.
- **Pembanding buku:** angka buku selalu ditulis dengan atribusi ("buku: …"). Hasil yang cocok persis (mis. akurasi ModernBERT 0,9559 di Bab 7) maupun yang berbeda dilaporkan apa adanya beserta penjelasannya.
- **Errata:** setiap klaim bug pada buku diperagakan dengan kode yang dijalankan (mis. Listing 10.14) atau diverifikasi terhadap halaman PDF. Daftar lengkap ada di `docs/book_overview.md`.
- **Kerahasiaan:** tidak ada token/kunci di repositori; PDF, data, model, dan `outputs/` dikecualikan oleh `.gitignore`.

## 5. Yang BELUM tervalidasi
| Hal | Alasan | Cara memvalidasi |
|---|---|---|
| Sel `RUN_GPU` (pelatihan 7B 4-bit, Unsloth, bitsandbytes, Qwen2.5-Omni, Llama Guard 4, FlashAttention-3) | Tidak ada GPU CUDA dengan VRAM memadai | Colab GPU, set saklar `RUN_GPU = True` |
| Sel `RUN_API` (OpenAI, Novita, Jina) | Tidak ada kunci API | Set variabel lingkungan kunci, `RUN_API = True` |
| Sel `RUN_RAY` / `RUN_WANDB` | Ray/W&B tidak dipasang; W&B butuh akun | Lingkungan Linux/Colab |
| Model *gated* (Llama 3, Llama Prompt Guard 2, Llama Guard 4) | Butuh persetujuan lisensi Meta + `HF_TOKEN` | Setujui lisensi di Hugging Face |
| `environment.yml` | conda tidak terpasang di mesin penyusun | `conda env create -f environment.yml` |
| Python 3.12 / Linux | Hanya diuji pada Python 3.14 / Windows | Jalankan ulang di Colab |

Kode pada sel-sel ini mengikuti listing buku dengan penyesuaian API yang **sudah terverifikasi** pada pustaka versi terpasang (misalnya `processing_class`, `dtype`, `token`). Namun perilakunya di GPU belum diamati, sehingga tidak diklaim berhasil.

## 6. Masalah kosmetik yang diketahui
- Beberapa sel `del model; gc.collect()` menampilkan angka hasil `gc.collect()` (mis. `32`, `65`) di Bab 9 dan 10. Ini tidak memengaruhi hasil; sel tidak dijalankan ulang hanya untuk menghilangkannya.
- Peringatan pustaka yang tidak relevan dengan hasil tetap terlihat: `TqdmWarning` (ipywidgets tidak dipasang), "unauthenticated requests to the HF Hub" (tanpa `HF_TOKEN`), dan peringatan bf16 di CPU dari sentence-transformers.
- Path lokal pada teks peringatan pustaka (mis. `C:\Users\<user>\...\tqdm\auto.py`) disamarkan: nama pengguna Windows diganti `<user>`. Ini satu-satunya penyuntingan pada keluaran sel, dan hanya menyangkut path pada pesan peringatan.
- Ukuran notebook Bab 6 (1,3 MB) dan Bab 10 (2,2 MB) relatif besar karena gambar keluaran (halaman PDF, plot Captum, HTML LIME).
