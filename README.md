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

## Catatan

`film.json` video pertama memakai dua benda (`sepatu`, `sampah`) dan efek suara per adegan yang ditambahkan di salinan kerja mesin saat render, dan salinan itu tidak tersimpan. Mesin di repo ini masih versi asli skill, jadi `cek` akan menandai dua benda itu sampai keduanya ditambahkan ke `engine/benda.py`.
