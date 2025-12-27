import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
import streamlit as st

# --- 1. SET JUDUL HALAMAN ---
st.set_page_config(page_title="Proyek Analisis Data", page_icon="🚲")
st.title("🚲 Dashboard Analisis Bike Sharing")
st.write("Nama: Nadhin Mutiara Hervani") 
st.write("Universitas Islam Negeri Raden Fatah")
st.markdown("---")

# --- 2. MEMUAT DATA ---
# Kita pakai @st.cache_data biar loading datanya cepat tidak berulang-ulang
@st.cache_data
def load_data():
    df = pd.read_csv("day.csv") # Pastikan file csv satu folder
    df['dteday'] = pd.to_datetime(df['dteday'])
    return df

df = load_data()

# --- 3. SIDEBAR (FILTER) ---
st.sidebar.header("Filter Data")
# Contoh filter tahun (0: 2011, 1: 2012)
selected_year = st.sidebar.selectbox("Pilih Tahun:", [0, 1], format_func=lambda x: "2011" if x == 0 else "2012")

# Filter data berdasarkan tahun pilihan
main_df = df[df['yr'] == selected_year]

# --- 4. VISUALISASI PERTAMA: MUSIM ---
st.subheader("1. Jumlah Penyewaan Berdasarkan Musim")

# Mapping nama musim
season_mapping = {1: 'Spring', 2: 'Summer', 3: 'Fall', 4: 'Winter'}
main_df['season_label'] = main_df['season'].map(season_mapping)

# Membuat Plot
fig1, ax1 = plt.subplots(figsize=(10, 6))
sns.barplot(x='season_label', y='cnt', data=main_df, estimator=sum, errorbar=None, ax=ax1, palette="Blues_d")
ax1.set_xlabel("Musim")
ax1.set_ylabel("Total Penyewaan")
ax1.set_title(f"Total Penyewaan Sepeda per Musim (Tahun {2011 if selected_year==0 else 2012})")

# Tampilkan di Streamlit
st.pyplot(fig1)

# Penjelasan Insight
with st.expander("Lihat Penjelasan Insight"):
    st.write("""
    - Musim **Gugur (Fall)** memiliki jumlah penyewaan tertinggi.
    - Musim **Semi (Spring)** cenderung memiliki penyewaan terendah.
    """)

# --- 5. VISUALISASI KEDUA: HARI KERJA VS LIBUR ---
st.subheader("2. Perbandingan Hari Kerja vs Libur")

# Mapping label
workingday_mapping = {0: 'Libur/Weekend', 1: 'Hari Kerja'}
main_df['workingday_label'] = main_df['workingday'].map(workingday_mapping)

# Membuat Plot
fig2, ax2 = plt.subplots(figsize=(8, 5))
sns.barplot(x='workingday_label', y='cnt', data=main_df, estimator=sum, errorbar=None, ax=ax2, palette="Reds_d")
ax2.set_xlabel("Kategori Hari")
ax2.set_ylabel("Total Penyewaan")
ax2.set_title("Perbandingan Penyewaan Hari Kerja vs Libur")

# Tampilkan di Streamlit
st.pyplot(fig2)

# Penjelasan Insight
with st.expander("Lihat Penjelasan Insight"):
    st.write("""
    - Jumlah penyewaan jauh lebih tinggi pada **Hari Kerja**.
    - Ini mengindikasikan sepeda digunakan untuk transportasi sehari-hari.
    """)

st.caption("Copyright (c) 2025")