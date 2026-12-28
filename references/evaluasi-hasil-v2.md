# Evaluasi Video Hasil v2

Video uji: "Pesan Nyasar ke Bu Euis", 76,3 detik, 26 scene, 478 x 850, 30 fps. Dianalisis Desember 2026. Dibaca bila pengguna bertanya kenapa hasil lama kaku, atau sebelum memilih jalur produksi.

## Penyebab utama
Tokohnya bukan animasi 3D, melainkan potongan satu gambar diam yang digeser dan diperbesar, dengan mata dan mulut tempelan. Pencocokan titik gambar menunjukkan Raka berasal dari `raka-seragam-badan.jpg` dan Bu Euis dari `bu-euis-lorong.jpg`, dalam pose yang sama di semua scene yang diuji. Prompt gerak sebaik apa pun tidak menolong bila tahap generatornya dilewati.

## Kekurangan dan solusi

| Aspek | Yang terlihat | Scene | Solusi | Panduan |
|---|---|---|---|---|
| Tubuh | Lengan Raka membuka dalam pose yang sama dari awal sampai akhir | 3, 7, 10, 14, 17, 21, 22 | Keyframe baru tiap scene, pose sesuai aksi | `body-mechanics.md` |
| Kaki | Tidak ada satu pun langkah selama 76 detik | Semua | Minimal satu perpindahan tempat per menit bila cerita mengizinkan | `natural-walking.md` |
| Pijakan | Kaki menggantung, tanpa bayangan kontak | 5, 8, 12, 18, 22 | Telapak di garis lantai, bayangan kontak gelap di bawah sol | `natural-walking.md` |
| Masuk frame | Dimas meluncur masuk tanpa melangkah | 9 | Dua langkah masuk, berhenti, baru bicara | `natural-walking.md` |
| Tangan | Tidak menunjuk, memegang, atau memberi | Semua | Satu gestur bermakna per kalimat | `character-acting.md` |
| Kepala | Bentuk kepala kaku, tidak menoleh ke lawan bicara | 5, 8, 18, 22 | Menoleh 20 sampai 45 derajat, mata lebih dulu | `character-interaction.md` |
| Mata | Raka memakai mata kaget (lingkaran putih) terus menerus, padahal normalnya oval hitam | 3 sampai 26 | Mata putih hanya untuk kaget, paling lama 1 detik | `facial-animation.md` |
| Ekspresi | Alis Bu Euis tetap turun saat bercerita sedih | 16 | Ekspresi berganti di tengah kalimat | `facial-animation.md` |
| Mulut | Mulut bergerak dan menutup saat narasi (sudah benar), tetapi kecil dan tidak diikuti rahang, pipi, kepala | 7, 13, 16 | Audio sebagai sumber, viseme, rahang ikut turun | `lip-sync.md` |
| Interaksi | Dimas menghadap ke luar, membelakangi lawan bicara | 25 | Peta arah pandang per scene | `character-interaction.md` |
| Objek | Rantang muncul, melayang di depan badan, bertambah tanpa ada yang menaruh | 5, 6, 8, 14 | Benda selalu datang lewat tangan tokoh dan punya bobot | `body-mechanics.md` |
| Lingkungan | Latar digambar ulang datar, tidak memakai gambar acuan; tidak ada yang bergerak | Semua | Keyframe dari `assets/lokasi/`, 1 sampai 2 gerak lingkungan | `environment-bible.md` |
| Kamera | Hampir semua zoom masuk atau keluar pelan pada gambar datar | Semua | Variasi ukuran dan gerak bermotif | `cinematic-camera.md` |
| Teks | Judul menimpa subtitle; warna subtitle tidak sesuai standar | 1, 4, 7 | Judul di sepertiga atas; pakai tabel warna | `visual-style-bible.md` |

## Yang sudah bagus dan dipertahankan
Wajah, rambut, dan kostum dikenali sama di semua scene; cerita punya kail dan belokan yang jelas; mulut tertutup saat narasi; potongan rata-rata 2,9 detik; kenyaringan sekitar -14,6 LUFS.
