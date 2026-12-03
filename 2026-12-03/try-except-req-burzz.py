# Request dari kak burzz: cara pakai try di Python
# try = coba jalankan kode, except = tangkap error biar program tidak berhenti

# ===== 1. try dan except dasar =====
print("=== 1. Ubah teks jadi angka ===")
komentar = ["10", "25", "seratus", "7"]

for isi in komentar:
    try:
        angka = int(isi)
        print(f"'{isi}' berhasil jadi angka {angka}")
    except ValueError:
        print(f"'{isi}' bukan angka, dilewati aja")

# ===== 2. Banyak except untuk error yang beda =====
print()
print("=== 2. Bagi susu ke Pasukan Dot ===")
def bagi_susu(botol, orang):
    try:
        hasil = botol / orang
        print(f"{botol} botol dibagi {orang} orang = {hasil:.1f} botol per orang")
    except ZeroDivisionError:
        print("Tidak bisa dibagi ke 0 orang, susunya buat bayi aja")
    except TypeError:
        print("Jumlahnya harus angka ya kak")

bagi_susu(10, 4)
bagi_susu(10, 0)
bagi_susu(10, "burzz")

# ===== 3. try, except, else, finally =====
print()
print("=== 3. Cari koin gift Pasukan Dot ===")
koin = {"burzz": 5, "sitizahra": 7, "harada": 4}

def cek_koin(nama):
    try:
        jumlah = koin[nama]
    except KeyError:
        print(f"{nama} belum kasih gift, tetap sayang kok")
    else:
        print(f"{nama} sudah kasih {jumlah} koin, makasih Juragan Susu!")
    finally:
        print("-- selesai cek", nama)

cek_koin("burzz")
cek_koin("vann")

# ===== 4. Tampilkan pesan error aslinya =====
print()
print("=== 4. Lihat pesan error-nya ===")
try:
    daftar = [1, 2, 3]
    print(daftar[10])
except IndexError as e:
    print("Ketangkep error:", e)

print()
print("Program tetap jalan sampai akhir, makasih kak burzz!")
