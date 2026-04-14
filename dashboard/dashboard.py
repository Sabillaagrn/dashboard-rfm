import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt
import datetime as dt

# =========================
# CONFIG
# =========================
st.set_page_config(page_title="Dashboard Analisis RFM", layout="wide")

# =========================
# TITLE
# =========================
st.title("📊 Dashboard Analisis Transaksi & RFM Customer")
st.markdown("Analisis tren transaksi dan segmentasi pelanggan untuk mendukung pengambilan keputusan bisnis.")

st.divider()

# =========================
# LOAD DATA
# =========================
@st.cache_data
def load_data():
    df = pd.read_csv("dashboard/main_data.csv")
    df['order_date'] = pd.to_datetime(df['order_date'])
    return df

df = load_data()

# =========================
# FILTER (🔥 nilai plus!)
# =========================
st.sidebar.header("🔎 Filter Data")

min_date = df['order_date'].min()
max_date = df['order_date'].max()

start_date, end_date = st.sidebar.date_input(
    "Pilih Rentang Tanggal",
    [min_date, max_date]
)

df = df[(df['order_date'] >= pd.to_datetime(start_date)) &
        (df['order_date'] <= pd.to_datetime(end_date))]

# =========================
# KPI SECTION
# =========================
st.subheader("📌 Key Metrics")

col1, col2, col3 = st.columns(3)

col1.metric("Total Transaksi", f"{df['order_id'].nunique():,}")
col2.metric("Total Customer", f"{df['customer_id'].nunique():,}")
col3.metric("Total Revenue", f"{df['payment_value'].sum():,.0f}")

st.divider()

# =========================
# TREND TRANSAKSI
# =========================
st.subheader("📈 Tren Transaksi Bulanan")

df['month'] = df['order_date'].dt.to_period('M')
trend = df.groupby('month')['order_id'].nunique()

fig, ax = plt.subplots(figsize=(10,4))
trend.plot(ax=ax, marker='o')

ax.set_title("Jumlah Transaksi per Bulan")
ax.set_xlabel("Bulan")
ax.set_ylabel("Jumlah Transaksi")
plt.xticks(rotation=45)

st.pyplot(fig)

st.info("""
Terlihat adanya fluktuasi transaksi dengan peningkatan hingga periode tertentu.
Disarankan untuk mengoptimalkan strategi marketing pada periode dengan tren menurun
dan mereplikasi strategi pada periode dengan performa tinggi.
""")

st.divider()

# =========================
# RFM ANALYSIS
# =========================
st.subheader("👥 RFM Analysis")

snapshot_date = df['order_date'].max() + dt.timedelta(days=1)

rfm = df.groupby('customer_id').agg({
    'order_date': lambda x: (snapshot_date - x.max()).days,
    'order_id': 'count',
    'payment_value': 'sum'
})

rfm.columns = ['Recency','Frequency','Monetary']

rfm['R'] = pd.qcut(rfm['Recency'], 4, labels=[4,3,2,1], duplicates='drop')
rfm['F'] = pd.qcut(rfm['Frequency'].rank(method='first'), 4, labels=[1,2,3,4])
rfm['M'] = pd.qcut(rfm['Monetary'], 4, labels=[1,2,3,4], duplicates='drop')

rfm['RFM_Score'] = rfm[['R','F','M']].astype(int).sum(axis=1)

# =========================
# SEGMENTASI (🔥 tambahan penting)
# =========================
def segment_customer(score):
    if score >= 10:
        return "High Value"
    elif score >= 7:
        return "Mid Value"
    else:
        return "Low Value"

rfm['Segment'] = rfm['RFM_Score'].apply(segment_customer)

# =========================
# RFM VISUAL
# =========================
col1, col2 = st.columns(2)

with col1:
    fig2, ax2 = plt.subplots(figsize=(8,4))
    rfm['RFM_Score'].value_counts().sort_index().plot(kind='bar', ax=ax2)

    ax2.set_title("Distribusi RFM Score")
    ax2.set_xlabel("RFM Score")
    ax2.set_ylabel("Jumlah Customer")

    st.pyplot(fig2)

with col2:
    fig3, ax3 = plt.subplots(figsize=(8,4))
    rfm['Segment'].value_counts().plot(kind='bar', ax=ax3)

    ax3.set_title("Segmentasi Customer")
    ax3.set_xlabel("Segment")
    ax3.set_ylabel("Jumlah Customer")

    st.pyplot(fig3)

st.success("""
Sebagian besar pelanggan berada pada kategori menengah.
Fokus utama bisnis adalah mempertahankan pelanggan High Value dan meningkatkan
nilai pelanggan Mid dan Low melalui strategi yang tepat.
""")

st.divider()

# =========================
# FOOTER
# =========================
st.caption("Dashboard dibuat oleh Sabilla Anggraeni untuk analisis perilaku pelanggan menggunakan metode RFM.")