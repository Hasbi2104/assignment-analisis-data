import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
import os

# Set konfigurasi halaman Streamlit
st.set_page_config(page_title="Customer Demographics Dashboard", layout="wide")

# Fungsi untuk memuat data (menggunakan cache agar lebih cepat)
@st.cache_data
def load_data():
    # Mengambil path folder tempat file dashboard.py ini berada
    current_dir = os.path.dirname(os.path.abspath(__file__))
    # Menggabungkan path folder dengan nama file csv
    csv_path = os.path.join(current_dir, "main_data.csv")
    
    df = pd.read_csv(csv_path)
    return df

df = load_data()

# ========================
# SIDEBAR UNTUK FILTER
# ========================
st.sidebar.header("Filter Data")
# Menambahkan opsi "Semua" di pilihan State
state_options = ["Semua"] + sorted(df['customer_state'].unique().tolist())
selected_state = st.sidebar.selectbox("Pilih State (Provinsi):", state_options)

# Filter dataframe berdasarkan pilihan di sidebar
if selected_state != "Semua":
    filtered_df = df[df['customer_state'] == selected_state]
else:
    filtered_df = df

# ========================
# HALAMAN UTAMA (MAIN PAGE)
# ========================
st.title("📊 Customer Demographics Dashboard")
st.markdown("Dashboard ini menampilkan sebaran pelanggan berdasarkan lokasi (Kota, State, dan Region).")

# Menampilkan Key Performance Indicators (KPIs)
col1, col2, col3 = st.columns(3)
with col1:
    st.metric("Total Pelanggan Unik", f"{filtered_df['customer_unique_id'].nunique():,}")
with col2:
    st.metric("Total Kota", f"{filtered_df['customer_city'].nunique():,}")
with col3:
    st.metric("Total State", f"{filtered_df['customer_state'].nunique():,}")

st.markdown("---")

# ========================
# VISUALISASI DATA
# ========================
col_chart1, col_chart2 = st.columns(2)

with col_chart1:
    st.subheader("Top 10 Kota dengan Pelanggan Terbanyak")
    top_cities = filtered_df['customer_city'].value_counts().head(10).reset_index()
    top_cities.columns = ['Kota', 'Jumlah Pelanggan']
    
    # Membuat bar chart dengan seaborn
    fig, ax = plt.subplots(figsize=(8, 5))
    sns.barplot(data=top_cities, x='Jumlah Pelanggan', y='Kota', palette='viridis', ax=ax)
    ax.set_xlabel("Jumlah Pelanggan")
    ax.set_ylabel("Kota")
    st.pyplot(fig)

with col_chart2:
    st.subheader("Distribusi Pelanggan Berdasarkan Region Group")
    region_counts = filtered_df['region_group'].value_counts().reset_index()
    region_counts.columns = ['Region', 'Jumlah Pelanggan']
    
    # Membuat donut chart atau bar chart
    fig2, ax2 = plt.subplots(figsize=(8, 5))
    sns.barplot(data=region_counts, x='Jumlah Pelanggan', y='Region', palette='magma', ax=ax2)
    ax2.set_xlabel("Jumlah Pelanggan")
    ax2.set_ylabel("Region Group")
    st.pyplot(fig2)

st.markdown("---")

st.subheader("Distribusi Pelanggan Berdasarkan State")
if selected_state == "Semua":
    state_counts = filtered_df['customer_state'].value_counts().reset_index()
    state_counts.columns = ['State', 'Jumlah Pelanggan']
    
    fig3, ax3 = plt.subplots(figsize=(12, 5))
    sns.barplot(data=state_counts, x='State', y='Jumlah Pelanggan', palette='mako', ax=ax3)
    ax3.set_xlabel("State")
    ax3.set_ylabel("Jumlah Pelanggan")
    st.pyplot(fig3)
else:
    st.info(f"Hanya menampilkan data untuk State: **{selected_state}**. Ubah filter ke 'Semua' untuk melihat perbandingan antar state.")

# Menampilkan cuplikan data tabel
with st.expander("Lihat Detail Data Tabel"):
    st.dataframe(filtered_df.head(100))