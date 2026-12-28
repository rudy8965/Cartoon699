# VRIZIURUS

Studio animasi 3D vertikal (1080x1920) dengan mesin render sendiri (Python + C). Satu naskah film dalam bentuk `film.json` ditambah voice over menjadi video MP4.

## Isi repo

- `SKILL.md`: panduan kerja skill VRIZIURUS (urutan produksi dan aturan).
- `engine/`: mesin render (`render.py`, `tokoh.py`, `lokasi.py`, `gerak.py`, `benda.py`, `suara.py`, `raster.c`, font).
- `scripts/`: alat bantu (cek produksi, lip sync, pasang audio).
- `references/`, `templates/`, `examples/`, `storyboards/`: pedoman tokoh, lokasi, kamera, cahaya, suara, contoh naskah dan storyboard.
- `assets/`: gambar acuan tokoh, lokasi dan storyboard.
- `video/terkunci-di-kelas-ipa-dua/`: video pertama, "Terkunci di Kelas IPA Dua".
  - `naskah-terkunci-di-kelas-ipa.md`, `naskah-baris.txt`: naskah.
  - `audio/`: voice over per baris (ElevenLabs).
  - `film.json`: naskah film untuk mesin render.
  - `hasil/`: video versi ringan (MP4, 42 MB), sampul, lembar gambar dan laporan pemeriksaan.

Video versi penuh (179 MB) tidak disimpan di sini karena GitHub menolak berkas di atas 100 MB.

## Cara pakai mesin render

Butuh Python 3, Pillow, NumPy, compiler C dan ffmpeg.

```
python3 engine/render.py cek  video/terkunci-di-kelas-ipa-dua/film.json
python3 engine/render.py uji  video/terkunci-di-kelas-ipa-dua/film.json --scene 2
python3 engine/render.py film video/terkunci-di-kelas-ipa-dua/film.json --batas 200
```

- `cek`: memeriksa naskah film, audio, tokoh dan lokasi.
- `uji`: membuat lembar gambar cepat untuk diperiksa.
- `film`: render penuh. Ulangi perintah yang sama sampai muncul SELESAI.

## Benda dan efek suara tambahan

- Benda `sepatu`: sepatu bola merah dengan sol berpul. Pilihan `"mangap": true` membuat sol depannya terbuka.
- Benda `sampah`: tumpukan kecil sampah di lantai (bola kertas, bungkus jajan, gelas plastik, sobekan kertas), bentuknya acak tetapi tetap sama di setiap render. Pilihan `"isi"` mengatur jumlahnya.
- Efek suara per adegan lewat kunci `suara` di tiap scene, misalnya `"suara": [{"t": "b9+1.0", "jenis": "gedor"}]`. Pilihan jenis: `kunci`, `tutup_pintu`, `pintu`, `gedor`, `toa`, `sapu`, `tulis`, `kertas`, `kursi`, `ketuk`, `langkah`, `pop`, `desir`. `kuat` (bawaan 1) mengatur kerasnya. Semua efek dibuat dengan sintesis sendiri, tanpa suara derak api.

## Lokasi sekolah ramai dan cahaya

- `SK6` kelas IPA 2 ramai: meja murid berderet di kiri dan kanan, tas, buku, botol, lemari alat IPA, tabel periodik, poster, mading, bendera kecil, rak tas, tanaman, dua kipas. Sinar sore masuk dari tiga jendela kiri.
- `SK7` lorong sekolah ramai: pintu kelas, papan nama, jendela, mading, poster, APAR, wastafel, bangku, tempat sampah tiga warna, tanaman gantung, taman dengan pohon dan bendera. Sinar sore dari sisi taman membuat bayangan tiang di lantai.
- Letak tokoh sama dengan lokasi lama: area bermain x -1,5 sampai 1,5 dan z -0,8 sampai 1,2, jadi `SK3` bisa diganti `SK6` dan `SK1` diganti `SK7`. Lokasi lama (`SK1` sampai `SK5`) tidak berubah.
- Cahaya: satu sumber hangat yang jelas, bayangan lebih tegas, dan latar shot dekat lebih buram. Diatur per lokasi dan waktu (pagi, siang, sore, senja) di `engine/lokasi_ramai.py`.
- Cahaya halus (meniru hasil Blender, hanya di `SK6` dan `SK7`): tepi bayangan lembut sesuai jarak benda, sudut dan kaki yang menempel lantai sedikit lebih gelap, cahaya pantul hangat di sisi tokoh yang gelap, dan ubin memantulkan kaki serta benda di dekatnya. Diatur di `cahaya_ramai` (`lembut`, `ao`, `pantul`, `kilap_lantai`); nilai 0 memakai bayangan lama. Render sekitar 1,5 detik per frame 1080x1920 di 4 inti (sebelumnya 0,7). Lokasi lain tidak berubah.
- Latar bergerak tiap frame: gorden, daun tanaman, kertas mading, bendera, pohon, kipas.
- Murid latar (`engine/figuran.py`): 7 murid baru (Bayu, Rina, Fajar, Eko, Putri, Sinta, Dodi) yang berdiri, mengobrol atau duduk, dengan napas, kepala menoleh, kedip dan mulut bergerak. Matikan per scene dengan `"figuran": false`, misalnya untuk adegan sekolah yang sudah sepi.
