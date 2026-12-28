# Lip Sync

Voice over adalah sumber utama. Gambar mengikuti suara, tidak pernah sebaliknya.

## Cara kerja di mesin bawaan
`engine/render.py` memanggil `scripts/lipsync.py` untuk tiap baris dialog: rentang bersuara dari kenyaringan, urutan viseme dari ejaan teks, lalu bukaan mulut dikalikan kenyaringan per frame. Rahang, anggukan kepala, dan gestur memakai sumber yang sama. Hanya pemilik baris yang mulutnya bergerak; narasi menutup semua mulut.

Yang harus benar dari pihakmu: teks baris sama dengan yang diucapkan di audio, `jenis` benar (dialog atau narasi), dan tokohnya benar. Bila teks dan rekaman berbeda, ubah teks mengikuti rekaman.

Melihat panduan satu baris: `python3 scripts/lipsync.py 07_DIMAS.wav "Tuh, udah gue bongkar semua."` Waktunya perkiraan dari kenyaringan dan ejaan, bukan pengenalan fonem.

Pengguna yang memilih generator luar: unggah audio baris itu bersama keyframe, atau tulis rentang mulut aktif di prompt.

## Peta viseme (untuk mulut kecil desain ini)

| Bunyi | Bentuk mulut | Rahang |
|---|---|---|
| A | Oval tinggi, lidah terlihat | Turun paling jauh |
| I | Garis lebar, sedikit terbuka | Sedikit |
| E | Oval lebar sedang | Sedang |
| U | Bulat kecil maju | Sedikit |
| O | Bulat sedang | Sedang |
| M, B, P | TERTUTUP rapat, minimal 2 frame | Naik |
| F, V | Bibir bawah menyentuh gigi atas, celah tipis | Sedikit |
| Lainnya | Celah kecil, transisi | Ikut vokal berikutnya |
| Diam | Garis ekspresi scene | Istirahat |

Cukup kejar vokal yang ditekan serta semua M, B, P. Bentuk yang berganti tiap frame justru terlihat gemetar; tahan tiap bentuk minimal 2 frame.

## Aturan
- Mulut boleh mulai 1 sampai 2 frame sebelum suara, tidak pernah terlambat.
- Mulut menutup di setiap jeda lebih dari 0,2 detik.
- Hanya pemilik suara yang bergerak mulutnya. Tulis nama yang mulutnya tertutup.
- Narasi: semua mulut tertutup.
- Kepala mengangguk kecil di kata yang ditekan supaya mulut tidak terasa ditempel.

## Blok LIP LOCK (hanya untuk generator luar)
> LIP LOCK (speaking): only [NAME] speaks; mouth follows the supplied voice track, opens on stressed vowels, closes fully on M, B and P and in every pause; jaw and head move with the stress. [OTHER NAMES] keep their mouths closed and react silently.
> LIP LOCK (silent): nobody speaks; all mouths stay closed for the whole clip.
