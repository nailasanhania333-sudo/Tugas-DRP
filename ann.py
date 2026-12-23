import streamlit as st
import pandas as pd

# Konfigurasi halaman dashboard
st.set_page_config(page_title="Dashboard Populasi Kendaraan Listrik", layout="wide")

st.title("⚡ Dashboard Analisis Populasi Kendaraan Listrik (EV)")
st.write("Visualisasi interaktif berdasarkan dataset `Electric_Vehicle_Population_Data_clean.csv`.")

# 1. Baca Dataset Bersih (dengan fallback ke file mentah jika perlu)
try:
    df = pd.read_csv("Electric_Vehicle_Population_Data_clean.csv")
except FileNotFoundError:
    df = pd.read_csv("Electric_Vehicle_Population_Data.csv")

# Rapikan spasi di nama kolom
df.columns = [str(col).strip() for col in df.columns]

# Helper untuk mendeteksi nama kolom secara otomatis (case-insensitive)
def cari_kolom(kandidat):
    col_lower = {c.lower(): c for c in df.columns}
    for k in kandidat:
        if k.lower() in col_lower:
            return col_lower[k.lower()]
    return None

col_make = cari_kolom(["Make", "Merek"])
col_year = cari_kolom(["Model Year", "Year", "Tahun"])
col_type = cari_kolom(["Electric Vehicle Type", "EV Type", "Type"])
col_range = cari_kolom(["Electric Range", "Range"])
col_county = cari_kolom(["County", "City", "Wilayah"])

# Pastikan kolom numerik bertipe angka
if col_year:
    df[col_year] = pd.to_numeric(df[col_year], errors="coerce")
if col_range:
    df[col_range] = pd.to_numeric(df[col_range], errors="coerce")

# 2. Sidebar - Filter Interaktif
st.sidebar.header("Filter Data")
df_filtered = df.copy()

if col_make:
    pilihan_make = st.sidebar.multiselect(
        "Pilih Merek (Make):",
        options=sorted(df[col_make].dropna().unique()),
        default=sorted(df[col_make].dropna().unique())[:5]  # default 5 merek pertama biar ringan
    )
    if pilihan_make:
        df_filtered = df_filtered[df_filtered[col_make].isin(pilihan_make)]

if col_type:
    pilihan_type = st.sidebar.multiselect(
        "Pilih Tipe Kendaraan Listrik:",
        options=sorted(df[col_type].dropna().unique()),
        default=sorted(df[col_type].dropna().unique())
    )
    if pilihan_type:
        df_filtered = df_filtered[df_filtered[col_type].isin(pilihan_type)]

if col_year and df[col_year].notna().any():
    min_y, max_y = int(df[col_year].min()), int(df[col_year].max())
    rentang_tahun = st.sidebar.slider(
        "Rentang Tahun Model:",
        min_value=min_y,
        max_value=max_y,
        value=(min_y, max_y)
    )
    df_filtered = df_filtered[
        (df_filtered[col_year] >= rentang_tahun[0]) &
        (df_filtered[col_year] <= rentang_tahun[1])
    ]

# 3. KPI (Key Performance Indicators)
st.subheader("📌 Ringkasan KPI Utama")
col1, col2, col3, col4 = st.columns(4)

col1.metric("Total Kendaraan", f"{len(df_filtered):,}")
if col_make:
    col2.metric("Jumlah Merek", df_filtered[col_make].nunique())
if col_range and not df_filtered[col_range].dropna().empty:
    col3.metric("Rata-rata Jarak Tempuh", f"{df_filtered[col_range].mean():.1f} mil")
    col4.metric("Jarak Tempuh Tertinggi", f"{df_filtered[col_range].max():.0f} mil")
elif col_county:
    col3.metric("Jumlah Wilayah", df_filtered[col_county].nunique())

st.divider()

# 4. Visualisasi Berbasis Pertanyaan
g1, g2 = st.columns(2)

with g1:
    if col_make:
        st.subheader("🏆 Top 10 Merek Kendaraan Listrik")
        st.caption("Pertanyaan: Merek EV mana yang paling populer?")
        top_make = df_filtered[col_make].value_counts().head(10)
        st.bar_chart(top_make)

with g2:
    if col_year:
        st.subheader("📈 Tren Populasi EV per Tahun Model")
        st.caption("Pertanyaan: Bagaimana perkembangan jumlah EV dari tahun ke tahun?")
        tren_tahun = df_filtered[col_year].value_counts().sort_index()
        st.line_chart(tren_tahun)

if col_type:
    st.subheader("🔌 Distribusi Tipe Kendaraan Listrik (BEV vs PHEV)")
    st.caption("Pertanyaan: Tipe EV mana yang paling mendominasi?")
    st.bar_chart(df_filtered[col_type].value_counts())

# 5. Tabel Dataset Bersih
st.divider()
st.subheader("🗂️ Dataset Bersih (Sesuai Filter)")
st.dataframe(df_filtered.head(500), use_container_width=True)
st.caption("Menampilkan maksimal 500 baris pertama agar dashboard tetap ringan.")