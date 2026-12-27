# Pusat Retur | Prediksi pengajuan retur pesanan e-commerce

**Capstone Project · Bimbingan Karir Data Science 2026/2027**

**Yonathan Girsang** · A12.2023.07075 · Sistem Informasi · BK-DS-07

**[Coba aplikasi di Streamlit](https://prediksi-retur-retur-capstone-yonathan.streamlit.app/)** &nbsp; · &nbsp; **[Buka notebook di Google Colab](https://colab.research.google.com/github/yonathan07075/prediksi-retur-retur-capstone/blob/main/notebooks/Yonathan_Girsang_A12_2023_07075_BK_DS_07_FINALL.ipynb)**

[Notebook Capstone](notebooks/Yonathan_Girsang_A12_2023_07075_BK_DS_07_FINALL.ipynb) · [Deployment di Colab (§ 6.3)](https://colab.research.google.com/drive/1Qdsc5G82v6rTUY23SHSL2CuSwwjw-LDP#scrollTo=58c8d27b) · [Panduan Colab](#menjalankan-di-google-colab) · [Hasil sembilan eksperimen](#hasil-sembilan-eksperimen) · [Sumber data](https://www.kaggle.com/datasets/muhaldo/bk-ds-ecommerce-return)

Pusat Retur membantu tim operasional menentukan pesanan yang perlu diperiksa lebih dahulu. Aplikasi Streamlit menggunakan 14 informasi yang diperkirakan tersedia saat pesanan dibuat untuk memprediksi apakah pelanggan akan mengajukan retur. Keputusan menerima atau menolak pengajuan tetap berada di tangan tim yang menangani retur.

![Dashboard Pusat Retur dengan formulir pesanan di kiri dan hasil prediksi di kanan](assets/dashboard.png)

## Mencoba aplikasi

Buka [Pusat Retur di Streamlit](https://prediksi-retur-retur-capstone-yonathan.streamlit.app/) untuk mencoba prediksi tanpa instalasi.

1. Buka **Prediksi → Data contoh → Contoh 11%**. Model memprediksi pelanggan akan mengajukan retur.
2. Klik **Bandingkan skenario**. Di menu **Simulasi**, pilih **Kenaikan nilai (%)** dan geser nilai B ke 30%. Dengan isian contoh lainnya tetap, prediksi berubah menjadi tidak mengajukan retur.
3. Pilih **Simpan skenario B**. Buka **Riwayat** untuk menyaring atau mengunduh hasil dalam format CSV sebelum sesi berakhir.
4. Buka **Evaluasi model** untuk membandingkan accuracy, precision, recall, dan F1-score ketiga model setelah tuning.

Skor 0–1 menunjukkan kecenderungan model. Pada contoh 11%, skor model sebesar 0,634. Saat kenaikan nilai diubah menjadi 30%, skor turun menjadi 0,310. Skor ini belum dikalibrasi sebagai probabilitas retur. Perubahan skor dalam simulasi juga tidak membuktikan hubungan sebab akibat.

## Panduan membaca notebook

| Bagian | Isi |
|---|---|
| 1. Exploratory Data Analysis | Pemeriksaan nilai kosong, profil berulang, format data, distribusi kelas, dan korelasi. |
| 2. Direct Modeling | Hasil awal Decision Tree, Random Forest, dan Voting Classifier dengan 26 fitur. |
| 3. Modeling dengan Preprocessing | Pemilihan 14 fitur, pembersihan data, dan penyeimbangan kelas pada data latih. |
| 4. Hyperparameter Tuning | Pencarian parameter dengan GridSearchCV dan validasi silang terstratifikasi lima lipatan. |
| 5. Perbandingan dan analisis model | Perbandingan sembilan eksperimen, alasan pemilihan model, dan interpretasi fitur. |
| 6. Deployment | Penyimpanan pipeline beserta preprocessing, dua contoh prediksi, pengujian lokal, dependensi, dan deployment ke Streamlit Cloud. |

## Data dan metode

[Dataset BK DS Ecommerce Return](https://www.kaggle.com/datasets/muhaldo/bk-ds-ecommerce-return) memuat 25.000 baris dan 27 kolom. Target `return_requested` bernilai 1 untuk pesanan dengan pengajuan retur dan 0 untuk pesanan tanpa pengajuan. Sebanyak 25% pesanan memiliki pengajuan.

- **Pemeriksaan data.** Terdapat 56.617 sel kosong dan 5.842 profil yang masing-masing muncul dua kali. Semua ID pesanan unik. Untuk menghindari profil identik di kelompok latih dan uji, satu baris dipertahankan per profil berdasarkan 25 atribut selain ID dan target.
- **Pembagian data.** Sebanyak 15.326 profil digunakan untuk pelatihan dan 3.832 untuk pengujian. Pembagian menggunakan stratifikasi kelas dan `random_state=42`.
- **Eksperimen.** Decision Tree, Random Forest, dan Voting Classifier diuji dalam tiga skenario, yaitu Direct Modeling, Modeling dengan Preprocessing, dan Hyperparameter Tuning. Kesembilan eksperimen menggunakan profil uji yang sama.
- **Pencegahan kebocoran data.** Model aplikasi mengeluarkan fitur seperti `return_reason` karena alasan retur belum diketahui saat pesanan dibuat. Pipeline mempelajari batas pencilan, imputasi, encoding, dan skala dari data latih. Oversampling hanya diterapkan pada bagian latih.
- **Pemilihan model.** GridSearchCV menguji 54 konfigurasi menggunakan Stratified K-Fold dengan lima lipatan. Random Forest memperoleh rata-rata F1 validasi tertinggi sebesar **50,38%**.

## Hasil sembilan eksperimen

Nilai berikut diambil dari keluaran bagian 5.1 pada notebook Capstone. Precision, recall, dan F1-score mengacu pada kelas 1, yaitu pesanan dengan pengajuan retur.

| Skenario | Model | Accuracy | Precision | Recall | F1-score |
|---|---|---:|---:|---:|---:|
| Direct Modeling | Decision Tree | 89,14% | 80,04% | 75,37% | 77,63% |
| Direct Modeling | Random Forest | 95,49% | 93,95% | 87,58% | 90,65% |
| Direct Modeling | Voting | 92,48% | 89,32% | 79,44% | 84,09% |
| Preprocessing | Decision Tree | 67,51% | 35,78% | 37,68% | 36,71% |
| Preprocessing | Random Forest | 75,13% | 50,43% | 30,58% | 38,08% |
| Preprocessing | Voting | 63,28% | 36,06% | 60,65% | 45,23% |
| Tuning | Decision Tree | 67,85% | 40,64% | 62,11% | 49,13% |
| Tuning | Random Forest | 65,11% | 39,01% | 70,25% | 50,17% |
| Tuning | Voting | 62,08% | 36,77% | 71,82% | 48,64% |

## Alasan pemilihan model

Pada Direct Modeling, Random Forest mencapai F1 sebesar 90,65%. Namun, model ini menggunakan informasi seperti alasan retur yang belum diketahui saat pesanan dibuat. Agar prediksi bisa dilakukan saat pemesanan, aplikasi menggunakan **Random Forest hasil tuning** dengan 14 fitur. Model ini memperoleh F1 validasi silang tertinggi dan F1 uji sebesar **50,17%**.

Random Forest mendeteksi **673 dari 958 pengajuan** dan melewatkan 285 pengajuan. Model juga menandai 1.052 pesanan yang tidak diajukan retur. Dengan precision 39,01%, sekitar 39 dari 100 pesanan yang ditandai benar-benar memiliki pengajuan. Hasil ini perlu dipertimbangkan bersama kapasitas tim untuk melakukan pemeriksaan.

## Menjalankan di Google Colab

1. Siapkan `BK_DS_Ecommerce_Return.csv` sesuai [petunjuk dataset](data/SUMBER.md).
2. [Buka notebook dari repositori di Colab](https://colab.research.google.com/github/yonathan07075/prediksi-retur-retur-capstone/blob/main/notebooks/Yonathan_Girsang_A12_2023_07075_BK_DS_07_FINALL.ipynb). Jika tautan tidak terbuka, unduh [notebook Capstone](notebooks/Yonathan_Girsang_A12_2023_07075_BK_DS_07_FINALL.ipynb) dan pilih **File → Upload notebook** di [Google Colab](https://colab.research.google.com/).
3. Jalankan sel dependensi. Jika ada pustaka yang diperbarui, mulai ulang sesi sebelum melanjutkan.
4. Jalankan seluruh sel secara berurutan dan pilih CSV saat diminta. CSV adalah satu-satunya berkas masukan untuk analisis.
5. Lihat hasil sembilan eksperimen pada bagian 5.1. Pada bagian 6.3, bandingkan hasil kedua contoh pesanan dengan menu **Prediksi → Data contoh** di Streamlit.

[Tautan Colab di Google Drive](https://colab.research.google.com/drive/1Qdsc5G82v6rTUY23SHSL2CuSwwjw-LDP?usp=sharing) juga tersedia. Untuk menjalankan versi yang sama dengan repositori, gunakan tautan pada langkah 2.

## Struktur repositori

| Lokasi | Fungsi |
|---|---|
| [app.py](app.py) | Titik masuk Streamlit, pemuatan model, input, dan prediksi |
| [ui.py](ui.py) | Navigasi, gaya, dan panel hasil |
| [assets/](assets/) | Foto logistik dan pratinjau dashboard |
| [.streamlit/config.toml](.streamlit/config.toml) | Pengaturan aplikasi yang mempertahankan pilihan tema pengguna |
| [data/](data/) | Sumber dan petunjuk penempatan CSV |
| [model/](model/) | Pipeline terlatih yang digunakan aplikasi |
| [Notebook Capstone](notebooks/Yonathan_Girsang_A12_2023_07075_BK_DS_07_FINALL.ipynb) | Analisis lengkap tahap 1–6 beserta hasil eksperimen |
| [src/preprocessing.py](src/preprocessing.py) | Pembersihan dan pembatasan nilai ekstrem |
| [src/train.py](src/train.py) | Pelatihan ulang Random Forest dengan parameter terpilih |
| [requirements.txt](requirements.txt) | Dependensi aplikasi |
| [requirements-train.txt](requirements-train.txt) | Dependensi aplikasi dan analisis notebook |
| [.gitignore](.gitignore) | Pengecualian data lokal, rahasia, dan hasil pelatihan ulang |

## Menjalankan aplikasi

Gunakan Python 3.12 dan jalankan perintah berikut dari folder utama proyek.

```bash
python -m pip install -r requirements.txt
python -m streamlit run app.py
```

Untuk Streamlit Community Cloud, pilih cabang yang memuat proyek ini, gunakan Python 3.12 dan tetapkan `app.py` di direktori utama sebagai berkas aplikasi. Model dan gambar tersedia di repositori. Data pelatihan tidak perlu diunggah ke server.

## Mereproduksi hasil

Tahap 6 notebook menyimpan tiga berkas di folder `pusat-retur/` dalam sesi Colab.

| Berkas | Kegunaan |
|---|---|
| `model/model_retur.joblib` | Pipeline terlatih untuk memproses 14 fitur dan memprediksi pengajuan retur |
| `src/preprocessing.py` | Fungsi pembersihan dan pembatasan nilai ekstrem yang dipakai pipeline |
| `requirements.txt` | Versi pustaka untuk menjalankan aplikasi |

Kode aplikasi sudah tersedia di [app.py](app.py) dan [ui.py](ui.py). Aplikasi memakai model yang disertakan dalam repositori. Menjalankan notebook di Colab tidak mengubah model yang sedang digunakan Streamlit.

Untuk melatih ulang konfigurasi Random Forest terpilih tanpa menjalankan pencarian parameter, gunakan perintah berikut.

```bash
python -m pip install -r requirements-train.txt
python src/train.py
```

Skrip menyimpan hasil ke `outputs/model_retur.joblib`. Aplikasi tetap membaca `model/model_retur.joblib`. Angka di halaman Evaluasi model merujuk pada pengujian dalam notebook Capstone.
