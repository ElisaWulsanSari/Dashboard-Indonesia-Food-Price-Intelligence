# Indonesia Food Price Intelligence
Dashboard BI & Data Storytelling harga komoditas pangan strategis Indonesia (2022-2026)

Aplikasi web interaktif untuk mata kuliah Visualisasi Data (Python, Streamlit, Plotly).

## Dataset
Indonesia PIHPS Food Commodity Prices Dataset (2022-2026; harian, 1 Jan 2022 - 12 Feb 2026), 10 komoditas
(beras, bawang merah, bawang putih, cabai merah, cabai rawit, daging ayam, daging sapi, gula pasir,
minyak goreng, telur ayam) pada tiga jenis pasar (tradisional, modern, produsen) per provinsi.
Struktur folder data: `data_komoditas_pangan/<jenis_pasar>/Cleaned_After_Imputation/*.csv`.

## Halaman
1. Overview: KPI dan ringkasan eksekutif
2. Tren Harga: harian/mingguan/bulanan, rata-rata bergerak 7 periode, heatmap musiman, ringkasan bulanan
3. Analisis Regional: disparitas antarprovinsi, perbandingan provinsi, sebaran harga
4. Rantai Pasokan: markup produsen, pasar tradisional, dan pasar modern
5. Volatilitas & Risiko: peta risiko, volatilitas bergulir, korelasi antarkomoditas
6. Proyeksi Harga: Holt damped trend, backtest 8 minggu, pembanding naif
7. Business Insights: narasi storytelling dan rekomendasi otomatis dari filter aktif
8. Data Management: kualitas data, daftar anomali, unduh CSV, kamus data

## Menjalankan
```bash
pip install -r requirements.txt
streamlit run app.py
```

## Catatan Metodologis
- Data diubah dari format lebar (tanggal x provinsi) ke format panjang.
- Anomali ekstrem didefinisikan sebagai harga > r x median atau < median / r pada setiap pasangan
  provinsi-pasar (r default 4, dapat diubah di sidebar). Nilai tersebut diabaikan dalam agregasi,
  bukan dihapus dari berkas sumber.
- Harga nasional adalah rata-rata sederhana antarprovinsi terpilih (tanpa pembobotan).
- Pola musiman dan hubungan dengan hari besar bersifat deskriptif, bukan pembuktian kausal.
- Pasar tradisional memiliki lebih sedikit hari tercatat dibanding pasar modern dan produsen.
- Kategori volatilitas (CV < 5% rendah, 5-15% sedang, >= 15% tinggi) bersifat indikatif, bukan standar baku.
- Penanda peristiwa (Ramadan, Idul Fitri, Natal, kenaikan BBM 3 Sep 2022, larangan ekspor CPO 28 Apr 2022) bersumber dari kalender dan keputusan pemerintah; kutip sumber resminya pada laporan.
- Proyeksi memakai Holt damped trend pada rata-rata mingguan; rentang kepercayaan adalah aproksimasi (simpangan baku residu x akar horizon).
- Identitas visual (nama dan logo) dibuat sendiri dan tidak menggunakan logo atau merek resmi PIHPS.
