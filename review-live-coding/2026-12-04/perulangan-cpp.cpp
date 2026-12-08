// Perulangan for dan while di C++
// Request dari kak ctrl-als

#include <iostream>
using namespace std;

int main() {
    // 1. for: dipakai kalau jumlah ulangnya sudah tahu
    // mirip "for i in range(1, 6)" di Python
    // (mulai; syarat; langkah)
    for (int i = 1; i <= 5; i++) {
        cout << "Glek susu ke-" << i << endl;
    }

    // 2. for loncat 2, mirip range(0, 10, 2)
    for (int i = 0; i < 10; i += 2) {
        cout << i << " ";
    }
    cout << endl;

    // 3. while: ulang SELAMA syaratnya benar
    // dipakai kalau jumlah ulangnya belum tentu
    int susu = 3;
    while (susu > 0) {
        cout << "Sisa susu: " << susu << endl;
        susu--;
    }
    cout << "Susu habis, waktunya bobo" << endl;

    // 4. contoh while: nabung sampai cukup
    int tabungan = 0;
    int hari = 0;
    while (tabungan < 50000) {
        tabungan += 15000;
        hari++;
    }
    cout << "Butuh " << hari << " hari, tabungan Rp" << tabungan << endl;

    return 0;
}
