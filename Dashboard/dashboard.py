import streamlit as st
import pandas as pd

st.set_page_config(layout='wide')

st.title('Analisis Data Pelanggan Brazil Olist')

# Memuat data yang telah diolah
try:
    customers_processed_df = pd.read_csv('main_data.csv')
    st.success('Data main_data.csv berhasil dimuat!')
except FileNotFoundError:
    st.error('File main_data.csv tidak ditemukan. Pastikan Anda sudah menjalankan sel pemrosesan data sebelumnya.')
    customers_processed_df = pd.DataFrame()

if not customers_processed_df.empty:
    st.header('Overview Data Pelanggan')
    st.write('Berikut adalah 5 baris pertama dari data pelanggan yang telah diolah:')
    st.dataframe(customers_processed_df.head())

    st.write('Statistik Deskriptif:')
    st.dataframe(customers_processed_df.describe())

    st.header('Distribusi Pelanggan Berdasarkan Negara Bagian (State)')
    state_distribution = customers_processed_df['customer_state'].value_counts().reset_index()
    state_distribution.columns = ['State', 'Jumlah Pelanggan']
    st.dataframe(state_distribution)

    st.header('Distribusi Pelanggan Berdasarkan Kota (City)')
    city_distribution = customers_processed_df['customer_city'].value_counts().head(10).reset_index()
    city_distribution.columns = ['City', 'Jumlah Pelanggan']
    st.dataframe(city_distribution)

    st.header('Perbandingan Pelanggan: Sao Paulo (SP) vs Luar Sao Paulo')
    # Memastikan kolom 'region_group' ada atau dibuat jika belum ada
    if 'region_group' not in customers_processed_df.columns:
        customers_processed_df['region_group'] = customers_processed_df['customer_state'].apply(
            lambda x: 'Sao Paulo (SP)' if x == 'SP' else 'Luar Sao Paulo'
        )
    region_counts = customers_processed_df['region_group'].value_counts()
    region_percentage = customers_processed_df['region_group'].value_counts(normalize=True) * 100

    st.write('Statistik Lokasi Pelanggan:')
    st.write(region_counts)
    st.write('Persentase:')
    st.write(region_percentage.map("{:.2f}%".format))

    st.markdown("""
    *Catatan Penting:*
    Untuk menjalankan aplikasi Streamlit ini, Anda perlu menyimpan kode di atas ke dalam file Python (misalnya, app.py).
    Kemudian, buka terminal di lingkungan Anda (misalnya, di Colab dengan mengklik 'Terminal' di sidebar kiri, atau di komputer lokal Anda) dan jalankan perintah:
    bash
    streamlit run app.py
    
    Streamlit akan menampilkan URL di mana Anda dapat melihat aplikasi di browser Anda.
    """)
else:
    st.warning('Tidak ada data yang tersedia untuk ditampilkan.')