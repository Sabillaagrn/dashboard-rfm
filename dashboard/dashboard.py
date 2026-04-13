import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt
import datetime as dt

# =========================
# CONFIG
# =========================
st.set_page_config(page_title="Dashboard Analisis", layout="wide")

# =========================
# TITLE
# =========================
st.title("📊 Dashboard Analisis Transaksi Pelanggan")
st.markdown("Analisis tren transaksi dan perilaku pelanggan menggunakan metode RFM.")

st.divider()

# =========================
# LOAD DATA
# =========================
df = pd.read_csv("dashboard/main_data.csv")
df['order_date'] = pd.to_datetime(df['order_date'])

# =========================
# KPI SECTION
# =========================
st.subheader("📌 Key Metrics")

col1, col2, col3 = st.columns(3)

col1.metric("Total Transaksi", f"{len(df):,}")
col2.metric("Total Customer", f"{df['customer_id'].nunique():,}")
col3.metric("Total Revenue", f"{df['payment_value'].sum():,.0f}")

st.divider()

# =========================
# TREND TRANSAKSI
# =========================
st.subheader("📈 Tren Transaksi Bulanan")

df['month'] = df['order_date'].dt.to_period('M')
trend = df.groupby('month')['order_id'].count()

fig, ax = plt.subplots(figsize=(10,4))
trend.plot(ax=ax, marker='o')

ax.set_title("Jumlah Transaksi per Bulan")
ax.set_xlabel("Bulan")
ax.set_ylabel("Jumlah Transaksi")
plt.xticks(rotation=45)

st.pyplot(fig)

st.info("Terlihat adanya fluktuasi transaksi dengan kecenderungan meningkat hingga periode tertentu.")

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
# RFM CHART + TABLE
# =========================
col1, col2 = st.columns([2,1])

with col1:
    fig2, ax2 = plt.subplots(figsize=(8,4))
    rfm['RFM_Score'].value_counts().sort_index().plot(kind='bar', ax=ax2)

    ax2.set_title("Distribusi RFM Score")
    ax2.set_xlabel("RFM Score")
    ax2.set_ylabel("Jumlah Customer")

    st.pyplot(fig2)

with col2:
    st.subheader("📊 Ringkasan")
    st.write(rfm.describe())

st.success("Mayoritas pelanggan berada pada kategori nilai menengah hingga tinggi.")

st.divider()

# =========================
# FOOTER
# =========================
st.caption("Dashboard dibuat untuk analisis perilaku pelanggan menggunakan metode RFM.")