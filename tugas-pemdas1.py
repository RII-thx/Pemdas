print("=== Program Gaji Karyawan ===")

gaji_pokok = 300000
golongan = int(input("Masukkan Golongan 1/2/3 : "))
pendidikan = input("Masukkan Pendidikan SMA/D1/D3/S1 : ").upper()
jam_kerja = int(input("Masukkan Jumlah Jam Kerja : "))

if golongan == 1:
    t_jabatan = 0.05 * gaji_pokok
elif golongan == 2:
    t_jabatan = 0.10 * gaji_pokok
elif golongan == 3:
    t_jabatan = 0.15 * gaji_pokok
else:
    t_jabatan = 0
    print("Golongan salah")

if pendidikan == "SMA":
    t_pendidikan = 0.025 * gaji_pokok
elif pendidikan == "D1":
    t_pendidikan = 0.05 * gaji_pokok
elif pendidikan == "D3":
    t_pendidikan = 0.20 * gaji_pokok
elif pendidikan == "S1":
    t_pendidikan = 0.30 * gaji_pokok
else:
    t_pendidikan = 0
    print("Pendidikan salah")

if jam_kerja > 8:
    lembur = (jam_kerja - 8) * 3500
else:
    lembur = 0

total_gaji = gaji_pokok + t_jabatan + t_pendidikan + lembur

print("\n-----------------------------------")
print("Gaji Pokok           : Rp", gaji_pokok)
print("Tunjangan Jabatan    : Rp", t_jabatan)
print("Tunjangan Pendidikan : Rp", t_pendidikan)
print("Honor Lembur         : Rp", lembur)
print("-----------------------------------")
print("Total Gaji           : Rp", total_gaji)
