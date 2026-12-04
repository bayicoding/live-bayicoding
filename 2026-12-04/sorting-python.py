# Belajar Sorting data JSON di Python
# Request dari kak cayaaa
# Live Bayi Coding bareng Pasukan Dot
import json

# ===== 1. Data JSON (biasanya datang dari API atau file) =====
data_json = """
[
    {"nama": "cayaaa", "susu": 8, "umur": 19, "kota": "Bandung"},
    {"nama": "samudra", "susu": 3, "umur": 21, "kota": "Surabaya"},
    {"nama": "harada", "susu": 12, "umur": 17, "kota": "Jakarta"},
    {"nama": "yel", "susu": 5, "umur": 20, "kota": "Medan"},
    {"nama": "ceci", "susu": 8, "umur": 18, "kota": "Bali"}
]
"""

pasukan = json.loads(data_json) # ubah teks JSON jadi list of dict
print("=== DATA AWAL ===")
for p in pasukan:
    print(p["nama"], "-", p["susu"], "susu")


# ===== 2. Bubble Sort manual berdasarkan jumlah susu =====
def bubble_sort(data, kunci):
    hasil = data.copy()
    n = len(hasil)
    for putaran in range(n - 1):
        for i in range(n - 1 - putaran):
            if hasil[i][kunci] > hasil[i + 1][kunci]:
                hasil[i], hasil[i + 1] = hasil[i + 1], hasil[i]
        print(f"Putaran {putaran + 1}:", [p["nama"] for p in hasil])
    return hasil


print("\n=== BUBBLE SORT (susu paling sedikit dulu) ===")
urut_susu = bubble_sort(pasukan, "susu")

# ===== 3. Cara cepat pakai sorted() bawaan Python =====
print("\n=== TOP SUSU (terbanyak dulu) ===")
top_susu = sorted(pasukan, key=lambda p: p["susu"], reverse=True)
for nomor, p in enumerate(top_susu, start=1):
    print(f"{nomor}. {p['nama']} - {p['susu']} susu")

print("\n=== URUT NAMA A-Z ===")
print([p["nama"] for p in sorted(pasukan, key=lambda p: p["nama"])])

print("\n=== URUT UMUR TERMUDA ===")
for p in sorted(pasukan, key=lambda p: p["umur"]):
    print(f"{p['nama']} ({p['umur']} tahun, {p['kota']})")

# ===== 4. Susu sama banyak? Urutkan lagi pakai nama =====
print("\n=== SUSU TERBANYAK, KALAU SAMA URUT NAMA ===")
dua_kunci = sorted(pasukan, key=lambda p: (-p["susu"], p["nama"]))
print([p["nama"] for p in dua_kunci])

# ===== 5. Simpan hasil urutan ke file JSON =====
with open("top-susu.json", "w") as f:
    json.dump(top_susu, f, indent=4)

print("\n=== ISI FILE top-susu.json ===")
print(json.dumps(top_susu[:3], indent=4))
