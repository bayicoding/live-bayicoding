// Belajar Array di C++
// Request dari kak Z
#include <iostream>
using namespace std;

int main() {
    // array = satu wadah berisi banyak data sejenis
    string nama[5] = {"Z", "Haryanti", "ikaa", "L", "Arif"};
    int nilai[5] = {85, 92, 78, 88, 95};

    // index array dimulai dari 0, bukan 1
    cout << "Penonton pertama: " << nama[0] << endl;
    cout << "Penonton terakhir: " << nama[4] << endl;

    // mengubah isi array lewat index
    nilai[2] = 80;

    // menampilkan semua isi array pakai perulangan
    cout << "\n=== Daftar Nilai Pasukan Dot ===" << endl;
    int total = 0;
    int tertinggi = 0;
    for (int i = 0; i < 5; i++) {
        cout << i << ". " << nama[i] << " : " << nilai[i] << endl;
        total += nilai[i];
        if (nilai[i] > nilai[tertinggi]) {
            tertinggi = i;
        }
    }

    cout << "\nTotal nilai: " << total << endl;
    cout << "Rata-rata: " << total / 5.0 << endl;
    cout << "Juara: " << nama[tertinggi] << " (" << nilai[tertinggi] << ")" << endl;
    return 0;
}
