import pandas as pd

# 1. Baca file CSV (sesuaikan nama/path file jika berbeda)
df = pd.read_csv("Electric_Vehicle_Population_Data.csv", sep=",")

# Cek kesehatan data awal
df.info()
print(df.isna().sum())
print("jumlah data duplicate", df.duplicated().sum())
print(df.describe())

# 2. Perbaikan penulisan nama kolom (huruf kecil & ganti spasi/tanda hubung jadi '_')
df.columns = (
    df.columns.str.strip()
    .str.lower()
    .str.replace(" ", "_", regex=False)
    .str.replace("-", "_", regex=False)
    .str.replace("(", "", regex=False)
    .str.replace(")", "", regex=False)
)

# 3. Perbaikan penulisan isi teks (hapus spasi berlebih & rapikan huruf besar/kecil)
kolom_teks = df.select_dtypes(include=["object", "string"]).columns

for col in kolom_teks:
    # Pertahankan nilai kosong (NaN) agar tidak berubah menjadi teks "nan"
    df[col] = df[col].where(
        df[col].isna(),
        df[col].astype(str).str.strip().str.replace(r"\s+", " ", regex=True),
    )

# Penyesuaian kapitalisasi per kolom (silakan hapus/ubah jika tidak diperlukan)
if "county" in df.columns:
    df["county"] = df["county"].where(
        df["county"].isna(), df["county"].str.title()
    )

if "city" in df.columns:
    df["city"] = df["city"].where(df["city"].isna(), df["city"].str.title())

if "state" in df.columns:
    df["state"] = df["state"].where(
        df["state"].isna(), df["state"].str.upper()
    )

if "make" in df.columns:
    df["make"] = df["make"].where(df["make"].isna(), df["make"].str.title())

# Cek hasil perbaikan penulisan
print("\nNama kolom setelah diperbaiki:")
print(df.columns.tolist())
print("\n5 baris pertama setelah diperbaiki:")
print(df.head())

# 4. Simpan hasil ke file CSV baru (opsional)
df.to_csv("Electric_Vehicle_Population_Data_clean.csv", index=False)