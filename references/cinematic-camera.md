# Cinematic Camera

> Prinsipnya berlaku untuk semua produksi. Di mesin bawaan, wujudkan lewat aksi, emosi, dan kamera di `film.json` (`mesin-render.md`). Blok LOCK dan PROMPT berbahasa Inggris hanya untuk generator luar.

Angka dihitung dari 442 potongan unik (video 6 dikecualikan karena sama dengan paruh kedua video 10).

## Pemakaian ukuran gambar

| Ukuran | Porsi | Fungsi di referensi |
|---|---|---|
| WS dan LS (lebar) | 21% | Memperkenalkan lokasi, memperlihatkan reaksi kelompok, menutup cerita |
| MS (setengah badan) | 38% | Percakapan, berjalan, dua orang bereaksi |
| MCU (dada ke atas) | 23% | Kalimat penting, reaksi, punchline |
| CU (wajah) | 7% | Rahasia, kebohongan, pengakuan |
| ECU dan insert | 11% | Bukti: kertas, uang, HP, jempol, tangan |

## Durasi potongan
Rata-rata 2,9 detik, median 2,7 detik. Delapan dari sepuluh potongan berada di antara 1,4 dan 4,4 detik. Kira-kira 20 sampai 21 potongan per menit.

## Gerak kamera
- 59% nyaris statis.
- 36% maju atau zoom masuk halus, umumnya hanya beberapa persen sampai belasan persen. Ini gerak khas referensi.
- 4% mundur atau zoom keluar, dipakai untuk membuka informasi.
- Sisanya terlalu cepat untuk diukur. Guncangan tangan, putaran orbit, dan dolly zoom tidak ditemukan.
- Kamera menyapu dari benda ke orang dipakai jarang untuk membuka kejutan (V1 sc 3, V10 sc 17, V10 sc 63).

## Target v3
Angka di atas menggambarkan referensi. Untuk karya baru, kamera dibuat lebih hidup:
- Shot statis paling banyak 45%, dan tidak lebih dari dua berturut-turut.
- Tiap gerak punya alasan: mengikuti tokoh, mendekati emosi, atau membuka informasi. Tanpa alasan, statis lebih baik daripada zoom otomatis.
- Bila tokoh bergerak besar, kamera tenang. Bila tokoh diam, kamera boleh bergerak.

| Shot atau gerak | Kapan | Frasa prompt |
|---|---|---|
| Establishing | Lokasi baru, 2 sampai 3 detik | `wide establishing shot, gentle crane down` |
| Wide | Aksi kaki, kelompok | `full-body wide shot, feet and floor visible` |
| Medium | Percakapan | `eye-level medium shot` |
| Close-up | Emosi, kebohongan | `close-up, shallow depth of field` |
| Reaction | Sesudah kata kunci, 1 sampai 1,5 detik | `reaction close-up, holds on the face` |
| Over-the-shoulder | Tanya jawab | `over-the-shoulder from behind [NAME]` |
| Tracking | Berjalan | `smooth side tracking at walking speed` |
| Dolly in | Sadar, tersentuh | `slow dolly in` |
| Dolly out | Kesepian, rahasia terbuka | `slow dolly out revealing ...` |
| Pan | Dari benda ke orang | `slow pan right to ...` |
| Tilt | Dari kaki ke wajah | `gentle tilt up from ... to ...` |

Satu klip satu gerak kamera. Mulai dan berhentinya lunak.

## Sudut
- Setinggi mata karakter: bawaan.
- Rendah: orang yang sedang berkuasa (Abah bersumpah, Bu Euis, Kak Sari menagih).
- Tinggi atau tegak lurus dari atas: benda di meja, got, orang di kasur, kelompok kecil di gang.
- Lewat bahu (OTS): interogasi dan pelayanan.
- POV: layar HP, menunduk ke aspal, membuka pintu.
- Dari balik kaca: mengintip kelas.

## Komposisi 9:16
- Satu orang: wajah di sepertiga atas, badan mengisi tengah.
- Dua orang: berdampingan, kepala hampir sama tinggi; yang bicara lebih dekat ke tengah.
- Kelompok: baris depan dua atau tiga orang, sisanya terlihat kepala di celah.
- Sisakan pita kosong di 64 sampai 76% tinggi layar untuk subtitle. Jangan menaruh wajah atau benda bukti di sana.
- Jaga garis 180 derajat dalam satu percakapan. Posisi kiri dan kanan tokoh tetap sampai ada WS baru.

## Pola potongan yang berulang
1. **Bukti dulu:** ECU benda -> WS siapa saja yang ada -> MCU reaksi.
2. **Tanya jawab:** MS berdua -> MCU penanya -> MCU penjawab -> MS diam.
3. **Daftar:** setiap butir satu insert pendek.
4. **Terbongkar:** WS penghalang -> penghalang dibuka -> ECU rahasia -> deretan MCU kaget -> WS semua mematung.
5. **Punchline:** narasi selesai, MCU wajah datar ditahan satu sampai dua detik tanpa dialog.

## Potongan dan transisi
Potong saat bergerak (kepala mulai menoleh di klip A, selesai di klip B). Pola aman: WS -> MS -> CU -> reaksi. Transisi bawaan tetap potong langsung. Match cut atau suara mendahului gambar 0,3 detik boleh untuk pindah lokasi. Hindari wipe dan efek hias.
