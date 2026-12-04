import os
import pandas as pd

# 1. Persiapan Data & Folder Output
INPUT_FILE = "Electric_Vehicle_Population_Data.csv"  # sesuaikan nama file CSV kamu
OUTPUT_DIR = "output_analisis"
os.makedirs(OUTPUT_DIR, exist_ok=True)

df = pd.read_csv(INPUT_FILE, low_memory=False)

# Bersihkan spasi berlebih di nama kolom jika ada
df.columns = df.columns.str.strip()

KOL_TAHUN = "Model Year"
KOL_ANGKA = "Electric Range"
KOL_KATEGORI = "Make"
KOL_IDENTITAS = "VIN (1-10)"

# Pastikan kolom angka & tahun bertipe numerik
df[KOL_ANGKA] = pd.to_numeric(df[KOL_ANGKA], errors="coerce")
df[KOL_TAHUN] = pd.to_numeric(df[KOL_TAHUN], errors="coerce")

# 2. Kolom Turunan (Tahun / Bulan / Kuartal)
df["tahun"] = df[KOL_TAHUN].astype("Int64")
# Karena dataset ini hanya memiliki Model Year (tanpa tanggal/bulan asli),
# kolom bulan dan kuartal disiapkan sebagai placeholder agar struktur kolom turunan lengkap
df["bulan"] = pd.NA
df["kuartal"] = pd.NA
df["periode_bulan"] = df["tahun"].astype(str)

# 3. Perhitungan KPI (4 KPI utama)
total_range = df[KOL_ANGKA].sum(skipna=True)
rata_rata_range = df[KOL_ANGKA].mean(skipna=True)
jumlah_data = len(df)
jumlah_vin_unik = df[KOL_IDENTITAS].nunique(dropna=True)

kpi_df = pd.DataFrame([{
    "total_electric_range": total_range,
    "rata_rata_electric_range": rata_rata_range,
    "jumlah_baris_data": jumlah_data,
    "jumlah_vin_unik": jumlah_vin_unik,
}])
kpi_df.to_csv(os.path.join(OUTPUT_DIR, "kpi_utama.csv"), index=False)

# 4. Pengelompokan (Grouping) berdasarkan Kategori (Make) & urutkan terbesar
grouping_df = (
    df.groupby(KOL_KATEGORI, dropna=False)[KOL_ANGKA]
    .agg(total="sum", rata_rata="mean", jumlah_unit="count")
    .sort_values(by="total", ascending=False)
    .reset_index()
)
grouping_df.to_csv(os.path.join(OUTPUT_DIR, "grouping_make.csv"), index=False)

# 5. Analisis Tren per Bulan/Periode & Pertumbuhan per Tahun
tren_df = (
    df.groupby(["tahun", "bulan", "kuartal", "periode_bulan"], dropna=False)[KOL_ANGKA]
    .agg(total_nilai="sum", rata_rata_nilai="mean", jumlah_unit="count")
    .sort_values("tahun", ascending=True)
    .reset_index()
)
tren_df["pertumbuhan_tahunan_persen"] = tren_df["total_nilai"].pct_change() * 100
tren_df.to_csv(os.path.join(OUTPUT_DIR, "tren_dan_pertumbuhan.csv"), index=False)

# Periode / tahun dengan nilai tertinggi
periode_tertinggi_df = tren_df.sort_values(by="total_nilai", ascending=False).head(1)
periode_tertinggi_df.to_csv(os.path.join(OUTPUT_DIR, "periode_tertinggi.csv"), index=False)

# Nilai tertinggi & porsi terbesar per Identitas (VIN / Model)
peringkat_df = (
    df.groupby(["Model", KOL_KATEGORI], dropna=False)[KOL_ANGKA]
    .agg(total_nilai="sum", rata_rata_nilai="mean", jumlah_unit="count")
    .sort_values(by="total_nilai", ascending=False)
    .reset_index()
)
total_semua_peringkat = peringkat_df["total_nilai"].sum()
peringkat_df["porsi_persen"] = (
    (peringkat_df["total_nilai"] / total_semua_peringkat) * 100
    if total_semua_peringkat
    else 0
)
peringkat_df.to_csv(os.path.join(OUTPUT_DIR, "peringkat_dan_porsi.csv"), index=False)

print("Selesai! Hasil CSV tersimpan di folder:", OUTPUT_DIR)