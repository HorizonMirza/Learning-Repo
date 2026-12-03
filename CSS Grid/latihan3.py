def hitung_gaji_sebelum_pajak(gaji_per_jam, jam_kerja_per_minggu):
    gaji_sebelum_pajak = gaji_per_jam * jam_kerja_per_minggu
    return gaji_sebelum_pajak

def hitung_pajak(gaji_sebelum_pajak, pajak):
    pajak_pengurang = gaji_sebelum_pajak * (pajak / 100)
    return pajak_pengurang

def hitung_gaji_setelah_pajak(gaji_sebelum_pajak, pajak_pengurang):
    gaji_setelah_pajak = gaji_sebelum_pajak - pajak_pengurang
    return gaji_setelah_pajak

# Input gaji per jam
gaji_per_jam = float(input("Masukkan gaji per jam: "))

# Input jumlah jam kerja per minggu
jam_kerja_per_minggu = float(input("Masukkan jumlah jam kerja per minggu: "))

# Persentase pajak
pajak_persentase = 14

# Hitung gaji sebelum pajak
total_gaji_sebelum_pajak = hitung_gaji_sebelum_pajak(gaji_per_jam, jam_kerja_per_minggu)

# Hitung pajak
total_pajak = hitung_pajak(total_gaji_sebelum_pajak, pajak_persentase)

# Hitung gaji setelah pajak
total_gaji_setelah_pajak = hitung_gaji_setelah_pajak(total_gaji_sebelum_pajak, total_pajak)

# Menampilkan hasil
print(f"Gaji total sebelum pajak adalah: {total_gaji_sebelum_pajak}")
print(f"Pajak ({pajak_persentase}%) yang harus dibayar adalah: {total_pajak}")
print(f"Gaji total setelah pajak adalah: {total_gaji_setelah_pajak}")
