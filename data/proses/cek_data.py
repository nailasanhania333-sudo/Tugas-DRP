import pandas as pd

# 1. Baca data mentah dari folder data/raw
df = pd.read_csv("Electric_Vehicle_Population_Data.csv")
print("Jumlah baris awal:", len(df))

# 2. Hapus baris yang seluruh nilainya terduplikasi
# keep='first' mempertahankan kemunculan pertama dan menghapus sisanya
df_clean = df.drop_duplicates(keep="first")
print("Jumlah baris setelah hapus duplikat:", len(df_clean))

# 3. Simpan hasil tahap 1 ke folder data/processed tanpa kolom index
df_clean.to_csv("01_tanpa_duplikat.csv", index=False)

