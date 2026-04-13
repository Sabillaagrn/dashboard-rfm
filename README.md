# 📊 Dashboard Analisis Transaksi & RFM Customer

## 📌 Deskripsi Project

Project ini bertujuan untuk melakukan analisis data transaksi pelanggan guna memahami pola perilaku pelanggan serta mengidentifikasi pelanggan dengan nilai tinggi menggunakan metode **RFM (Recency, Frequency, Monetary)**.

Hasil analisis kemudian divisualisasikan dalam bentuk dashboard interaktif menggunakan **Streamlit** agar lebih mudah dipahami dan dieksplorasi.

---

## 🎯 Tujuan Analisis

1. Menganalisis tren transaksi pelanggan dari waktu ke waktu
2. Mengidentifikasi pola transaksi yang terjadi pada periode tertentu
3. Mengelompokkan pelanggan berdasarkan nilai menggunakan metode RFM
4. Menyediakan dashboard interaktif sebagai media visualisasi data

---

## 📊 Insight Utama

### 🔹 Tren Transaksi

* Transaksi pelanggan menunjukkan tren peningkatan hingga akhir 2017
* Terdapat fluktuasi yang cukup signifikan pada tahun 2018
* Puncak transaksi terjadi pada akhir 2017 hingga awal 2018
* Belum ditemukan pola musiman yang konsisten

### 🔹 RFM Analysis

* Mayoritas pelanggan berada pada kategori nilai menengah hingga tinggi
* Skor RFM paling dominan berada di sekitar nilai tengah (±7)
* Pelanggan dengan nilai tinggi jumlahnya sedikit namun sangat berkontribusi
* Pelanggan dengan skor rendah berpotensi churn dan perlu perhatian

---

## 🗂️ Struktur Direktori

```
submission/
├── dashboard/
│   ├── dashboard.py
│   └── main_data.csv
├── data/
│   ├── data_1.csv
│   └── data_2.csv
├── notebook.ipynb
├── README.md
├── requirements.txt
└── url.txt
```

---

## ⚙️ Teknologi yang Digunakan

* Python
* Pandas
* Matplotlib
* Streamlit

---

## 🚀 Cara Menjalankan Dashboard

### 1. Clone / Download Project

Pastikan semua file berada dalam satu folder sesuai struktur.

### 2. Install Dependencies

Jalankan perintah berikut di terminal:

```
pip install -r requirements.txt
```

### 3. Jalankan Streamlit

Masuk ke folder dashboard:

```
cd submission/dashboard
```

Lalu jalankan:

```
python -m streamlit run dashboard.py
```

### 4. Akses Dashboard

Buka browser dan akses:

```
http://localhost:8501
```

---

## 📈 Fitur Dashboard

* Menampilkan KPI utama (Total Transaksi, Customer, Revenue)
* Visualisasi tren transaksi bulanan
* Analisis RFM (Recency, Frequency, Monetary)
* Distribusi skor RFM pelanggan

---

## 🧠 Metodologi

### 🔹 RFM Analysis

* **Recency (R):** Seberapa lama sejak transaksi terakhir
* **Frequency (F):** Seberapa sering pelanggan bertransaksi
* **Monetary (M):** Total nilai transaksi pelanggan

Setiap komponen dibagi ke dalam 4 kategori (quartile), kemudian dijumlahkan untuk menghasilkan **RFM Score**.

---

## 📌 Kesimpulan

Analisis menunjukkan bahwa sebagian besar pelanggan memiliki nilai yang cukup baik dengan distribusi dominan pada kategori menengah. Meskipun demikian, hanya sebagian kecil pelanggan yang benar-benar bernilai tinggi sehingga perlu strategi khusus untuk mempertahankan mereka. Selain itu, pola transaksi menunjukkan fluktuasi yang cukup tinggi sehingga diperlukan analisis lanjutan untuk memahami faktor yang memengaruhi perubahan tersebut.

---

## 👤 Author

Sabilla Anggraeni
Mahasiswa Teknik Informatika

---

## 🔗 Catatan

File `url.txt` akan berisi link dashboard apabila telah dilakukan deployment menggunakan Streamlit Cloud.
