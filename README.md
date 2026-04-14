# 📊 Dashboard Analisis Transaksi & RFM Customer

## 📌 Deskripsi Project

Project ini bertujuan untuk melakukan analisis data transaksi pelanggan guna memahami pola perilaku pelanggan serta mengidentifikasi pelanggan dengan nilai tinggi menggunakan metode **RFM (Recency, Frequency, Monetary)**.

Hasil analisis divisualisasikan dalam bentuk dashboard interaktif menggunakan **Streamlit** agar lebih mudah dipahami dan dieksplorasi.

---

## 🎯 Tujuan Analisis

1. Menganalisis tren transaksi pelanggan dari waktu ke waktu
2. Mengidentifikasi pola transaksi pada periode tertentu
3. Mengelompokkan pelanggan berdasarkan nilai menggunakan metode RFM
4. Menyediakan dashboard interaktif sebagai media visualisasi data

---

## 🗂️ Struktur Direktori

```
submission/
├── dashboard/
│   ├── dashboard.py
│   └── main_data.csv
├── data/
│   ├── orders_dataset.csv
│   ├── customers_dataset.csv
│   ├── order_items_dataset.csv
│   └── order_payments_dataset.csv
├── notebook.ipynb
├── README.md
├── requirements.txt
└── url.txt
```

---

## ⚙️ Setup Environment

### 1. Clone / Download Project

Download dan ekstrak folder submission ke komputer Anda.

### 2. (Opsional) Membuat Virtual Environment

Disarankan menggunakan virtual environment agar dependensi terisolasi:

```
python -m venv venv
```

### 3. Aktivasi Virtual Environment

**Windows:**

```
venv\Scripts\activate
```

**Mac/Linux:**

```
source venv/bin/activate
```

---

## 📦 Install Dependencies

Install semua library yang dibutuhkan dengan perintah berikut:

```
pip install -r requirements.txt
```

---

## ▶️ Menjalankan Dashboard Secara Lokal

Masuk ke folder dashboard:

```
cd submission/dashboard
```

Jalankan aplikasi Streamlit:

```
streamlit run dashboard.py
```

---

## 🌐 Akses Dashboard Lokal

Setelah berhasil dijalankan, dashboard dapat diakses melalui browser pada alamat:

```
http://localhost:8501
```

---

## 🌐 Live Dashboard (Online)

Dashboard juga telah dideploy dan dapat diakses melalui link berikut:

https://dashboard-rfm-sabillaagrn.streamlit.app/

---

## 📊 Fitur Dashboard

* Menampilkan KPI utama (Total Transaksi, Total Customer, Total Revenue)
* Visualisasi tren transaksi bulanan
* Analisis Top Customer berdasarkan nilai transaksi
* Analisis RFM (Recency, Frequency, Monetary)
* Distribusi skor RFM pelanggan
* Filter data berdasarkan rentang waktu

---

## 🧠 Insight Utama

### 🔹 Tren Transaksi

* Transaksi pelanggan menunjukkan tren peningkatan hingga akhir 2017
* Terdapat fluktuasi yang cukup signifikan pada tahun 2018
* Puncak transaksi terjadi pada akhir 2017 hingga awal 2018
* Pola musiman belum terlihat secara konsisten

### 🔹 RFM Analysis

* Mayoritas pelanggan berada pada kategori nilai menengah
* Pelanggan dengan nilai tinggi jumlahnya relatif sedikit namun berkontribusi besar terhadap revenue
* Pelanggan dengan skor rendah berpotensi churn dan perlu strategi reaktivasi

---

## 🧠 Metodologi

### 🔹 RFM Analysis

* **Recency (R):** Waktu sejak transaksi terakhir pelanggan
* **Frequency (F):** Jumlah transaksi pelanggan
* **Monetary (M):** Total nilai transaksi pelanggan

Setiap komponen dibagi ke dalam 4 kategori (quartile), kemudian dijumlahkan untuk menghasilkan **RFM Score**.

---

## 📌 Kesimpulan

Analisis menunjukkan bahwa sebagian besar pelanggan berada pada kategori menengah, dengan hanya sebagian kecil pelanggan bernilai tinggi yang memberikan kontribusi signifikan terhadap pendapatan. Oleh karena itu, strategi bisnis perlu difokuskan pada mempertahankan pelanggan bernilai tinggi serta meningkatkan engagement pelanggan dengan nilai rendah.

Selain itu, tren transaksi yang fluktuatif menunjukkan perlunya analisis lanjutan untuk memahami faktor-faktor yang memengaruhi perubahan perilaku pelanggan.

---

## 🚀 Deployment (Opsional)

Dashboard dideploy menggunakan Streamlit Cloud dan link deployment juga disertakan dalam file `url.txt`.

---

## 👤 Author

Sabilla Anggraeni
Mahasiswa Teknik Informatika
