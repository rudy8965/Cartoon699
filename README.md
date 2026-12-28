# VRIZIURUS

Studio animasi 3D vertikal (1080x1920, atau 1440x2560 dengan `--mutu 2k`) dengan mesin render sendiri (Python + C). Satu naskah film dalam bentuk `film.json` ditambah voice over menjadi video MP4.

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

## Mode 2K

- `--mutu 2k` merender 1440x2560, 30 fps, misalnya `python3 engine/render.py film video/.../film.json --mutu 2k`. Bawaan tetap `tinggi` (1080x1920).
- Garis tinta, subtitle, judul, oklusi ambien dan buram latar ikut menyesuaikan ukuran. Hasil 1080 sama persis dengan sebelumnya.
- Waktu render sekitar 2,3 detik per frame per inti (1080: sekitar 1,3 detik), jadi sekitar 1,8 kali lebih lama.

## Lokasi luar sekolah ramai

Lokasi baru dengan cahaya halus (`lembut`, `ao`, `pantul`, dan `kilap_lantai` untuk lantai keramik), latar berlapis, benda yang bergerak, dan warga latar. Kodenya di `engine/lokasi_kampung.py`. Lokasi lama tidak berubah (dicek piksel per piksel).

- `RM5` dapur ramai: kompor dengan panci beruap, rak bumbu, kulkas, galon, rak piring, kalender, tudung saji, toples kerupuk, lampu gantung di atas meja makan. Meja makan di z -0,95 seperti `RM1`.
- `RM6` ruang tamu ramai: sofa merah (duduk di `[-0.5, -1.35]`), pigura keluarga, bufet dengan TV menyala, lemari pajangan, kipas angin berdiri yang menoleh, toples kue, karpet, kucing tidur.
- `RM7` kamar ramai: kasur, meja belajar dengan lampu belajar menyala, rak buku, gitar, poster, lemari, handuk di pintu, kipas berdiri.
- `RM8` teras ramai: tegel, kursi rotan dan teh, sangkar burung berayun, pot bunga, sandal, sepeda, motor, jemuran, rumah tetangga, bohlam teras.
- `GG5` gang ramai: rumah berderet, pot di tembok, motor, gerobak es, gapura RT, kabel listrik, jemuran, got dengan daun hanyut, pohon, kucing, warga mengobrol dan anak-anak.
- `GG6` pos ronda ramai: bale bambu (duduk di `[-1.3, -1.9]` dengan `"kursi": false`), meja kopi dengan termos, papan catur, radio, jadwal ronda, kentongan berayun, pohon pisang, sepeda biru. Malam: bohlam, pelita di meja dan petromaks dengan api yang berkedip.
- `GG7` gang sempit ramai: jemuran melintang, pot, ember, sepeda, got, lampu dinding.
- `GG8` pinggir jalan ramai: warung kecil dengan renteng kopi, gerobak bakso beruap, kursi plastik, motor, umbul-umbul, pohon, tiang dan kabel.
- `WR2` warung ramai: meja warung dengan toples kerupuk dan kompor beruap (meja di z -1,35 seperti `WR1`), rak barang penuh, kulkas minuman menyala, renteng sachet, bangku panjang, motor, dua bohlam.
- Cahaya: satu sumber hangat yang terlihat. Siang di dalam rumah dari jendela, malam dari lampu gantung atau bohlam, sehingga bayangan jatuh menjauhi lampu. Api lampu minyak berbentuk lidah api (pangkal biru, oranye, kuning, inti pucat) yang berkedip dan meliuk, dan terangnya ikut berkedip.
- Warga latar baru di `engine/figuran.py` (Bu Tini, Teh Ika, Bi Enok, Bu Imas, Pak Odang, Aki Jaja, Kang Dadan, Ucup, Neng Rara). Matikan per scene dengan `"figuran": false`.
