import pandas as pd

# 1. Baca data yang sudah distandarisasi
df = pd.read_csv("02_standarisasi_teks.csv")

# 2. Contoh rekap jumlah data per kategori
if "kategori" in df.columns:
    rekap = df["kategori"].value_counts().reset_index()
    rekap.columns = ["kategori", "jumlah_data"]

    # 3. Simpan hasil analisis ke folder data/output
    rekap.to_csv("03_rekap_kategori.csv", index=False)