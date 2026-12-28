"""Lokasi sekolah baru yang ramai dan berlapis (latar, tengah, depan), dengan satu sumber cahaya hangat yang jelas.
SK6 kelas IPA 2 ramai, SK7 lorong sekolah ramai.
Lokasi lama (SK1-SK5) tidak diubah. Area bermain tetap x -1,5..1,5 dan z -0,8..1,2.
Benda latar yang bergerak (gorden, daun, kertas mading, bendera, pohon) digambar ulang tiap frame lewat Set.goyang.
Murid latar (figuran.py) bisa dimatikan per scene dengan "figuran": false."""
import math
from functools import lru_cache
from dasar import *

KAYU, KAYU2 = "#A9713A", "#6E4220"
HANGAT = "#FFE3A6"
FX = POLOS | TANPA_BAYANG | TANPA_GARIS


@lru_cache(None)
def _segi(P):
    """Bidang empat titik (dua sisi)."""
    v = np.array(P, float); return daftar(v, [[0, 1, 2], [0, 2, 3], [0, 2, 1], [0, 3, 2]])


def sinar(s, atas, bawah, alfa=.25, c=HANGAT):
    """Berkas sinar matahari: atas = 4 titik di jendela, bawah = 4 titik di lantai (urutan sama)."""
    for i in range(4):
        j = (i + 1) % 4; s.A.tambah(_segi((tuple(atas[i]), tuple(atas[j]), tuple(bawah[j]), tuple(bawah[i]))), I(), c, flag=FX, alfa=alfa)


def tambal(s, x, z, w, d, ry=0., alfa=.5, c="#FFE6B0", y=.004):
    """Tambalan cahaya matahari di lantai."""
    s.A.tambah(bidang(), G(x, y, z) @ RY(ry) @ RX(-np.pi / 2) @ S(w, d, 1), c, flag=FX, alfa=alfa)


def poster(s, x, y, z, w, h, isi, latar, tinta, ry=0., bingkai=None):
    s.A.tambah(kotak(round(w + .04, 3), round(h + .04, 3), .015), G(x, y, z) @ RY(ry), bingkai or "#F2EDE0", flag=TANPA_BAYANG)
    s.p(x + .011 * math.sin(ry), y, z + .011 * math.cos(ry), w, h, isi, ry, latar=latar, tinta=tinta)


def tabel_periodik(s, x, y, z, ry=0.):
    M = G(x, y, z) @ RY(ry); s.A.tambah(kotak(1.3, .86, .015), M, "#F4F0E4", flag=TANPA_BAYANG)
    s.A.tambah(bidang(), M @ G(0, .36, .012) @ S(1.1, .1, 1), "#F4F0E4", pola=100, tx=teks("TABEL PERIODIK UNSUR", "#F4F0E4", "#2A2A3A", 600, 56), flag=TANPA_BAYANG)
    wr = ("#E87A6A", "#F2C25A", "#8FD08A", "#7AB8E8", "#C9A0E0", "#F2A0B4")
    for i in range(18):
        for j in range(6):
            if j == 0 and 0 < i < 17: continue
            if j in (1, 2) and 1 < i < 12: continue
            s.A.tambah(kotak(.058, .085, .006), M @ G(-.58 + i * .068, .24 - j * .095, .01), wr[(i // 3 + j) % 6], flag=TANPA_BAYANG | TANPA_GARIS)


def lemari_kaca(s, x, z, ry=0.):
    """Lemari alat IPA: rak kaca berisi toples, gelas kimia, mikroskop; globe di atasnya."""
    M = G(x, 0, z) @ RY(ry); T = lambda m, a, c, **kw: s.A.tambah(m, M @ a, c, **kw)
    T(kotak(1.2, 1.7, .42, .01, 1), G(0, .85, 0), "#7A4A24"); T(kotak(1.08, 1.56, .02), G(0, .87, .2), "#5A3418")
    for y in (.42, .86, 1.3): T(kotak(1.1, .025, .38), G(0, y, 0), "#C9A06A")
    c = ("#7AC8D8", "#E8B23A", "#9AD07A", "#E87A6A", "#C9A0E0", "#F4F1E6")
    for k, (a, y) in enumerate(((-.38, .44), (-.18, .44), (.05, .44), (.3, .44), (-.35, .88), (-.1, .88), (.2, .88), (.38, .88), (-.3, 1.32), (.0, 1.32), (.3, 1.32))):
        r = .055 + .02 * (k % 3); T(tabung(r, r * (.6 if k % 4 == 1 else 1), .16 + .05 * (k % 2), 14), G(a, y, .02), c[k % 6], kilap=.6)
        T(tabung(r * .7, r * .7, .03, 12), G(a, y + .17 + .05 * (k % 2), .02), "#3A3632")
    T(kotak(.12, .04, .16), G(-.05, 1.335, -.05), "#2A2A2E"); T(kotak(.05, .22, .05), G(-.08, 1.45, -.08) @ RX(.25), "#2A2A2E"); T(tabung(.03, .03, .12, 10), G(-.03, 1.52, .0) @ RX(.5), "#2A2A2E")
    T(kotak(1.12, 1.48, .01), G(0, .9, .215), "#CFE8EE", alfa=.25, flag=TANPA_BAYANG | TANPA_GARIS)
    for a in (-.54, 0, .54): T(kotak(.03, 1.5, .03), G(a, .9, .215), "#5A3418")
    T(tabung(.05, .03, .1, 10), G(.3, 1.7, 0), "#5A3418"); T(bola(.17, .17, .17, 18, 12), G(.3, 1.9, 0), "#4E8FD0", c2="#7FB860", pola=19, skala=4)


def bendera_kecil(s, x, z, h=1.6):
    s.t(x, 0, z, .12, .14, .06, "#3A3632"); s.t(x, .06, z, .012, .012, h, "#C9C4B8"); s.bl(x, h + .07, z, .02, .02, .02, "#D9A93A")
    s.goyang.append(("fungsi", lambda A, t, x=x, z=z, h=h: _kibar(A, x, h - .02, z, .5, .34, t, .6)))


def _kibar(A, x, y, z, w, h, t, kuat=1.):
    n = 6
    for i in range(n):
        a = (i + .5) / n; dz = .05 * kuat * a * math.sin(t * 3.1 - a * 5); q = math.atan2(.05 * kuat * math.cos(t * 3.1 - a * 5) * 5 * a, 1) * .5
        for c, yy in (("#D42A2A", y - h / 4), ("#F4F1EA", y - 3 * h / 4)): A.tambah(kotak(round(w / n + .004, 3), round(h / 2, 3), .008), G(x + a * w, yy, z + dz) @ RY(q), c, flag=TANPA_BAYANG)


def gorden_hidup(s, x, y, z, w, h, c, c2, ry=0., kuat=1.):
    def f(A, t):
        n = 5
        for i in range(n):
            q = .045 * kuat * math.sin(t * 1.3 + i * .9 + x) + .02 * kuat * math.sin(t * .47 + i)
            A.tambah(kotak(round(w / n * 1.05, 3), h, .05, .02, 2), G(x, y + h / 2, z) @ RY(ry) @ G((i - (n - 1) / 2) * w / n, 0, .012 * (-1) ** i) @ RX(q) @ G(0, -h / 2, 0), c, c2, pola=14, skala=6.5)
    s.goyang.append(("fungsi", f))


def tanaman(s, x, z, y=0., besar=1., c="#3E8F44", pot="#B5562F"):
    """Pot tanaman yang daunnya bergoyang pelan."""
    s.t(x, y, z, .09 * besar, .12 * besar, .2 * besar, pot); s.t(x, y + .2 * besar, z, .125 * besar, .125 * besar, .025, terang_(pot, -.0))
    def f(A, t):
        for i in range(7):
            a = i * 2.1; g = .10 * math.sin(t * 1.1 + i * 1.3 + x * 3)
            A.tambah(bola(.045, .19, .02, 8, 6), G(x, y + .2 * besar, z) @ RY(a) @ RX(.45 + .2 * (i % 3) + g) @ G(0, .17 * besar, 0) @ S(besar), c if i % 2 else terang_(c, .18), flag=TANPA_BAYANG)
    s.goyang.append(("fungsi", f))


def mading(s, x, y, z, w=1.3, h=.8, ry=0.):
    M = G(x, y, z) @ RY(ry); s.A.tambah(kotak(w + .08, h + .08, .04), M, "#7A4A24"); s.A.tambah(kotak(w, h, .042), M, "#C9925A", pola=10, skala=4)
    r = np.random.default_rng(int(abs(x * 31 + z * 17)) + 3); kertas = []
    for i in range(9):
        a, b = (i % 3 - 1) * w * .31 + r.normal(0, .03), (1 - i // 3) * h * .3 + r.normal(0, .02); c = ("#F3D34A", "#F4F1E6", "#8FD0E6", "#F2A0B4", "#A8DC8C", "#F4F1E6")[i % 6]
        kertas.append((a, b, .2 + .06 * r.random(), .17 + .06 * r.random(), c, r.normal(0, .08)))
        s.A.tambah(bola(.012, .012, .01), M @ G(a, b + .1, .04), "#D42A2A", flag=TANPA_BAYANG)
    def f(A, t):
        for k, (a, b, ww, hh, c, rz) in enumerate(kertas):
            q = .06 * max(0., math.sin(t * 1.7 + k * 2.3)) ** 2
            A.tambah(kotak(round(ww, 3), round(hh, 3), .004), M @ G(a, b + .1, .03) @ RZ(rz) @ RX(-q) @ G(0, -hh / 2, 0), c, flag=TANPA_BAYANG)
    s.goyang.append(("fungsi", f))


def tas(s, x, y, z, c, ry=0.):
    M = G(x, y, z) @ RY(ry); s.A.tambah(kotak(.30, .36, .14, .05, 2), M @ G(0, .18, 0), c); s.A.tambah(kotak(.24, .14, .05, .02, 1), M @ G(0, .12, .085), terang_(c, -.0) if False else tuple(v * .8 for v in warna(c)))
    s.A.tambah(cincin(.07, .012, 12, 6), M @ G(0, .38, 0), tuple(v * .7 for v in warna(c)))


def meja_murid(s, x, z, c_kursi, isi=0, ry=np.pi, kursi_naik=False):
    """Meja dua murid + dua kursi menghadap papan (papan di -z), dengan buku, tas, botol."""
    s.meja(x, z, 1.1, .55, .70, "#C08A50", "#3A3632")
    for a, c in ((-.28, c_kursi), (.28, c_kursi)):
        if kursi_naik: s.A.tambah(kotak(.42, .04, .40), G(x + a, 1.13, z), c); [s.k(x + a + u, .98, z + v, .035, .30, .035, "#2C2624") for u in (-.18, .18) for v in (-.17, .17)]
        else: s.kursi(x + a, z + .5, c, ry)
    r = np.random.default_rng(int(abs(x * 13 + z * 7)) + isi)
    if not kursi_naik:
        bk = ("#2F6FA8", "#C8402F", "#2E8B47", "#E8B23A", "#7A5AA6")
        for k in range(2 + isi % 2): s.k(x - .3 + r.random() * .5, .735 + k * .022, z + r.normal(0, .05), .22, .02, .3, bk[(k + isi) % 5], ry=r.normal(0, .3))
        s.t(x + .38, .725, z - .1, .03, .03, .16, ("#5AB0E0", "#F4F1E6", "#E87A6A")[isi % 3]); s.t(x + .38, .885, z - .1, .02, .02, .03, "#2A6FB8")
        tas(s, x + (-.28 if isi % 2 else .28), .40, z + .62, ("#2B4C8C", "#C8402F", "#2E7D5B", "#6E3C8C", "#E07A2A")[isi % 5], ry)


def jendela_besar(s, x, y, z, w, h, ry=np.pi / 2):
    """Jendela kaca lebar dengan langit sore dan daun pohon di luar."""
    s.jendela(x, y, z, w, h, ry, "nako", luar="#F6D9A0")
    M = G(x, y, z) @ RY(ry); s.A.tambah(bidang(), M @ G(.1, -h * .05, .014) @ S(w * .9, h * .55, 1), "#7FB060", pola=19, skala=3, flag=POLOS | TANPA_BAYANG | TANPA_GARIS)
    s.A.tambah(kotak(w + .2, .05, .22), M @ G(0, -h / 2 - .04, .1), "#EDE6D2")


def terang_(c, f): c = warna(c); return tuple(min(1., x + (1 - x) * f) for x in c)


# ---------------- SK6 kelas IPA 2 ramai
def SK6(s):
    din, lam = "#E6D6B0", "#2F6E8E"
    s.ruang(7.2, 8, 3.0, din, "#D8CCB4", 6, 2.4, bawah=lam, tb=.95)
    # dinding depan kelas (latar): papan tulis, pigura, jam, lemari IPA, mading
    s.k(-.1, 1.62, -2.57, 3.4, 1.2, .05, "#9AA0A4", .01); s.b(-.1, 1.62, -2.54, 3.3, 1.1, "#F7F6EF", flag=TANPA_BAYANG)
    s.p(-.9, 1.66, -2.53, 1.5, .86, "BIOLOGI  Bab 4\nEkosistem\nRumput > Belalang\n> Katak > Ular", latar="#F7F6EF", tinta="#2A4C9A", sejajar="left", ukuran=30)
    s.p(.75, 1.75, -2.53, .9, .5, "PR hal. 52\nno. 1 - 5", latar="#F7F6EF", tinta="#C8402F", ukuran=40)
    s.k(-.1, 1.0, -2.49, 3.3, .04, .10, "#9AA0A4"); [s.k(-.6 + i * .2, 1.035, -2.47, .09, .025, .025, c) for i, c in enumerate(("#2A4C9A", "#C8402F", "#2E8B47", "#1F1B1A"))]; s.k(.4, 1.04, -2.47, .16, .05, .06, "#E8C23A")
    poster(s, -.55, 2.55, -2.58, .42, .3, "PANCASILA", "#7A1F1A", "#F0C94A"); poster(s, .35, 2.55, -2.58, .42, .3, "SMA 3", "#1F3A6E", "#F5F0E0"); s.jam(1.05, 2.55, -2.59, .15)
    lemari_kaca(s, -2.75, -2.3); mading(s, 2.4, 1.6, -2.57, 1.2, .78); bendera_kecil(s, 3.3, -2.3)
    poster(s, 2.4, 2.35, -2.58, .9, .18, "MADING IPA 2", "#1F5C38", "#F5F0E0")
    # meja guru di belakang kanan
    s.meja(1.75, -1.85, 1.1, .6, .74, "#8E5E34", "#6E4220"); s.k(1.5, .79, -1.85, .32, .06, .24, "#24468A"); s.k(1.52, .85, -1.86, .3, .05, .22, "#C8402F")
    s.t(2.05, .765, -1.9, .05, .045, .12, "#2E8B47"); [s.t(2.05 + .015 * i, .86, -1.9, .006, .006, .09, c) for i, c in enumerate(("#C8402F", "#2A4C9A", "#1F1B1A"))]; tanaman(s, 2.15, -1.7, .765, .55)
    s.kursi(1.75, -2.3, "#8E5E34", 0, KAYU2)
    # dinding kiri: tiga jendela dengan sinar sore
    for z in (-1.6, .4, 2.4):
        jendela_besar(s, -3.58, 1.75, z, 1.5, 1.1); gorden_hidup(s, -3.47, .95, z - .95, .38, 1.65, "#C9A84A", "#6E5F22", np.pi / 2); gorden_hidup(s, -3.47, .95, z + .95, .38, 1.65, "#C9A84A", "#6E5F22", np.pi / 2, .8)
        tanaman(s, -3.45, z + .45, 1.2, .5, "#4C9A3E", "#C86A3A")
        X0, X1 = -3.5, -.2
        sinar(s, [(X0, 2.25, z - .7), (X0, 2.25, z + .7), (X0, 1.25, z + .7), (X0, 1.25, z - .7)], [(X1 - .9, .01, z - .2), (X1 - .9, .01, z + 1.2), (X1 - 2.4, .01, z + 1.2), (X1 - 2.4, .01, z - .2)], .25)
        tambal(s, -1.75, z + .5, 1.5, 1.35, alfa=.5)
    # dinding kanan: pintu, tabel periodik, poster, rak tas
    s.pintu(3.56, -.9, -np.pi / 2); s.p(3.5, 2.35, -.9, .62, .2, "XII IPA 2", -np.pi / 2)
    tabel_periodik(s, 3.57, 1.75, .7, -np.pi / 2); poster(s, 3.57, 1.6, 1.9, .55, .7, "STRUKTUR\nSEL\nHEWAN", "#F4EBD2", "#2E6B3C", -np.pi / 2)
    poster(s, 3.57, 1.55, 2.75, .5, .62, "JAGA\nKEBERSIHAN\nKELAS", "#2E8B47", "#F5F0E0", -np.pi / 2)
    s.k(3.4, .45, 3.3, .3, .9, 1.1, "#8E5E34");  [s.k(3.32, .2 + .3 * j, 3.3 + (i - .5) * .5, .26, .26, .44, ("#2B4C8C", "#C8402F", "#E8B23A", "#2E7D5B", "#6E3C8C", "#E07A2A")[(i + j * 2) % 6], .04) for i in range(2) for j in range(3)]
    s.t(3.2, 0, -1.6, .15, .18, .42, "#2E6FB8", m=18); s.sapu(3.35, -1.95, -.08); s.k(3.2, .43, -1.6, .34, .02, .34, "#1E4E8C")
    # meja murid: kolom kiri penuh, kolom kanan di belakang dan depan (lapis depan)
    kc = ("#C8402F", "#2F6FA8", "#7A5AA6", "#E8B23A", "#2E8B47")
    for k, z in enumerate((-1.45, -.25, .95, 2.15, 3.35)): meja_murid(s, -2.65, z, kc[k % 5], k, kursi_naik=(k == 1))
    for k, z in enumerate((1.45, 2.65, 3.85)): meja_murid(s, 2.7, z, kc[(k + 2) % 5], k + 3, kursi_naik=(k == 2))
    # plafon: lampu neon dan dua kipas
    s.neon(-1.2, 2.97, -.8, 1.2); s.neon(1.3, 2.97, .8, 1.2); s.kipas(-1.0, 2.7, .6); s.kipas(1.2, 2.7, -1.2)
    s.figuran = [("Murid Rina", -1.75, -2.05, 25, "ngobrol", False), ("Murid Putri", -1.15, -2.15, -30, "dengar", False), ("Murid Fajar", -2.65, -.95 + .5, 180, "diri", True)]


# ---------------- SK7 lorong sekolah ramai
def SK7(s):
    xl, xr, z0, L = -2.1, 2.25, -6, 22
    s.k(0, -.022, z0, 4.6, .04, L, "#DCCCAA", pola=10, skala=2.2, flag=TANPA_BAYANG); s.k(0, -.01, z0, 4.4, .02, L, "#CDB998", pola=6, skala=1.4, flag=TANPA_BAYANG)
    s.b(xl, .5, z0, L, 1.0, "#2F6E8E", np.pi / 2, flag=TANPA_BAYANG); s.b(xl, 1.95, z0, L, 1.9, "#E6D6B0", np.pi / 2, flag=TANPA_BAYANG); s.b(xl + .008, 1.0, z0, L, .035, "#EDE6D2", np.pi / 2, flag=TANPA_BAYANG)
    s.A.tambah(bidang(), G(0, 2.95, z0) @ RX(np.pi / 2) @ S(4.8, L, 1), (1.1, 1.05, .93), flag=SATU_SISI | TANPA_BAYANG)
    for z in np.arange(-16.5, 4.5, 1.9): s.k(0, 2.86, z, 4.6, .14, .14, "#EADFC4", flag=TANPA_BAYANG); s.k(xr, 1.45, z, .2, 2.9, .2, "#EADFC4")
    s.k(xr, .45, z0, .14, .9, L, "#E6D6B0"); s.k(xr, .93, z0, .2, .06, L, "#2F6E8E")
    # sisi kiri: pintu kelas, papan nama, jendela, papan pengumuman, APAR, wastafel, bangku
    for z, n in ((-1.4, "XII IPA 1"), (-7.0, "XII IPA 2"), (-12.6, "LAB BIOLOGI")):
        s.pintu(xl + .04, z, np.pi / 2, c="#7A4A20"); s.p(xl + .33, 2.38, z, .7, .2, n, latar="#1F3A6E"); s.k(xl + .33, 2.52, z, .02, .1, .02, "#3A3632")
    for z in (.9, -3.6, -5.2, -9.2, -10.8, -14.6): jendela_besar(s, xl + .02, 1.8, z, 1.15, .85)
    mading(s, xl + .03, 1.6, -2.55 - .0, 1.0, .7, np.pi / 2); poster(s, xl + .02, 1.6, -4.4, .5, .66, "AYO\nMEMBACA", "#E8B23A", "#3A2418", np.pi / 2)
    poster(s, xl + .02, 1.75, -8.35, .6, .5, "DILARANG\nBERLARI", "#C8402F", "#F5F0E0", np.pi / 2)
    s.t(xl + .12, .0, -.35, .07, .07, .42, "#D42A2A", m=14); s.t(xl + .12, .42, -.35, .03, .03, .06, "#2A2A2E"); s.k(xl + .03, .55, -.35, .02, .25, .2, "#F4F1E6", flag=TANPA_BAYANG)
    s.k(xl + .25, .8, -9.95, .45, .1, .6, "#E9ECEC", .03); s.k(xl + .25, .4, -9.95, .12, .8, .12, "#B9BDC0"); s.t(xl + .15, .85, -9.95, .015, .015, .15, "#9AA0A4"); s.k(xl + .03, 1.4, -9.95, .02, .45, .35, "#BFDDE2", flag=TANPA_BAYANG)
    s.k(xl + .3, .4, -4.7, .4, .05, 1.5, KAYU, .01, pola=9, skala=2); [s.k(xl + .3, .2, -4.7 + a, .35, .4, .05, KAYU2) for a in (-.65, .65)]
    for k, (z, c) in enumerate(((2.3, "#2E8B47"), (2.75, "#E8B23A"), (3.2, "#C8402F"))): s.t(xl + .3, 0, z, .16, .19, .5, c, m=18); s.t(xl + .3, .5, z, .2, .2, .04, tuple(v * .8 for v in warna(c)), m=18)
    for z in (-2.0, -6.0, -11.5): tanaman(s, xl + .28, z, 0., 1.1)
    # sisi kanan: pagar, tanaman gantung, taman, lapangan, bendera
    for z in np.arange(-16, 4, .3): s.k(xr, .72, z, .022, .42, .022, "#2F6E8E", flag=TANPA_BAYANG)
    for z in (-.8, -4.6, -8.4, -12.2):
        s.t(xr - .2, 2.4, z, .008, .008, .45, "#3A3632"); s.t(xr - .2, 2.18, z, .1, .13, .16, "#B5562F")
        s.goyang.append(("fungsi", lambda A, t, z=z: [A.tambah(bola(.04, .22, .02, 8, 6), G(xr - .2, 2.3, z) @ RY(i * 1.25) @ RX(2.5 + .1 * math.sin(t * 1.3 + i + z)) @ G(0, .18, 0), "#3E8F44" if i % 2 else "#5AAF50", flag=TANPA_BAYANG) for i in range(5)]))
    s.k(9, -.8, -6, 13, .1, 30, "#8DB36A", flag=TANPA_BAYANG); s.k(6.5, .0, -6, 1.4, .3, 26, "#5E9A48", .1)
    s.k(14, .0, -8, 6, .02, 14, "#B89A6A", flag=TANPA_BAYANG)
    for x, z, h in ((4.2, -2.5, 2.6), (5.5, -7.5, 3.2), (4.0, .9, 2.2), (6.8, -12.5, 3.4), (8.5, -3, 3.0)):
        s.goyang.append(("fungsi", lambda A, t, x=x, z=z, h=h: _pohon_goyang(A, x, z, h, t)))
    s.t(7.5, 0, -5.5, .05, .04, 5.2, "#D9D4C8"); s.goyang.append(("fungsi", lambda A, t: _kibar(A, 7.5, 5.15, -5.5, 1.1, .72, t, 1.2)))
    s.k(12, 1.5, -14, 6, 3, 4, "#E9D9B4"); s.k(12, 3.3, -14, 6.6, .25, 4.6, "#B4502C", pola=11, skala=5)
    s.k(0, 1.45, -17, 5, 2.9, .1, "#E6D6B0"); mading(s, .1, 1.6, -16.9, 1.3, .8)
    s.figuran = [("Murid Bayu", -1.15, -7.6, 70, "ngobrol", False), ("Murid Rina", -.35, -7.9, -60, "dengar", False), ("Murid Eko", -1.3, -4.7, 90, "diri", True),
                 ("Murid Sinta", 1.2, -10.5, 200, "ngobrol", False), ("Murid Dodi", 1.75, -10.0, 230, "pinggang", False), ("Murid Putri", -1.5, -12.8, 160, "diri", False)]


def _pohon_goyang(A, x, z, h, t):
    A.tambah(tabung(.12, .08, h * .62, 10), G(x, 0, z), "#7A4E2A"); r = h * .36
    for k, (a, b, e, q) in enumerate(((0, 0, 0, 1), (-.55, -.12, .1, .7), (.55, -.05, .1, .75), (.1, .35, 0, .7))):
        g = .03 * math.sin(t * .9 + k + x)
        A.tambah(bola(1, .88, 1, 12, 8), G(x + a * r + g, h * .78 + b * r, z + e * r) @ RZ(g) @ S(r * q), "#3E8B34", pola=19, skala=1.5)


# cahaya per lokasi dan waktu: satu sumber hangat, bayangan tegas, latar sedikit buram
def cahaya_ramai(kode, waktu, cah):
    w = waktu or "siang"
    if kode in ("SK6", "SK7"):  # tiruan cahaya Blender: bayangan lembut, oklusi ambien, cahaya pantul hangat, ubin mengilap
        cah.update(lembut=.012, ao=.6, pantul=.3, kilap_lantai=.45)
    if kode == "SK6":
        cah.update(arah=(-.80, .46, .28), terang=(1.24, 1.04, .80), bayang=(.50, .46, .56), kabut=(.93, .86, .74), jarak=60, langit=4, jari=5.0, blur=1.9,
                   lampu=[(-2.9, 1.5, z, .30, .20, .07, 2.6) for z in (-1.6, .4, 2.4)])
        if w in ("siang", "pagi"): cah.update(arah=(-.72, .58, .30), terang=(1.18, 1.08, .92), bayang=(.58, .56, .62))
        if w == "senja": cah.update(arah=(-.85, .30, .25), terang=(1.15, .82, .70), bayang=(.42, .34, .46))
    if kode == "SK7":
        cah.update(arah=(.80, .42, .32), terang=(1.26, 1.02, .76), bayang=(.48, .45, .58), kabut=(.95, .84, .68), jarak=40, langit=2 if w in ("sore", "senja") else 0, jari=7.0, blur=1.8)
        if w in ("siang", "pagi"): cah.update(arah=(.62, .70, .30), terang=(1.15, 1.08, .94), bayang=(.60, .58, .64), langit=0)
        if w == "senja": cah.update(arah=(.85, .28, .3), terang=(1.12, .78, .66), bayang=(.40, .32, .46))
    return cah
