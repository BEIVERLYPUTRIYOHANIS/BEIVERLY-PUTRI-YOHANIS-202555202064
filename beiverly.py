# Mengambil input dari user
total_detik = int(input("Masukkan total detik: "))

# Melakukan kalkulasi
jam = total_detik // 3600
sisa_detik = total_detik % 3600
menit = sisa_detik // 60
detik_akhir = sisa_detik % 60

# Menampilkan hasil
print(f"Hasil konversi: {jam} Jam, {menit} Menit, {detik_akhir} Detik")
