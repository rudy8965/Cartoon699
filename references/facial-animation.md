# Facial Animation

> Prinsipnya berlaku untuk semua produksi. Di mesin bawaan, wujudkan lewat aksi, emosi, dan kamera di `film.json` (`mesin-render.md`). Blok LOCK dan PROMPT berbahasa Inggris hanya untuk generator luar.

Desain wajah tetap: mata oval hitam tegak, tanpa hidung, alis tipis, mulut kecil, pipi merona. Yang bergerak adalah fiturnya, bukan bentuk kepalanya.

## Kedip
Lama sekitar 0,2 detik, jarak acak 2 sampai 5 detik. Kedip juga jatuh saat menoleh cepat dan sebelum bicara jujur. Dua tokoh tidak berkedip bersamaan. Kaget menahan kedip; gugup mempercepat.

## Arah mata
- Mata pindah lebih dulu 0,1 sampai 0,2 detik, kepala menyusul.
- Pindah cepat lalu diam; tidak hanyut.
- Sebutkan sasarannya: lawan bicara, benda, atau pintu. Tatapan ke kamera hanya untuk punchline atau curhat.

## Kamus ekspresi

| Emosi | Alis | Mata | Mulut | Tambahan |
|---|---|---|---|---|
| Netral | Datar | Oval | Garis pendek | Pipi biasa |
| Pasrah | Ujung luar turun | Setengah merem | Garis | Napas keluar |
| Curiga | Satu turun | Menyipit | Miring | Kepala condong |
| Marah | Miring ke dalam | Oval tajam | Trapesium bergigi | Pipi menegang |
| Kaget | Naik | Lingkaran putih pupil kecil, MAKSIMAL 1 detik | O | Keringat biru |
| Gugup | Ujung dalam naik | Melirik | Bergelombang | Keringat |
| Senang | Naik | Melengkung terpejam | Senyum lebar | Pipi naik |
| Haru | Ujung dalam naik | Oval besar, kilau putih lebih besar | Garis sedikit naik | Diam |
| Sedih | Ujung dalam naik | Turun ke bawah | Ujung turun | Kedip lambat |
| Licik | Datar | Setengah merem | Senyum miring | Lirikan |

Mata putih adalah efek kaget, bukan mata normal. Setelah 1 detik kembali ke oval hitam.

## Urutan perubahan ekspresi
Mata (0,0) -> alis (0,1) -> pipi dan mulut (0,2) -> kepala dan bahu (0,3). Mapan sekitar 0,5 detik.

## Rahang dan pipi
Rahang turun sedikit saat vokal terbuka; bagian bawah wajah memanjang paling banyak 5%. Pipi naik saat senyum dan mendorong kelopak bawah. Siluet balok kepala tidak berubah.

## Blok FACE LOCK (tempel di setiap prompt video berwajah)
> FACE LOCK: expressive on-model face; natural blinks, eyes shift to the target before the head turns, eyebrows and cheeks change with each emotion; normal eyes are solid black vertical ovals with small white highlights; no nose; head silhouette unchanged.
