# Belajar if, elif, dan else di Python
# Live Bayi Coding bareng Pasukan Dot

# ===== 1. Cek nilai ujian Pasukan Dot =====
nilai_pasukan = {
    "sitizahra": 95,
    "harada": 82,
    "samudra": 71,
    "alya": 64,
    "vann": 48,
}

print("=== RAPOR PASUKAN DOT ===")
for nama, nilai in nilai_pasukan.items():
    if nilai >= 90:
        predikat = "A (mantap jiwa)"
    elif nilai >= 80:
        predikat = "B (keren)"
    elif nilai >= 70:
        predikat = "C (lumayan)"
    elif nilai >= 60:
        predikat = "D (ayo semangat)"
    else:
        predikat = "E (remedial dulu ya)"
    print(f"{nama}: {nilai} -> {predikat}")

# ===== 2. Gelar Juragan Susu dari jumlah koin gift =====
print()
print("=== GELAR JURAGAN SUSU ===")
koin_gift = {"sitizahra": 7, "harada": 4, "yel": 2, "ceci": 1, "firma": 0}

for nama, koin in koin_gift.items():
    if koin >= 5:
        gelar = "Juragan Susu Sultan"
    elif koin >= 3:
        gelar = "Juragan Susu Kakap"
    elif koin >= 1:
        gelar = "Juragan Susu Pemula"
    else:
        gelar = "Pasukan Dot setia (gratis juga boleh)"
    print(f"{nama} ({koin} koin) = {gelar}")

# ===== 3. Bayi lagi ngapain? (cek jam) =====
from datetime import datetime

print()
jam = datetime.now().hour
print(f"Sekarang jam {jam}")
if jam < 6:
    print("Bayi lagi bobo, jangan berisik")
elif jam < 12:
    print("Bayi lagi minum susu pagi")
elif jam < 18:
    print("Bayi lagi ngoding siang")
else:
    print("Bayi lagi live bareng Pasukan Dot!")
