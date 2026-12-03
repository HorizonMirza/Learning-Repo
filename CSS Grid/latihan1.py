def hitung_gaji(gaji_per_jam, jam_kerja_per_minggu):
    gaji_total = gaji_per_jam * jam_kerja_per_minggu
    return gaji_total

# Input gaji per jam
gaji_per_jam = float(input("Masukkan gaji per jam: "))

# Input jumlah jam kerja per minggu
jam_kerja_per_minggu = float(input("Masukkan jumlah jam kerja per minggu: "))

# Hitung gaji total
total_gaji = hitung_gaji(gaji_per_jam, jam_kerja_per_minggu)

# Menampilkan hasil
print(f"Gaji total per minggu adalah: {total_gaji}")
