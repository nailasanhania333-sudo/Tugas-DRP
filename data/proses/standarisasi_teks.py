import pandas as pd

# 1. Baca hasil dari tahap 1
df = pd.read_csv("01_tanpa_duplikat.csv")

# 2. Tentukan kolom teks/kategori yang ingin distandarisasi
kolom_teks = ["VIN (1-10)", "Country", "city","State"]

for col in kolom_teks:
    if col in df.columns:
        # Hapus spasi berlebih di awal/akhir lalu samakan kapitalisasi tiap kata
        df[col] = df[col].astype(str).str.strip().str.title()

# 3. Simpan hasil tahap 2 ke folder data/processed
df.to_csv("02_standarisasi_teks.csv", index=False)