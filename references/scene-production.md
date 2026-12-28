# Scene Production

Panduan menyusun adegan untuk mesin render bawaan (`mesin-render.md`). Hasilnya satu berkas `film.json`, lalu MP4.

## Animatik dan animasi 3D
| | Animatik | Animasi 3D |
|---|---|---|
| Sumber | Gambar diam | Model 3D dengan rangka |
| Gerak | Zoom, pan, ganti gambar | Kaki melangkah, tangan, badan, kepala, mata, alis, dan mulut bergerak |
| Suara | Ditempel di atas gambar | Menggerakkan mulut dan tekanan gestur |
| Tokoh lain | Diam | Menoleh, berkedip, bereaksi |
| Kamera | Menggeser gambar | Berpindah di ruang, ada paralaks dan fokus |

Video dari potongan gambar tidak boleh disebut animasi 3D. Mesin bawaan menghasilkan kolom kanan. Bila mesin tidak bisa jalan, jangan mengganti dengan animatik diam-diam: sebut tahap yang gagal.

## 15 langkah otomatis
Setelah voice over lengkap, kerjakan berurutan tanpa meminta persetujuan:
1. baca naskah dan pembagian scene, 2. tokoh dan kostum, 3. lokasi, 4. waktu dan letak tokoh, 5. pasang audio (`pasang_audio.py`), 6. aksi fisik, 7. kamera, 8. `cek` lalu `uji` dan lihat lembar gambarnya, 9. render tiap potongan, 10. gabung, 11. voice over, 12. sinkron mulut, 13. musik dan efek, 14. pemeriksaan mutu, 15. MP4 dan laporan.
Langkah 9 sampai 14 dikerjakan satu perintah `film`.

## Menulis scene yang hidup
- **Satu aksi nyata per scene, paling sedikit.** Datang, pergi, memberi benda, mengambil, menunjuk, duduk, lompat. Tokoh yang hanya berdiri mengobrol sepanjang film adalah kegagalan.
- **Masuk dari kejauhan atau samping**, bukan muncul. Posisi awal boleh di luar gambar.
- **Aksi ditempel ke kata.** Pakai waktu `b07+0.4`, bukan detik kira-kira, supaya tetap pas saat audio berubah.
- **Emosi berganti di tengah.** Isi `emosi` di tiap baris; di antara baris pakai aksi `emosi`.
- **Pendengar bereaksi.** Mesin sudah menolehkan dan menganggukkan mereka. Tambahkan reaksi khas di momen penting: kaget, garuk, buang_muka, tepuk_dahi.
- **Jangan isi gestur setiap kalimat.** Mesin memilih gestur dari tekanan suara. Tulis gestur sendiri hanya untuk momen yang ceritanya butuh itu.
- **Benda punya jalan cerita.** Benda di tangan harus datang dari suatu tempat: sudah dipegang sejak awal scene, diambil, atau diberi.
- **Lanjutan antar scene.** Benda, kostum, dan emosi akhir scene sebelumnya terbawa.
- Panjang scene 5 sampai 20 detik. Film 1 menit sekitar 5 sampai 8 scene, 2 menit 9 sampai 14.

## Kamera
Kosongkan `kamera` untuk scene percakapan: mesin berganti sudut sendiri tiap 2 sampai 4 detik (wide, medium, close-up, over-shoulder, reaksi, ikut jalan). Isi sendiri di scene pembuka, momen lucu, dan puncak cerita; panduan pilihannya di `cinematic-camera.md`.
