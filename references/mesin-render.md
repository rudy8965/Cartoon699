# Mesin Render 3D Bawaan

Folder `engine/` berisi model 3D 12 pemeran utama dan figuran, 17 lokasi, properti, sistem gerak, kamera, lip sync, suara latar, dan perender. Semuanya jalan di terminal Claude, tanpa aplikasi lain, tanpa akun, tanpa biaya generator.

Kebutuhan: terminal, Python dengan numpy dan Pillow, ffmpeg, dan kompiler C (gcc, cc, atau clang; bila tidak ada, `pip install --break-system-packages ziglang`).

## Perintah
Salin folder skill ke folder kerja yang bisa ditulis bila perlu. Simpan `film.json` di folder kerja, bukan di folder skill.

```
python3 scripts/pasang_audio.py film.json FOLDER_AUDIO
python3 engine/render.py cek  film.json
python3 engine/render.py uji  film.json
python3 engine/render.py uji  film.json --scene 3
python3 engine/render.py film film.json --batas 200
```

- `cek` menampilkan waktu tiap scene, urutan shot, dan pemeriksaan gerak. Pesan `PERLU DIPERBAIKI` menyebut scene dan salahnya.
- `uji` membuat `hasil/uji.jpg`, dua gambar tiap shot. LIHAT gambarnya, perbaiki yang salah, ulangi.
- `film` merender 1080x1920 30 fps. Bila perintah hampir habis waktunya, ia berhenti rapi dan menulis `LANJUTKAN`; jalankan perintah yang sama lagi sampai muncul `SELESAI`. Potongan yang sudah jadi tidak diulang. `--batas` adalah detik maksimal per perintah; isi sekitar 80% dari batas waktu terminal.
- `--mutu sedang` (720x1280) kira-kira dua kali lebih cepat, `draf` untuk melihat gerak saja. Hasil akhir memakai `tinggi`. Bila terpaksa turun, sebutkan resolusinya. `--mutu 2k` (1440x2560) lebih tajam di HP, sekitar 1,8 kali lebih lama dari `tinggi`.
- Mengubah `film.json` di tengah render berarti mulai dari awal, jadi selesaikan `uji` dulu.

Perkiraan waktu di komputer 2 inti: sekitar 9 sampai 12 detik kerja untuk 1 detik video, jadi video 1 menit kira-kira 10 menit dan 2 menit kira-kira 20 menit. Mesin menulis perkiraan sisa yang sebenarnya.

Keluaran di folder `hasil/`: `judul.mp4`, `judul-laporan.json`, `judul-lembar.jpg`.

## Bentuk film.json
Contoh lengkap yang bisa dijalankan: `examples/film-contoh.json`.

```json
{
 "judul": "Surat Dari Dimas",
 "musik": "ceria",
 "kostum": {"Raka": "B", "Dimas": "B"},
 "scene": [
  {"lokasi": "SK2", "waktu": "siang",
   "tokoh": [{"nama": "Bu Euis", "pos": [-0.6, -0.2]}, {"nama": "Raka", "pos": [0.55, 0.2], "emosi": "gugup"}],
   "benda": [{"id": "surat", "jenis": "kertas", "di": "Bu Euis:kanan"}],
   "aksi": [{"t": "b4+1.2", "tokoh": "Bu Euis", "jenis": "beri", "ke": "Raka", "benda": "surat"}],
   "baris": [{"no": 4, "tokoh": "Bu Euis", "jenis": "dialog", "teks": "Raka, ini suratnya.", "emosi": "tegas"}]}
 ]
}
```

**Tingkat film:** `judul`, `musik` (ceria, hangat, tegang, misteri, tidak), `kostum` per tokoh (kode sesuai `character-bible.md`), `bersambung` (teks judul bagian berikutnya; tanpa ini kartu akhir bertuliskan TAMAT), `kanal` (nama kanal pengguna di kartu akhir), `subtitle` false, `judul_layar` false, `kartu_akhir` false, `efek` false, `tokoh_kustom`.

**Tingkat scene:** `lokasi`, `waktu` (pagi, siang, sore, senja, malam, subuh, kenangan), `tokoh`, `benda`, `aksi`, `baris`, `kamera`, `jeda_awal`, `jeda_akhir`, `durasi` (untuk scene tanpa dialog), `uap` ([x,y,z]), `figuran` (false mematikan murid dan warga latar di SK6, SK7, RM5 sampai RM8, GG5 sampai GG8 dan WR2).

**Letak.** `pos` adalah [x, z] dalam meter. x minus = kiri layar, plus = kanan. z plus = lebih dekat kamera, minus = ke belakang. Area bermain x -1,5 sampai 1,5 dan z -0,8 sampai 1,2. Jarak dua tokoh mengobrol 1,0 sampai 1,3. Lebar badan tokoh sekitar 0,75, jadi jangan lebih rapat dari 0,8. Di lorong, gang, dan jalan tokoh boleh datang dari z -8. `hadap`: nama tokoh, "kamera", atau derajat (0 ke kamera, 90 ke kanan layar).

**Tokoh:** `nama`, `pos`, `hadap`, `emosi`, `duduk` (true menggambar kursi; tambah `"kursi": false` bila duduk di sofa atau bangku yang sudah ada), `rebah`.

**Baris:** `no`, `tokoh`, `jenis` (dialog atau narasi), `teks`, `emosi`, `ke` (lawan bicara), `jeda` (detik setelah baris, bawaan 0,28), `tanpa_gestur`. Narasi menutup semua mulut. Teks tanpa tag suara.

**Waktu aksi dan kamera `t`:** angka detik dalam scene, atau `"b4"` awal baris 4, `"b4e"` akhir baris 4, boleh ditambah `+0.5` atau `-0.3`.

## Aksi

| jenis | isi |
|---|---|
| jalan, lari, mundur | `ke` [x,z]; `hadap` setelah sampai; `terus` true bila keluar gambar |
| hadap | `ke` tokoh, "kamera", atau derajat |
| lihat | `ke` tokoh, id benda, "kamera", [x,y,z], atau "bebas" |
| lompat | `kali`, `tinggi` |
| emosi | `nilai` |
| berdiri | bangun dari duduk |
| beri | `ke` tokoh, `benda` id |
| ambil | `benda` id |
| taruh | `benda` id, `di` [x,y,z] |
| gestur | tunjuk, tunjuk_kiri, buka_tangan, tekan, satu_tangan, dua_tangan, ke_dada, garuk, pikir, pinggang, lambai, tepuk_tangan, angkat_bahu, angguk, geleng, kaget, tertawa, marah, sedih, mohon, genggam, tepuk_dahi, bisik, acungkan, lihat_bawah, sorak, menyapu, mengaduk, makan, minum, rangkul, buang_muka; `kuat` 0,5 sampai 1,3 |

`tangan` "kiri" untuk aksi benda dengan tangan kiri. Berdirilah dekat (kurang dari 0,9 m) sebelum memberi, mengambil, atau menaruh.

**Emosi:** datar, santai, senang, bangga, sedih, haru, marah, kesal, kaget, gugup, takut, curiga, malas, pasrah, bingung, licik, malu, tegas, semangat, lembut, yakin, tidur. Kata lain yang mirip dikenali.

**Benda:** rantang, buku, rapor, kertas, surat, amplop, hp, sapu, ember, kotak, kado, kardus, piring, mangkuk, gelas, centong, tas, tas_seblak, payung, piala, bola, toa, bantal, kunci, uang, bunga, senter, bintang, kipas, pulpen. Pilihan: `di` ("Raka:kanan" atau [x,y,z]), `warna`, `teks` (buku, kertas, uang, kardus), `skala`, `putar`, `baling` (kipas).
Benda yang tidak ada di daftar: pakai yang paling mirip dengan `warna` dan `teks`, atau tambahkan bentuk baru di `engine/benda.py` bila penting untuk cerita.

## Kamera
Tanpa `kamera`, mesin menyutradarai sendiri. Bila diisi, tulis seluruh shot scene itu:
`{"t": "b4", "shot": "OTS", "target": "Raka", "dari": "Bu Euis", "gerak": "dolly_in"}`

- shot: LS, WS, MS, MCU, CU, ECU, OTS
- target: satu nama, daftar nama, atau id benda
- gerak: dolly_in, dolly_out, orbit, ikuti (tracking dan follow), pan_kiri, pan_kanan, tilt_atas, tilt_bawah, crane, diam
- `sudut` derajat dari depan (-45 sampai 45), `tinggi` derajat (minus = kamera rendah)

Ganti shot tiap 2 sampai 4 detik. Kamera diam paling banyak sepertiga.

## Lokasi
RM1 dapur, RM2 ruang tamu, RM3 kamar Raka, RM4 teras, SK1 lorong, SK2 kelas XII IPS 3, SK3 kelas IPA 2, SK4 kantor kepala sekolah, SK5 tangga, SK6 kelas IPA 2 ramai (sinar sore dari jendela, murid latar), SK7 lorong sekolah ramai (murid latar), GG1 gang, GG2 pos ronda, GG3 gang sempit, GG4 pinggir jalan, NT1 trotoar malam, NT2 jalan gereja malam, NT3 trotoar siang, WR1 kedai, XX2 bingkai awan khayalan. Versi ramai dengan cahaya halus: RM5 dapur, RM6 ruang tamu, RM7 kamar, RM8 teras, GG5 gang, GG6 pos ronda, GG7 gang sempit, GG8 pinggir jalan, WR2 warung.

Perabot: di RM1 meja makan ada di z -0,95, jadi tokoh berdiri di z -0,3 atau lebih. RM2 sofa: `"pos": [-0.5, -1.35], "duduk": true, "kursi": false`. GG2 bangku pos: `"pos": [-1.3, -1.9], "duduk": true, "kursi": false`. SK4 meja kantor di z -0,35, tokoh di z 0,4 atau lebih. Set berjarak dari garis kamera, jadi benda besar di depan z 1,5 akan menghalangi.

## Karakter milik pengguna
Isi dari kartu karakter (`templates/kartu-karakter.md`):

```json
"tokoh_kustom": {"Joko": {"dasar": "Dimas", "kulit": "#C98A50", "rambut": "raka", "cr": "#3A2418", "t": 1.02,
  "kostum": {"atas": "#2E7D5B", "bawah": "#2F3A5C", "celana": "panjang", "sepatu": "#EFEAE0"}}}
```

- `dasar`: tokoh database yang bentuknya paling mirip. Nilai null menghapus ciri dari dasar, contoh `"kacamata": null`.
- Badan: `t` tinggi (Raka 1,0), `gemuk`, `ramping`, `panjang` (wajah), `besar` (kepala).
- `rambut`: raka (berponi), dimas (kotak rata), abah (tebal melebar), darto (tipis rata), pakrt (botak depan), ujang (udeng), beni (topi rimba), lala (kuncir dua); `cr` warnanya. `hijab` warna (menggantikan rambut), `hijab2` warna tepinya, `kumis` warna, `kacamata` bulat atau tipis.
- Kostum: `atas`, `bawah`, `sepatu`, `lengan` (pendek, panjang), `celana` (pendek, panjang), `kerah`, `kancing`, `rok`, `sarung`, `rompi`, `celemek`, `peci`, `sandal`, `overall`, `tudung`, `panel`, `nama` 1, `jam`.
- Model dibangun dari ciri pada gambar, bukan menyalin gambarnya. Render satu wajah dengan `uji`, bandingkan dengan gambar pengguna, sesuaikan warna dan bentuk sampai mirip, dan sebutkan ciri yang tidak bisa ditiru.

## Yang dikerjakan mesin tanpa diminta
Langkah kaki tumit lalu telapak dan telapak terkunci di lantai, ayunan lengan, gerak pegas (melambat, sedikit lewat, mapan), napas, kedipan, mata lebih dulu lalu kepala, gestur pada kata yang ditekan, pendengar menoleh dan mengangguk terlambat sedikit, kain hijab, sarung, dan kuncir yang menyusul, mulut dari audio, subtitle, judul, kartu akhir, langkah kaki berbunyi tepat saat mendarat, suasana lokasi, musik yang turun saat ada suara, dan kenyaringan sekitar -14 LUFS.

## Batas yang perlu diketahui
- Model 3D dibangun ulang mendekati referensi; bukan berkas model asli dari pemilik kanal.
- Gaya gambarnya toon bergaris tinta. Tidak ada simulasi kain atau rambut helai demi helai.
- Mulut mengikuti kenyaringan dan ejaan teks, bukan pengenalan fonem.
- Tokoh tidak menaiki tangga atau kendaraan. Aksi di luar daftar harus dirangkai dari aksi yang ada atau diceritakan lewat reaksi dan suara.
- Teks audio tidak bisa didengar mesin. Yang diperiksa: jumlah, nama, nomor, durasi, hening, dan kewajaran kata per detik.

## Bila gagal
Sebut tahapnya (kompilasi, baca audio, render, gabung), kutip pesan pendeknya, coba perbaiki sendiri sekali atau dua kali, lalu laporkan. Tidak ada terminal sama sekali: katakan bahwa render langsung butuh fitur eksekusi kode aktif di Claude, berikan `film.json` supaya pekerjaan tidak hilang, dan jangan menyebut video sudah jadi.
