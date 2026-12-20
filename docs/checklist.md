# Checklist Penyelesaian Tugas

Status per kriteria keberhasilan PRD (Bagian 11). ✅ = terpenuhi · ⚠️ = terpenuhi dengan catatan.

| No. | Kriteria | Target | Status | Bukti / catatan |
|---|---|---|---|---|
| 1 | Repositori | `Transformers-in-Action` | ⚠️ | Repo Git lokal lengkap dengan riwayat commit per bab. **Belum di-push ke GitHub** (butuh akun/kredensial pengguna; lihat panduan publikasi di laporan akhir) |
| 2 | Cakupan bab | Seluruh bab menurut PDF | ✅ | 10/10 bab (CH01–CH10), sesuai daftar isi buku |
| 3 | Notebook | ≥1 per bab | ✅ | `CHxx/chapter_xx.ipynb`, 10 notebook |
| 4 | Reproduksi kode | Semua kode relevan diperhitungkan | ✅ | 137/137 listing tercatat di matriks keterlacakan README bab (LOKAL / COLAB / API + alasan) |
| 5 | Pembahasan teori | Mendalam per bab | ✅ | Bagian 2 tiap notebook: konsep, motivasi, mekanisme, persamaan beserta simbol |
| 6 | Penjelasan kode | Setiap bagian penting | ✅ | Sel Markdown sebelum setiap blok kode + label [REPRODUKSI]/[ADAPTASI]/[REKONSTRUKSI]/[TAMBAHAN] |
| 7 | Analisis output | Hasil dianalisis | ✅ | Sel "Analisis" setelah setiap keluaran + Bagian 4 (ringkasan analisis) |
| 8 | README bab | Tersedia setiap bab | ✅ | `CHxx/README.md` (10) |
| 9 | README utama | Dokumentasi lengkap | ✅ | `README.md`: 11 bagian sesuai PRD |
| 10 | Dependensi | Konfigurasi lingkungan | ✅ / ⚠️ | `requirements.txt` (versi teruji); `environment.yml` belum divalidasi (conda tidak terpasang) |
| 11 | Validasi | Pemeriksaan notebook & kode | ✅ | `pytest`: struktur 7 bagian, sintaks, pemindaian kredensial, uji utilitas; semua notebook dieksekusi lokal tanpa error (lihat `validation_report.md`) |
| 12 | Referensi | Sumber dicantumkan | ✅ | `docs/references.md` + referensi di akhir tiap notebook |

## Standar notebook (PRD Bagian 6)
- [x] Bagian 1 Pendahuluan (nomor, judul, pengantar, tujuan, konsep, hubungan antarbab) di 10 notebook
- [x] Bagian 2 Teori (Bahasa Indonesia akademik, persamaan beserta simbol)
- [x] Bagian 3 Implementasi (kode + penjelasan per blok)
- [x] Bagian 4 Analisis hasil
- [x] Bagian 5 Analisis tambahan (perbandingan, kelebihan/kekurangan, penerapan)
- [x] Bagian 6 Rangkuman
- [x] Bagian 7 Evaluasi (5 soal + pembahasan terpisah) di 10 notebook

## Integritas akademik
- [x] Tidak ada hasil fiktif. Semua angka adalah keluaran eksekusi nyata; angka buku dikutip dengan atribusi.
- [x] Bagian yang tidak dieksekusi ditandai `[DILEWATI]` beserta alasan dan cara menjalankannya.
- [x] Penyimpangan dari buku diberi label `[ADAPTASI]` dengan alasan.
- [x] PDF buku dan data/model tidak di-commit (`.gitignore`); tidak ada kode yang disalin dari repo resmi (lisensi *personal use*).
- [x] Tidak ada kredensial (dipindai `tests/test_notebooks.py`).
