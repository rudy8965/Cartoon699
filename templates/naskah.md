# Template Naskah

Teks dalam kurung siku diganti. Tanda `=== ===` dan nomor `[01]` dipertahankan supaya urutan percakapan bisa disusun kembali.

```
JUDUL: [judul]
DURASI: [menit] (target [x] sampai [y] kata, total naskah ini [z] kata)
GENRE: [genre]
DAFTAR KARAKTER: [nama dan kostum, misalnya Raka (B), Dimas (B)]
LOKASI: [nama dan kode]

PEMBAGIAN NASKAH PER KARAKTER

=== KARAKTER 1 – RAKA (NARASI) ===
[Emosi, intonasi, dan karakter suara dalam bahasa Indonesia]
SUARA: [nama suara yang dikunci]
GAYA TTS: [satu atau dua kalimat bahasa Inggris untuk kolom style]

[01] (emosi: datar, santai)
Dialog siap salin.

[04] (emosi: mulai curiga)
Dialog siap salin. <short pause> Lanjutannya.

=== KARAKTER 2 – RAKA (DIALOG) ===
...

=== KARAKTER 3 – DIMAS ===
...

PEMBAGIAN SCENE
| Baris | Scene | Karakter | Lokasi | Aksi utama yang terlihat | Perkiraan detik |
|---|---|---|---|---|---|
| 01 | 1 | Raka (narasi) | SK1 | ... | 2,8 |
```

## Aturan isi
- Baris `(emosi: ...)` adalah catatan dan TIDAK ditempel ke TTS. Yang ditempel hanya kalimat di bawahnya beserta tag seperti `<short pause>`.
- Satu baris 3 sampai 18 kata. Nomor urut mengikuti cerita, tanpa nomor ganda atau terlewat.
- Dialog dua tokoh tidak pernah berada di satu bagian.
- Angka ditulis dengan huruf.
- Kolom "Aksi utama yang terlihat" wajib berupa kata kerja gerak, bukan "Raka bicara". Bila tiga scene berturut-turut hanya mengobrol, beri tokohnya pekerjaan: menyapu, mengangkat, mencari, berjalan.
- Reaksi tanpa kata ditulis di tabel dengan tanda "-" pada kolom Baris.
- Perkiraan detik = jumlah kata dibagi kata per detik tokoh itu (tabel di `references/audio-bible.md`) ditambah 0,3 sampai 0,5 detik jeda.
- Untuk model TTS lama, `<short pause>` menjadi `[short pause]`.

## Contoh GAYA TTS
- Raka narasi: `Relaxed Indonesian teenage boy telling a story to a close friend, dry humour, casual Jakarta accent, medium pace, drops pitch on the punchline.`
- Dimas: `Excitable Indonesian teenage boy, fast, loud, naive, rising endings.`
- Kak Sari: `Calm, deadpan Indonesian young woman, reads everything like an invoice, subtle amusement.`
- Abah: `Warm deep-voiced Indonesian father, starts authoritative, ends sheepish.`
- Mamah: `Gentle Indonesian mother, soft smile in the voice, unhurried.`
- Bu Euis: `Strict but fair Indonesian teacher, crisp articulation, formal.`
- Pak RT: `Authoritative Indonesian neighbourhood chief, short firm sentences.`
- Mang Ujang: `Elderly Indonesian man, slightly hoarse, hesitant, warm.`
- Pak Beni: `Elderly Indonesian man, calm, kind, steady.`
- Nek Iyah: `Loud elderly Indonesian grandmother, scolding with affection.`
- Lala: `Cheerful little Indonesian girl, clear and polite.`
- Pak Darto: `Deadpan Indonesian school announcer, formal, long pauses.`
