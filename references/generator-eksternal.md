# Generator Eksternal (opsional)

Buka HANYA bila pengguna sendiri meminta prompt atau ingin memakai generator video lain. Produksi normal memakai mesin bawaan di `mesin-render.md`, dan jalur ini tidak pernah ditawarkan sebagai pengganti render. Satu scene = satu klip = satu keyframe baru.

## Langkah
1. Buat KEYFRAME per scene di generator gambar yang menerima gambar acuan, dengan acuan dari `assets/karakter/` dan `assets/lokasi/`.
2. Periksa keyframe: wajah, kostum, telapak di lantai, bayangan kontak, pose sudah condong ke aksi. Keyframe berpose diam menghasilkan video diam.
3. Animasikan dengan PROMPT VIDEO.
4. Lip sync sesuai `lip-sync.md`.
5. Pilih klip terbaik, potong, gabung.

Platform: pakai yang disebut pengguna. Bila tidak disebut, anggap klip 5 sampai 8 detik, tanpa audio, satu gambar awal. Jangan menahan pekerjaan karena ini.

## Membagi scene
- Satu klip satu aksi utama dan satu pembicara, 2 sampai 8 detik. Rata-rata potongan referensi 2,9 detik, jadi satu klip panjang boleh dipotong di tengah dengan ganti ukuran gambar.
- Bila scene lebih panjang dari batas platform, pecah di jeda bicara atau saat tokoh mulai menoleh. Frame terakhir klip pertama menjadi keyframe klip berikutnya.

## Kolom wajib

```
1. SCENE:
2. DURASI:
3. LOKASI:
4. KARAKTER:
5. POSISI KARAKTER:
6. CHARACTER ACTING:
7. GERAKAN TUBUH:
8. GERAKAN KAKI:
9. EKSPRESI WAJAH:
10. LIP SYNC:
11. GERAKAN TANGAN:
12. INTERAKSI KARAKTER:
13. SECONDARY ANIMATION:
14. CAMERA MOVEMENT:
15. LIGHTING:
16. BACKGROUND:
17. SOUND EFFECTS:
18. TRANSISI:
19. MOTION CONTINUITY:
20. NEGATIVE MOTION:
DIALOG:
FILE VOICE OVER:
GAMBAR ACUAN:
GARIS WAKTU:

PROMPT KEYFRAME:
PROMPT VIDEO:
```

Kolom 6 sampai 13 ditulis singkat dalam bahasa Indonesia. GARIS WAKTU memakai detik, jumlah ketukan sesuai `professional-animation.md`. Kolom yang tidak relevan diisi "Tidak ada" beserta alasannya, misalnya "8. GERAKAN KAKI: di luar frame (MCU)".

## Rumus prompt
**PROMPT KEYFRAME** (menjaga desain): STYLE LOCK + LOCK-BODY + LOCK tiap tokoh yang tampil dan satu KOSTUM + LOCK lokasi + blok cahaya + pose awal yang sudah condong ke aksi + ukuran gambar + `soles flat on the floor with small dark contact shadows` + `empty band in the lower third for subtitles` + NEGATIVE.

**PROMPT VIDEO** (menjaga gerak): `Animate this exact frame. Keep every character's face, hair, outfit, colours, height and the room unchanged.` + MOTION LOCK + garis waktu + FACE LOCK + LIP LOCK + INTERACTION LOCK bila berdua atau lebih + WALK LOCK bila berpindah + kamera + NEGATIVE MOTION.

Blok LOCK disalin utuh karena tiap prompt ditempel terpisah. Bila platform membatasi panjang prompt, pertahankan urutan ini: kalimat pembuka, garis waktu, LIP LOCK, WALK LOCK, kamera, lalu sisanya diringkas. Desain sudah dijaga keyframe, jadi LOCK tokoh tidak perlu diulang di PROMPT VIDEO.

## Contoh terisi (8 detik)

```
1. SCENE: 04
2. DURASI: 8,0 detik (00:14.0 sampai 00:22.0)
3. LOKASI: Lorong lantai 2 sekolah (SK1)
4. KARAKTER: Raka (kostum B), Dimas (kostum B)
5. POSISI KARAKTER: Raka kiri diam di depan pintu kelas; Dimas datang dari kanan, berhenti selangkah dari Raka
6. CHARACTER ACTING: Dimas ingin Raka ikut idenya dan menyembunyikan bahwa ia sudah telanjur bilang ke semua orang; Raka ingin pergi
7. GERAKAN TUBUH: Dimas condong ke depan saat bicara, mundur sedikit setelah selesai; Raka bernapas pelan, bahu turun di akhir
8. GERAKAN KAKI: Dimas dua langkah, tumit lalu telapak, langkah kedua lebih pendek, lalu mapan; Raka memindahkan berat ke kaki kiri
9. EKSPRESI WAJAH: Dimas alis naik lalu ujung dalam naik (gugup); Raka datar, setengah merem, lalu melirik
10. LIP SYNC: Dimas mulut aktif 2,0 sampai 5,2 detik mengikuti 08_DIMAS.wav; mulut Raka tertutup
11. GERAKAN TANGAN: Kepalan kanan Dimas menunjuk ke kelas di kata "pendaftarannya", lalu menggosok tengkuk
12. INTERAKSI KARAKTER: Raka menoleh ke Dimas sejak langkah pertama; reaksinya 0,3 detik setelah kata terakhir
13. SECONDARY ANIMATION: Daun di luar pagar bergerak pelan; dua siswa kabur di latar bergeser
14. CAMERA MOVEMENT: WS mengikuti langkah Dimas, lalu dolly in pelan ke MS berdua
15. LIGHTING: L4, siang dari sisi terbuka
16. BACKGROUND: Dinding krem hijau, papan XII IPS 3 di atas pintu, pagar hijau di kanan
17. SOUND EFFECTS: Dua langkah sepatu, gumam siswa
18. TRANSISI: Potong langsung saat Raka mulai menoleh ke pintu
19. MOTION CONTINUITY: Dari SC 03 Raka kiri menghadap kanan, tangan kosong. Akhir: Dimas tangan kanan di tengkuk, Raka menoleh ke kiri
20. NEGATIVE MOTION: Kaki meluncur, Raka ikut bicara, Dimas muncul tiba-tiba
DIALOG: [08] DIMAS: Ka, jangan marah ya. Gue udah isi pendaftarannya. Pake nama lo.
FILE VOICE OVER: 08_DIMAS.wav (3,2 detik)
GAMBAR ACUAN: raka-seragam-badan.jpg, dimas-seragam.jpg, SK1-lorong.jpg
GARIS WAKTU:
0,0-1,6: Dimas melangkah masuk dua langkah, berhenti; mata Raka lalu kepalanya menoleh
1,6-3,6: Dimas condong dan mulai bicara, tangan terbuka
3,6-5,2: kepalan kanan menunjuk ke kelas, alis mulai gugup
5,2-8,0: tangan ke tengkuk; Raka berkedip lambat, bahu turun, menoleh ke pintu

PROMPT KEYFRAME:
(STYLE LOCK, LOCK-BODY, LOCK-RAKA + KOSTUM B, LOCK-DIMAS + KOSTUM B, LOCK-SK1, L4, NEGATIVE disalin utuh) Raka stands on the left by the brown classroom door, weight on his right foot, head just starting to turn. Dimas is at the right edge in mid-step, front heel touching the floor, body leaning forward, looking at Raka. Full-body wide shot, soles on the floor with small dark contact shadows, empty band in the lower third for subtitles, vertical 9:16.

PROMPT VIDEO:
Animate this exact frame. Keep every character's face, hair, outfit, colours, height and the corridor unchanged. (MOTION LOCK disalin utuh)
0.0-1.6s: Dimas takes two short weighty steps in from the right, heel then flat, the second step shorter, and settles; Raka's eyes shift to him first, then his head turns.
1.6-3.6s: Dimas leans in and starts talking with an open fist at belly height; Raka blinks once and keeps looking at him.
3.6-5.2s: Dimas swings his right fist in an arc to point at the classroom, holds briefly, his inner eyebrows rise nervously.
5.2-8.0s: Dimas stops talking, lowers the arm and rubs the back of his neck; a beat later Raka blinks slowly, his shoulders sink and his head turns toward the door. Hold.
(FACE LOCK, INTERACTION LOCK, WALK LOCK disalin utuh) LIP LOCK: only Dimas speaks; mouth follows the supplied voice track, opens on stressed vowels, closes fully on M, B and P and in every pause; jaw and head move with the stress. Raka keeps his mouth closed and reacts silently.
Camera: wide shot tracks Dimas's steps at the same speed, then a slow dolly in to a medium two-shot, easing to a stop. (NEGATIVE MOTION disalin utuh)
```

Tulisan "(... disalin utuh)" hanya untuk menghemat ruang di contoh ini. Saat memberi prompt kepada pengguna, isi blok benar-benar dituliskan.

## Penggabungan (sertakan di akhir paket)
1. Susun voice over di timeline sesuai nomor baris, klip mengikuti audio.
2. Potongan langsung, usahakan saat ada gerak. Tahan reaksi 1 sampai 2 detik.
3. Subtitle satu sampai empat kata kapital di 70% tinggi, warna per tokoh dari `visual-style-bible.md`. Judul di sepertiga atas.
4. Langkah kaki, gesekan benda, dan suasana lokasi ditambahkan supaya gerak terasa berbobot. Target -14 LUFS.
5. Kartu akhir 3 detik dengan identitas kanal pengguna.
6. Ekspor 1080 x 1920, 30 fps. Bila klip 24 fps, samakan seluruh proyek; jangan mencampur.
