# Quality Control

## A. Sebelum render penuh
Jalankan `cek`, perbaiki sampai `"lulus": true`, lalu `uji` dan LIHAT lembar gambarnya:
1. Wajah pembicara terlihat, tidak tertutup tokoh lain atau perabot.
2. Tidak ada tokoh menembus meja, dinding, atau tokoh lain.
3. Kostum sama di semua scene kecuali cerita mengubahnya.
4. Ekspresi cocok dengan kalimat di subtitle gambar itu.
5. Benda ada di tangan yang benar dan tidak muncul tiba-tiba.
6. Ada langkah, lari, atau interaksi benda di film ini. Bila `perpindahan_jalan_lari` 0 dan tidak ada serah terima benda, tambahkan aksi.
7. Ukuran shot berganti; dua shot berurutan tidak sama persis.
Yang salah diperbaiki di `film.json`, lalu `uji --scene N` lagi. Jangan merender penuh sebelum lolos.

## B. Setelah render
Mesin menulis laporan. Arti tiap angka:

| Angka | Lulus bila |
|---|---|
| geser_kaki_saat_menapak_m | 0,002 atau kurang |
| mulut_bergerak_tanpa_suara_frame | 0 |
| tokoh_diam_lebih_2_detik | kosong |
| shot_kamera_diam_persen | 45 atau kurang |
| frame_beku_persen | 3 atau kurang |
| selisih_audio_video_detik | 0,1 atau kurang |
| baris_tanpa_audio | kosong |

Buka juga `judul-lembar.jpg` (24 gambar sepanjang film) sebelum menyerahkan. Gagal: perbaiki penyebabnya dan render ulang, atau serahkan dengan catatan yang jujur.

## C. Status yang boleh dipakai
- **ANIMASI 3D FINAL**: laporan berstatus FINAL dan `lulus` true.
- **PRATINJAU**: voice over belum lengkap atau mutu di bawah `tinggi`.
- **ANIMATIK**: gambar diam yang digeser. Tidak pernah disebut animasi 3D.

## Lampiran: prompt untuk generator luar
Periksa diam-diam, perbaiki yang gagal, baru kirim. Di akhir bagian cukup tulis "QC: lulus" atau sebutkan risiko yang tersisa.

1. Karakter: LOCK utuh, kostum benar.
2. Lokasi: LOCK utuh, gambar acuan disebut.
3. Gerak tubuh punya awal, utama, akhir.
4. Kaki menapak, ada bayangan kontak; WALK LOCK ada bila berpindah tempat.
5. Tidak ada pemicu foot sliding (kecepatan kamera sama dengan langkah).
6. Gerak tangan cocok dengan kata, tanpa jari terpisah.
7. Ekspresi cocok dengan dialog dan berubah bila kalimat panjang.
8. Mata punya sasaran dan kedip.
9. Mulut mengikuti voice over; waktunya dari audio.
10. Tokoh lain disebut mulutnya tertutup.
11. Tidak ada perubahan bentuk tubuh.
12. Tidak ada teleportasi; posisi awal = posisi akhir scene sebelumnya.
13. Kamera beralasan, satu gerak per klip.
14. Titik potong ke scene berikutnya jelas.

Uji cepat: apakah prompt ini masih masuk akal bila nama tokohnya diganti tokoh lain? Bila ya, aktingnya masih terlalu umum.

### Setelah klip luar jadi

| Gejala | Kemungkinan sebab | Perbaikan |
|---|---|---|
| Tokoh diam, hanya mulut bergerak | Prompt berisi keadaan, bukan ketukan | Tulis ulang dengan garis waktu, tambah gestur di kata kunci |
| Kaki meluncur | Kamera atau latar lebih cepat dari langkah | WALK LOCK, kurangi langkah, atau crop ke MS |
| Kaki melayang | Keyframe tanpa bayangan kontak | Perbaiki keyframe dulu |
| Wajah berubah | Klip terlalu panjang atau putaran kepala terlalu besar | Pendekkan, tolehan maksimal 45 derajat |
| Pose meloncat | Terlalu banyak aksi | Satu aksi utama per ketukan |
| Pendengar ikut bicara | LIP LOCK kurang jelas | Sebut nama yang diam, atau potret pembicara sendiri |
| Gerak seperti dalam air | Tidak ada tempo | Sebut detik tiap ketukan |
| Semua klip mirip | Satu keyframe dipakai berulang | Keyframe baru tiap scene |

Gagal pada wajah, rambut, kostum, atau kaki menapak: buat ulang, maksimal 3 kali, lalu sederhanakan shot.

## Kejujuran hasil
Laporkan angka yang benar-benar keluar dari mesin. Jangan menjanjikan hasil sempurna, setara film bioskop, atau 100% identik dengan referensi. Angka lulus berarti geraknya benar secara teknis, bukan bahwa ceritanya pasti lucu.
