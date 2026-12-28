# Professional Animation

> Prinsipnya berlaku untuk semua produksi. Di mesin bawaan, wujudkan lewat aksi, emosi, dan kamera di `film.json` (`mesin-render.md`). Blok LOCK dan PROMPT berbahasa Inggris hanya untuk generator luar.

Pusat aturan gerak. Tujuannya gerak hidup dan berbobot pada tokoh balok clay, tanpa mengubah desainnya.

## Hasil ukur dari 10 video referensi
- 30 fps halus. Siklus dua langkah 0,9 sampai 1 detik. Kedip sekitar 0,2 detik. Lompat senang sekitar 0,5 detik per siklus.
- Badan bergerak sebagai satu massa empuk; kepala aktor utama, disusul alis.
- Jalan pendek dan bergoyang, lari tidak atletis.

## Struktur setiap gerakan
**Awal** (antisipasi) -> **gerak utama** -> **akhir** (melewati sedikit, lalu mapan) -> **tahan**. Tidak ada pose yang berganti tanpa ketiganya.

## Dua belas prinsip untuk desain ini

| Prinsip | Terapan | Frasa prompt |
|---|---|---|
| Anticipation | 0,1 sampai 0,3 detik gerak berlawanan sebelum aksi | `dips slightly before rising` |
| Squash and stretch | Hanya badan dan pipi, paling banyak 5 sampai 8%. Kepala tetap balok | `subtle soft-body squash on landing, head shape unchanged` |
| Follow through | Hijab, tali hoodie, ujung sarung berhenti 0,1 sampai 0,2 detik setelah badan | `fabric settles a beat after the body stops` |
| Overlapping action | Urutan: mata, kepala, bahu, lengan | `eyes lead, then head, then torso` |
| Secondary action | Satu gerak kecil yang memperjelas emosi | `while fidgeting with the sleeve` |
| Slow in, slow out | Mulai dan berhenti melunak | `eases in and eases out` |
| Arcs | Tangan dan kepala melengkung, bukan garis lurus | `hand travels in a soft arc` |
| Timing and spacing | Kaget cepat (0,2), berpikir pelan (1 atau lebih) | sebut detiknya |
| Weight and balance | Pusat berat di atas kaki yang menapak | `weight shifts onto the left foot` |
| Staging | Satu aksi utama terbaca dari siluet | `clear silhouette, one main action` |
| Exaggeration | Alis dan sudut badan, bukan ukuran anggota badan | `broad but proportionate reaction` |
| Appeal | Pose tidak simetris | `asymmetric natural pose` |

## Garis waktu gerak
Tulis setiap klip sebagai ketukan berurutan, bukan daftar aksi serempak.

| Panjang klip | Ketukan |
|---|---|
| 2 sampai 3 detik | 2 |
| 4 sampai 5 detik | 3 |
| 6 sampai 8 detik | 4 |
| 9 sampai 10 detik | 5, atau pecah menjadi dua klip |

Pola prompt: `0.0-1.5s: ... 1.5-3.0s: ... 3.0-6.5s: ... 6.5-8.0s: ...`. Satu ketukan = satu aksi utama + satu reaksi. Ketukan terakhir selalu pose mapan supaya mudah dipotong.

## Blok MOTION LOCK (tempel di setiap prompt video)
> MOTION LOCK: fluid 30 fps toon animation with real weight; every action has anticipation, a clear main move, a soft overshoot and a settle, travelling in arcs with ease-in and ease-out; eyes lead the head, the head leads the body; soft torso, rigid head shape; cloth settles a beat later; quiet characters still breathe and shift weight.

## Blok NEGATIVE MOTION
> NEGATIVE MOTION: frozen pose, sliding or floating feet, feet clipping the floor, robotic motion, pose popping, teleporting, jitter, morphing face or body, extra fingers, everyone moving at once, listener's mouth moving, constant shocked eyes, objects appearing from nowhere.

Bila platform punya kolom negative prompt terpisah, NEGATIVE MOTION ditempel di sana.

## Panduan lanjutan
Badan dan benda: `body-mechanics.md`. Jalan: `natural-walking.md`. Akting: `character-acting.md`. Wajah: `facial-animation.md`. Mulut: `lip-sync.md`. Berdua atau lebih: `character-interaction.md`.
