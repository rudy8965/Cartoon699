# Audio Bible

Yang diukur: teks dan pembicara dari subtitle, tempo, kenyaringan, serta nada dasar suara. Yang tidak dapat dipastikan: judul musik, instrumen, dan jenis efek suara tertentu. Bagian itu ditandai T/D (tidak dapat dipastikan).

## Hasil ukur
- Kenyaringan keempat video yang diuji (1, 5, 8, 10): -14 LUFS, rentang dinamis sempit 3,4 sampai 4,6 LU.
- Hampir tidak ada hening total: bagian di bawah -50 dB hanya 0,1 sampai 1,2%. Artinya ada lapisan latar (suasana, musik, atau keduanya) sepanjang video. Isi lapisannya T/D.
- Tempo keseluruhan 107 sampai 125 kata per menit video, termasuk jeda.
- Porsi kata: narasi 58%, dialog 42%.
- Rata-rata panjang teks sekali tampil: satu sampai empat kata.

## Karakter suara

Nada dasar (F0) dihitung dari potongan bicara yang masih bercampur latar, jadi hanya patokan kasar. Kata per detik dihitung selama teks tampil.

| Tokoh | F0 median | Kata per detik | Arah akting | Saran suara Gemini (bukan suara asli) |
|---|---|---|---|---|
| Narasi Raka | 126 Hz | 2,4 | Santai, dekat ke telinga, curhat datar, punchline diturunkan | Zubenelgenubi |
| Raka dialog | 168 Hz | 2,3 | Lebih tinggi dan hidup daripada narasi | Zubenelgenubi |
| Dimas | 195 Hz | 3,2 | Cepat, heboh, naik di ujung | Fenrir |
| Kak Sari | 219 Hz | 2,7 | Datar, rapi, dingin lucu | Kore |
| Abah | 142 Hz | 2,9 | Berat, lantang lalu melemah | Algenib |
| Mamah | 213 Hz | 2,7 | Lembut, ada senyum | Sulafat |
| Bu Euis | 235 Hz | 3,0 | Tegas, artikulasi jelas | Erinome |
| Pak RT | 179 Hz | 2,7 | Berwibawa, kalimat pendek | Alnilam |
| Mang Ujang | 136 Hz | 2,7 | Serak tua, ragu, hangat | Enceladus |
| Pak Beni | 132 Hz | 3,1 | Tua, tenang | Schedar |
| Nek Iyah | 313 Hz | 3,1 | Tinggi, lantang, galak sayang | Gacrux |
| Lala | 271 Hz | 3,5 | Anak kecil ceria | Leda |
| Pak Darto | T/D (sampel terlalu sedikit) | T/D | Resmi, jeda panjang | Rasalgethi |

Raka narator dan Raka dialog harus memakai SATU suara yang sama. Suara pilihan dikunci untuk semua episode.

## Efek suara yang sumbernya terlihat atau disebut
Toa musala dan toa sekolah, peluit Pak Beni, dengkuran Mang Ujang, tutup panci beradu, getar HP, tepuk tangan kelas. Selain itu T/D.

## Saran desain bunyi (rekomendasi)
- Suasana per lokasi: dapur (wajan, kipas), lorong (gumam siswa), gang pagi (burung, ayam), jalan malam (jangkrik, motor jauh).
- Musik tipis di bawah suara, berhenti sejenak tepat sebelum punchline.
- Target akhir -14 LUFS, puncak tidak lewat -1 dBTP. Suara di depan, latar 15 sampai 20 dB di bawahnya.
- Gunakan musik dan efek berlisensi. Jangan memotong audio dari video referensi.

## Format untuk TTS Google AI Studio
Acuan: dokumentasi speech generation Gemini API, diperiksa Desember 2026. Fitur ini sering berubah, jadi bila tampilan AI Studio berbeda, ikuti yang ada di layar.
- **Model 3.8 (Flash TTS dan Flash-Lite TTS):** teks dialog ditulis apa adanya, gaya bicara diisikan di kolom gaya (style). Bunyi sesaat memakai tag kurung sudut berbahasa Inggris: `<short pause>`, `<sigh>`, `<laugh>`, `<cough>`.
- **Model lama (3.1 dan 2.5):** gaya ditulis sebagai kalimat perintah sebelum teks, tag memakai kurung siku: `[sighs]`, `[whispers]`.
- Tag selalu berbahasa Inggris walau dialognya Indonesia. Paling banyak satu tag per baris.
- Penekanan memakai huruf kapital pada satu kata.
- Satu permintaan maksimal dua pembicara. Untuk naskah per karakter, buat satu file per karakter per baris atau per adegan.
- Keluaran bawaan WAV 24 kHz mono 16-bit.
