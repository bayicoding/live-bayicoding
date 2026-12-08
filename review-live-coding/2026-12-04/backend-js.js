// Backend JavaScript pakai Node.js (tanpa install apa-apa)
// Request dari kak RexTROMZ

// 1. ambil modul http bawaan Node
const http = require("http");

// 2. data contoh: anggap ini database
const pasukan = [
  { nama: "ctrl-als", kampus: "UINMA" },
  { nama: "gatau", kampus: "ITPLN" },
  { nama: "Fii", kampus: "Unhar Medan" },
  { nama: "RexTROMZ", kampus: "Bayi Coding" },
];

// 3. bikin server: tiap ada request, fungsi ini jalan
const server = http.createServer((req, res) => {
  console.log(req.method, req.url);

  // route utama
  if (req.url === "/") {
    res.writeHead(200, { "Content-Type": "text/plain" });
    res.end("Halo Pasukan Dot! Ini backend bayi");
    return;
  }

  // route API: kirim data dalam bentuk JSON
  if (req.url === "/api/pasukan") {
    res.writeHead(200, { "Content-Type": "application/json" });
    res.end(JSON.stringify(pasukan));
    return;
  }

  // selain itu: halaman tidak ditemukan
  res.writeHead(404, { "Content-Type": "text/plain" });
  res.end("404, halaman tidak ada");
});

// 4. nyalakan server di port 4000
server.listen(4000, () => {
  console.log("Server jalan di http://localhost:4000");
});
