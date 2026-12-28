"""Lokasi luar sekolah yang ramai dan berlapis (latar, tengah, depan), dengan cahaya halus dan satu sumber cahaya hangat yang terlihat.
RM5 dapur, RM6 ruang tamu, RM7 kamar, RM8 teras, GG5 gang, GG6 pos ronda, GG7 gang sempit, GG8 pinggir jalan, WR2 warung.
Semua bangunan, perabot dan benda di sini dibuat baru; lokasi lama (RM1-RM4, GG1-GG4, WR1) tidak diubah.
Letak tokoh sama dengan lokasi lama: area bermain x -1,5..1,5 dan z -0,8..1,2. Perabot penting juga di tempat yang sama
(meja makan RM5 di z -0,95, sofa RM6 untuk duduk di [-0.5, -1.35], bangku pos GG6 untuk duduk di [-1.3, -1.9], meja warung WR2 di z -1,35).
Adegan malam dan dalam ruangan selalu punya lampu yang menyala dan terlihat; bayangan jatuh menjauhi lampu itu.
Api lampu minyak digambar sebagai nyala api yang berkedip (bukan lingkaran putih), dan terangnya ikut berkedip."""
import math
from dasar import *
from lokasi_ramai import tanaman, gorden_hidup, poster, sinar, tambal, _pohon_goyang, terang_, FX

KAYU, KAYU2 = "#A9713A", "#6E4220"
NYALA = POLOS | TANPA_BAYANG | TANPA_GARIS
LANGIT_MALAM = "#1E2448"


def _gelap(c, f=.75): return tuple(v * f for v in warna(c))


# ---------------- benda kecil baru (dipakai bersama oleh lokasi di file ini)
def lampu_gantung(s, x, y, z, kap="#2F6B4C", tali=.8, nyala=True):
    """Lampu gantung kap kerucut dengan bohlam menyala. y = tinggi bohlam."""
    s.t(x, y + .12, z, .008, .008, tali, "#2B2726", flag=TANPA_BAYANG); s.A.tambah(tabung(.26, .05, .2, 24), G(x, y + .02, z), kap)
    s.A.tambah(tabung(.25, .25, .012, 24), G(x, y + .012, z), "#FFF6D6" if nyala else "#CFC8B8", flag=NYALA)
    s.bl(x, y, z, .055, .065, .055, "#FFF4C8" if nyala else "#DAD4C6", flag=NYALA)


def bohlam(s, x, y, z, tali=.45, nyala=True):
    """Bohlam telanjang pada fiting dan kabel."""
    s.t(x, y + .07, z, .006, .006, tali, "#2B2726", flag=TANPA_BAYANG); s.t(x, y + .05, z, .025, .025, .05, "#E8E2D4")
    s.bl(x, y, z, .05, .065, .05, "#FFF1BE" if nyala else "#E0DAD0", flag=NYALA)


def lampu_dinding(s, x, y, z, ry=0., nyala=True):
    M = G(x, y, z) @ RY(ry); s.A.tambah(kotak(.10, .14, .06, .01), M, "#3A3632"); s.A.tambah(tabung(.09, .05, .12, 16), M @ G(0, -.02, .12) @ RX(np.pi), "#E9E2CF")
    s.A.tambah(bola(.045, .055, .045), M @ G(0, -.10, .12), "#FFF1BE" if nyala else "#E0DAD0", flag=NYALA)


def _lidah(skala_r, tinggi):
    """Bentuk lidah api: pangkal membulat, melebar sedikit, lalu meruncing ke ujung."""
    return loft(((0., .25 * skala_r, .25 * skala_r, 2., 0.), (.10 * tinggi, .85 * skala_r, .85 * skala_r, 2., 0.), (.28 * tinggi, skala_r, skala_r, 2., 0.), (.52 * tinggi, .72 * skala_r, .72 * skala_r, 2., 0.),
                 (.76 * tinggi, .34 * skala_r, .34 * skala_r, 2., 0.), (tinggi, .02 * skala_r, .02 * skala_r, 2., 0.)), 14, 2)


_LIDAH = {}


def _api(A, x, y, z, t, k=1., ph=0.):
    """Nyala api kecil yang berkedip dan meliuk: pangkal biru, lapisan oranye, kuning, dan inti pucat di bawah. Bukan lingkaran putih."""
    if not _LIDAH: _LIDAH.update(luar=_lidah(.028, .11), tengah=_lidah(.019, .075), inti=_lidah(.010, .035), biru=_lidah(.016, .02))
    f = 1 + .14 * math.sin(t * 17 + ph) + .08 * math.sin(t * 29.3 + ph * 2) + .06 * math.sin(t * 7.1 + ph)
    sw = .10 * math.sin(t * 9.3 + ph) + .05 * math.sin(t * 23 + ph) + .03 * math.sin(t * 3.7)
    # lapisan dalam sedikit menonjol ke depan (kamera umumnya dari +z) supaya gradasi kuning dan inti pucat terlihat
    for kunci, c, h, dz in (("luar", "#FF7A1E", 1., 0.), ("tengah", "#FFB532", 1., .014), ("inti", "#FFF4CC", .6, .022), ("biru", "#5A7AE0", .3, .008)):
        q = f if kunci != "biru" else 1.
        A.tambah(_LIDAH[kunci], G(x, y + (.004 if kunci == "inti" else 0.), z + dz * k) @ RZ(sw * h) @ RX(sw * .4 * h) @ S(k, k * q, k), c, flag=NYALA)


def pelita(s, x, y, z, ph=0.):
    """Lampu minyak kaleng (pelita) dengan sumbu dan nyala api hidup."""
    s.t(x, y, z, .055, .06, .09, "#8E8A80", kilap=.4); s.t(x, y + .09, z, .03, .035, .03, "#6E6A62"); s.t(x, y + .12, z, .006, .006, .02, "#2A2420")
    s.goyang.append(("fungsi", lambda A, t: _api(A, x, y + .14, z, t, 1., ph)))


def petromaks(s, x, y, z, ph=0.):
    """Lampu petromaks gantung: kaca bening, kaus lampu menyala, api kecil di bawahnya."""
    s.t(x, y + .32, z, .006, .006, .5, "#2B2726"); s.A.tambah(tabung(.15, .05, .1, 18), G(x, y + .24, z), "#C9C4B8", kilap=.5)
    s.A.tambah(tabung(.07, .07, .16, 16), G(x, y + .06, z), "#EAF4F2", alfa=.35, flag=TANPA_BAYANG | TANPA_GARIS); s.t(x, y - .08, z, .09, .06, .14, "#B9B4AA", kilap=.5)
    s.goyang.append(("fungsi", lambda A, t: (A.tambah(bola(.035, .05, .035, 10, 8), G(x, y + .12, z) @ S(1 + .05 * math.sin(t * 19 + ph)), "#FFF4D0", flag=NYALA), _api(A, x, y + .05, z, t, .6, ph))))


def kipas_berdiri(s, x, z, ry=0., c="#3E7FB4"):
    s.t(x, 0, z, .16, .18, .04, c); s.t(x, .04, z, .02, .02, .95, "#D9D4C8")
    def f(A, t):
        a = ry + .55 * math.sin(t * .45); M = G(x, 1.02, z) @ RY(a); A.tambah(tabung(.06, .06, .14, 12), M @ RX(np.pi / 2) @ G(0, -.12, 0), "#E9E4D8")
        A.tambah(cincin(.2, .01, 24, 6), M @ G(0, 0, .1) @ RX(np.pi / 2), c, flag=TANPA_BAYANG)
        for k in range(3): A.tambah(bola(.075, .17, .01, 10, 6), M @ G(0, 0, .09) @ RZ(t * 14 + k * 2.094) @ G(0, .1, 0), terang_(c, .35), flag=TANPA_BAYANG, alfa=.7)
    s.goyang.append(("fungsi", f))


def tv(s, x, y, z, ry=0.):
    """TV layar datar menyala; warna layar berganti pelan seperti acara yang sedang tayang."""
    M = G(x, y, z) @ RY(ry); s.A.tambah(kotak(.9, .54, .05, .01), M, "#1C1A1C")
    def f(A, t):
        k = int(t / 1.6) % 4; c = (("#5A8FC8", "#F2D06A"), ("#C86A4A", "#F4E6C8"), ("#4E9A62", "#E8E2B0"), ("#8A6AB8", "#F2B8C8"))[k]; g = .9 + .1 * math.sin(t * 5)
        A.tambah(bidang(), M @ G(0, 0, .027) @ S(.84, .48, 1), tuple(v * g for v in warna(c[0])), c2=c[1], pola=21, skala=2.2, flag=NYALA)
    s.goyang.append(("fungsi", f))


def kucing(s, x, z, ry=0., c="#E39A4A", tidur=True):
    """Kucing kampung tidur melingkar: dada naik turun, ekor bergerak pelan."""
    def f(A, t):
        M = G(x, 0, z) @ RY(ry); n = 1 + .04 * math.sin(t * 2.2)
        A.tambah(bola(.17, .10 * n, .12), M @ G(0, .09, 0), c, c2="#FFFFFF", pola=21, skala=9); A.tambah(bola(.08, .07, .075), M @ G(.15, .1, .06), c)
        for a in (-.035, .035): A.tambah(tabung(.022, .002, .05, 6), M @ G(.17 + a * .3, .16, .06 + a), c)
        for k in range(5):
            q = k / 4; w = .35 * math.sin(t * .9 + q * 2) * q
            A.tambah(bola(.025, .025, .025, 8, 6), M @ G(-.16 - .03 * k, .05, .05 + .06 * k + w * .1), c if k < 4 else "#FFFFFF", flag=TANPA_GARIS)
    s.goyang.append(("fungsi", f))


def jemuran(s, x0, x1, y, z, warna_=("#C8402F", "#2F6FA8", "#F2D06A", "#2E8B47", "#F4F1E6", "#8A5AA6"), tiang=True, kuat=1.):
    """Tali jemuran dengan baju, sarung dan handuk yang bergoyang pelan."""
    if tiang:
        for x in (x0, x1): s.t(x, 0, z, .025, .025, y + .1, "#8F8778")
    s.kabel((x0, y, z), (x1, y, z), .08, .006); n = max(3, int(abs(x1 - x0) / .5)); r = np.random.default_rng(int(abs(x0 * 7 + z * 13)))
    bj = [(x0 + (x1 - x0) * (i + .5) / n + r.normal(0, .04), .28 + .2 * r.random(), .35 + .25 * r.random(), warna_[i % len(warna_)], int(r.integers(3))) for i in range(n)]
    def f(A, t):
        for k, (x, w, h, c, j) in enumerate(bj):
            yy = y - .08 * 4 * ((x - x0) / (x1 - x0)) * (1 - (x - x0) / (x1 - x0)); q = kuat * (.07 * math.sin(t * 1.2 + k * 1.7) + .03 * math.sin(t * .5 + k))
            M = G(x, yy, z) @ RX(q)
            if j == 0: A.tambah(kotak(round(w, 3), round(h, 3), .012, .01), M @ G(0, -h / 2, 0), c); A.tambah(kotak(round(w * 1.5, 3), .08, .013), M @ G(0, -.04, 0), c)
            elif j == 1: A.tambah(kotak(round(w * 1.2, 3), round(h * 1.3, 3), .01), M @ G(0, -h * .65, 0), c, c2=_gelap(c, .55), pola=1, skala=5)
            else: A.tambah(kotak(round(w * .8, 3), round(h * 1.1, 3), .014, .01), M @ G(0, -h * .55, 0), c, c2=terang_(c, .5), pola=21, skala=6)
            A.tambah(kotak(.02, .04, .02), M @ G(-w * .3, 0, 0), "#E9E2D0", flag=TANPA_BAYANG); A.tambah(kotak(.02, .04, .02), M @ G(w * .3, 0, 0), "#E9E2D0", flag=TANPA_BAYANG)
    s.goyang.append(("fungsi", f))


def pisang(s, x, z, h=2.2, ph=0.):
    """Pohon pisang dengan daun lebar yang melambai pelan."""
    s.t(x, 0, z, .09, .07, h * .6, "#7C8A4A")
    def f(A, t):
        for k in range(7):
            a = k * .9 + ph; g = .08 * math.sin(t * .8 + k * 1.3 + ph)
            A.tambah(bola(.16, .62, .015, 10, 8), G(x, h * .58, z) @ RY(a) @ RX(.75 + .18 * (k % 3) + g) @ G(0, .5, 0), "#4E9A3E" if k % 2 else "#6AAE4A", c2="#3E7A30", pola=19, skala=2)
    s.goyang.append(("fungsi", f))


def sangkar(s, x, y, z):
    """Sangkar burung gantung yang berayun pelan, burungnya menoleh."""
    def f(A, t):
        q = .05 * math.sin(t * 1.1); M = G(x, y, z) @ RZ(q); A.tambah(tabung(.006, .006, .3, 6), M @ G(0, -.02, 0), "#3A3632", flag=TANPA_BAYANG)
        A.tambah(tabung(.15, .15, .03, 16), M @ G(0, -.4, 0), "#8E5E34")
        for i in range(10): a = i * .628; A.tambah(tabung(.004, .004, .32, 4), M @ G(.14 * math.cos(a), -.38, .14 * math.sin(a)), "#C9A06A", flag=TANPA_BAYANG | TANPA_GARIS)
        A.tambah(bola(.15, .07, .15, 14, 6), M @ G(0, -.06, 0), "#8E5E34"); A.tambah(bola(.04, .05, .035), M @ G(0, -.3, 0), "#F2C23A")
        A.tambah(bola(.028, .028, .028), M @ G(0, -.24, .01) @ RY(.8 * math.sin(t * 2.3)), "#F2C23A")
    s.goyang.append(("fungsi", f))


def renteng(s, x, y, z, n=4, ry=0.):
    """Untaian sachet kopi dan sampo yang digantung, ikut bergoyang."""
    wr = ("#C8402F", "#2E6FB8", "#E8B23A", "#2E8B47", "#7A3A24", "#E87AA0")
    def f(A, t):
        for i in range(n):
            q = .06 * math.sin(t * 1.1 + i * 1.9)
            for j in range(6): A.tambah(kotak(.09, .12, .006), G(x, y, z) @ RY(ry) @ G((i - n / 2) * .13, 0, 0) @ RX(q) @ G(0, -.07 - j * .125, 0), wr[(i + j // 2) % 6], c2="#F4F1E6", pola=21, skala=14, flag=TANPA_BAYANG)
    s.goyang.append(("fungsi", f))


def daun_got(s, x, z0, z1, n=6):
    """Air got mengalir pelan: daun kecil hanyut."""
    L = z1 - z0
    def f(A, t):
        for k in range(n):
            z = z0 + ((k / n + t * .06) % 1) * L; A.tambah(bola(.035, .006, .02, 8, 4), G(x + .05 * math.sin(k * 3 + t), .005, z) @ RY(k + t * .3), ("#C9A040", "#7A9A3A", "#B86A2A")[k % 3], flag=TANPA_BAYANG)
    s.goyang.append(("fungsi", f))


def pigura(s, x, y, z, w, h, isi, latar, tinta, ry=0.):
    M = G(x, y, z) @ RY(ry); s.A.tambah(kotak(w + .06, h + .06, .03), M, "#6E4220", flag=TANPA_BAYANG); s.p(x + .016 * math.sin(ry), y, z + .016 * math.cos(ry), w, h, isi, ry, latar=latar, tinta=tinta)


def galon(s, x, z, y=0.):
    s.k(x, y + .25, z, .3, .5, .3, "#E9E4D8", .03); s.t(x, y + .5, z, .13, .14, .32, "#8FC8E0", alfa=.8, kilap=.6); s.t(x, y + .82, z, .04, .05, .04, "#2E6FB8")


def kursi_plastik(s, x, z, c="#C8402F", ry=0.):
    M = G(x, 0, z) @ RY(ry); T = lambda m, a: s.A.tambah(m, M @ a, c, kilap=.3)
    T(kotak(.42, .04, .40, .015), G(0, .42, 0)); T(kotak(.40, .34, .03, .03), G(0, .62, -.19) @ RX(-.12))
    for a in (-.17, .17):
        for b in (-.16, .16): T(tabung(.018, .024, .42, 8), G(a, 0, b))


def ember(s, x, z, c="#2E6FB8"): s.t(x, 0, z, .12, .15, .26, c, kilap=.3); s.A.tambah(cincin(.13, .006, 16, 4), G(x, .3, z) @ RX(.4), "#3A3632")


def sandal(s, x, z, c="#2E6FB8", ry=0.):
    for a in (-.06, .06): s.A.tambah(kotak(.09, .02, .24, .03, 2), G(x + a, .01, z) @ RY(ry + a), c); s.A.tambah(kotak(.07, .02, .01), G(x + a, .035, z + .04) @ RY(ry), "#F4F1E6")


def rumah_baru(s, x, z, w, d, h, c, ry=0., atap="#A8462A", teras=True, pintu_c="#7A4A20", jendela_c="#3E5A62", tanam=True):
    """Rumah kampung baru: dinding bata dicat, kusen putih, teralis, talang, plang nomor, kadang pot di depan."""
    M = G(x, 0, z) @ RY(ry); T = lambda m, a, col, **kw: s.A.tambah(m, M @ a, col, **kw)
    T(kotak(w, h, d), G(0, h / 2, 0), c, pola=20, skala=1.6); T(kotak(w + .04, .32, d + .04), G(0, .16, 0), _gelap(c, .78))
    for sg in (-1, 1): T(kotak(w + .6, .06, d * .62), G(0, h + .24, sg * d * .27) @ RX(sg * .36), atap, pola=11, skala=7)
    T(kotak(w + .62, .1, .12), G(0, h + .02, d / 2 + .28), "#8F8778")
    a0 = -w / 2 + .75
    for k, a in enumerate(np.arange(a0, w / 2 - .5, 1.3)):
        if k == 1 and teras: T(kotak(.9, 1.9, .06), G(a, .95, d / 2 + .005), "#F1ECE0"); T(kotak(.78, 1.84, .07), G(a, .92, d / 2 + .01), pintu_c); T(bola(.03, .03, .03), G(a + .3, .95, d / 2 + .05), "#D9A93A"); continue
        T(kotak(.7, .78, .05), G(a, h * .56, d / 2 + .01), "#F1ECE0"); T(kotak(.6, .68, .06), G(a, h * .56, d / 2 + .013), jendela_c, kilap=.4)
        for b in np.linspace(-.25, .25, 5): T(kotak(.012, .66, .012), G(a + b, h * .56, d / 2 + .05), "#2B2726", flag=TANPA_BAYANG)
        T(kotak(.62, .5, .02), G(a - .12, h * .58, d / 2 + .04), ("#E8C87A", "#C8D8E8", "#F2B8A8")[k % 3], c2="#F4F1E6", pola=14, skala=4, flag=TANPA_BAYANG)
    T(kotak(.2, .12, .02), G(w / 2 - .3, h * .82, d / 2 + .02), "#2F4C8C", flag=TANPA_BAYANG)


def motor(s, x, z, c, ry=0.):
    """Motor bebek terparkir dengan standar samping."""
    M = G(x, 0, z) @ RY(ry) @ RZ(.06); T = lambda m, a, col, **kw: s.A.tambah(m, M @ a, col, **kw)
    for b in (-.5, .5): T(tabung(.22, .22, .08, 18), G(-.04, .22, b) @ RZ(-np.pi / 2), "#26211F"); T(tabung(.12, .12, .09, 14), G(-.045, .22, b) @ RZ(-np.pi / 2), "#BFBAB2")
    T(kotak(.24, .3, .7, .08, 3), G(0, .5, -.25), c, kilap=.5); T(kotak(.26, .08, .66, .03, 2), G(0, .72, -.22), "#1E1A1A"); T(kotak(.18, .06, .42, .02), G(0, .3, .1), "#3A3632")
    T(kotak(.3, .55, .12, .05, 2), G(0, .55, .38) @ RX(-.25), c, kilap=.5); T(kotak(.6, .035, .035, .015), G(0, .9, .32), "#2A2523"); T(bola(.07, .06, .05), G(0, .82, .46), "#F4F0DC")
    T(kotak(.2, .05, .2), G(0, .97, .27), "#2A2523"); [T(bola(.035, .03, .03), G(a, .99, .3), "#B9B4AA") for a in (-.12, .12)]


# ---------------- RM5 dapur ramai
def RM5(s, malam=False):
    s.ruang(6.6, 7, 2.9, "#E6D2A6", "#E9DCC0", 6, 1.3, plafon="#D8CFB8")
    # dinding belakang: meja dapur, keramik, kompor, rak, jendela
    s.b(-.3, 1.2, -2.585, 3.6, .8, "#CFE6E8", c2="#F4F1E6", pola=7, skala=9, flag=TANPA_BAYANG)
    s.k(-.3, .42, -2.3, 3.6, .84, .56, "#D9C49A"); s.k(-.3, .87, -2.3, 3.7, .06, .62, "#7E5636", .01, pola=9, skala=3)
    for a in (-1.6, -.75, .1, .95): s.k(a, .42, -2.01, .8, .7, .02, "#C8B184", flag=TANPA_BAYANG); s.k(a + .3, .62, -1.99, .1, .03, .03, "#3A3632")
    s.k(-1.4, .94, -2.3, .7, .08, .45, "#2A2A2E", .01); [s.t(-1.4 + a, .98, -2.3, .1, .1, .02, "#4A4A4E") for a in (-.18, .18)]
    s.A.tambah(tabung(.2, .12, .1, 22), G(-1.58, 1.0, -2.3), "#3A3A3E", kilap=.5); s.t(-1.22, 1.0, -2.3, .14, .14, .2, "#C9CED0", kilap=.6); s.t(-1.22, 1.2, -2.3, .145, .145, .02, "#9AA0A4"); s.uap.append((-1.22, 1.24, -2.3))
    s.k(.3, .9, -2.3, .6, .06, .45, "#C9CED0", .02, kilap=.6); s.t(.3, .93, -2.48, .015, .015, .3, "#B9BDC0")
    s.t(1.0, .9, -2.35, .14, .15, .2, "#F4F1E6"); s.t(1.0, 1.1, -2.35, .12, .12, .04, "#E87AA0"); s.k(1.5, .98, -2.35, .28, .16, .28, "#E9E4D8", .03)
    for i, c in enumerate(("#C8402F", "#E8B23A", "#2E8B47", "#F4F1E6", "#7A3A24")): s.t(-.1 + i * .13, .9, -2.45, .04, .045, .12 + .03 * (i % 2), c)
    s.jendela(.3, 1.85, -2.58, 1.2, .8, 0, "teralis", luar="#1E2448" if malam else "#BEE0EE")
    gorden_hidup(s, -.45, 1.4, -2.48, .34, .95, "#E8B85A", "#8E6A2A", 0, .5); gorden_hidup(s, 1.05, 1.4, -2.48, .34, .95, "#E8B85A", "#8E6A2A", 0, .5)
    s.k(-1.55, 1.85, -2.48, 1.0, .04, .24, KAYU2)
    for i, (a, c) in enumerate(((-1.95, "#D9642B"), (-1.75, "#2F6FA8"), (-1.55, "#E9C13A"), (-1.35, "#F4F1E6"), (-1.15, "#2E8B47"))): s.t(a, 1.87, -2.48, .055, .055, .12 + .04 * (i % 2), c)
    for i in range(3): s.A.tambah(tabung(.13 - i * .02, .13 - i * .02, .02, 18), G(-1.0 - i * .25, 1.55, -2.57) @ RX(np.pi / 2), ("#3A3A3E", "#8A8E90", "#3A3A3E")[i], kilap=.4)
    # kiri: kulkas, lemari makan, galon
    s.k(-2.85, .85, -2.15, .7, 1.7, .62, "#E8E6DE", .04, kilap=.3); s.k(-2.85, 1.25, -1.83, .66, .02, .02, "#B9BDC0"); s.k(-2.55, 1.0, -1.83, .03, .35, .03, "#9AA0A4")
    s.p(-2.95, 1.42, -1.83, .3, .22, "JADWAL\nPIKET", latar="#F4EBD2", tinta="#B02A1E"); s.k(-2.75, 1.75, -1.83, .05, .05, .01, "#E87A6A"); s.k(-2.95, 1.1, -1.83, .07, .05, .01, "#5AB0E0")
    s.t(-2.85, 1.7, -2.15, .12, .1, .14, "#C8402F"); s.bl(-2.85, 1.86, -2.15, .1, .05, .1, "#E8B23A")
    galon(s, -2.95, -1.2); s.k(-3.25, 1.6, -.2, .08, 1.0, 1.5, "#F4F1E6")
    s.jendela(-3.28, 1.6, .4, 1.4, 1.0, np.pi / 2, "teralis", luar="#1E2448" if malam else "#BEE0EE")
    gorden_hidup(s, -3.18, .75, -.5, .38, 1.55, "#C9A84A", "#6E5F22", np.pi / 2, .5); gorden_hidup(s, -3.18, .75, 1.3, .38, 1.55, "#C9A84A", "#6E5F22", np.pi / 2, .5)
    if not malam:
        sinar(s, [(-3.2, 2.05, -.25), (-3.2, 2.05, 1.05), (-3.2, 1.15, 1.05), (-3.2, 1.15, -.25)], [(-.9, .01, .2), (-.9, .01, 1.6), (-2.4, .01, 1.6), (-2.4, .01, .2)], .2)
        tambal(s, -1.6, .9, 1.4, 1.3, alfa=.42)
    tanaman(s, -3.1, -.9, 0., .9, "#4C9A3E", "#B5562F")
    # kanan: pintu belakang, kalender, jam, rak piring, keranjang
    s.pintu(3.26, -1.6, -np.pi / 2, c="#8BA3AF"); s.p(3.27, 1.7, -.2, .42, .56, "DESEMBER\n2026", -np.pi / 2, latar="#F4EBD2", tinta="#B02A1E"); s.jam(3.27, 2.3, .6, .16)
    s.k(3.05, .6, .9, .36, 1.2, .9, "#8E5E34"); [s.k(3.03, .2 + .38 * j, .9, .34, .03, .86, "#6E4220") for j in range(4)]
    for j in range(3):
        for i in range(5): s.A.tambah(tabung(.1, .1, .01, 16), G(3.0, .33 + .38 * j, .55 + i * .17) @ RZ(np.pi / 2) @ RX(.1), ("#F4F1E6", "#CFE6E8", "#F2D06A")[j], flag=TANPA_GARIS)
    s.t(2.9, 0, 2.0, .2, .16, .22, "#C99A5A", pola=12, skala=8); [s.bl(2.9 + a, .26, 2.0 + b, .07, .06, .07, c) for a, b, c in ((-.06, 0, "#2E8B47"), (.06, .04, "#C8402F"), (0, -.07, "#E8B23A"))]
    ember(s, 2.95, 2.6, "#2E8B47")
    # meja makan di tengah (z -0,95) dengan taplak, tudung saji, piring, toples kerupuk
    s.k(0, .66, -.95, 1.6, .05, .9, KAYU, pola=9, skala=2.5); s.k(0, .69, -.95, 1.66, .02, .96, "#E8D8B0", c2="#C8402F", pola=7, skala=7)
    for a in (-.7, .7):
        for b in (-1.32, -.58): s.k(a, .33, b, .06, .66, .06, KAYU2)
    s.kursi(-1.15, -.95, KAYU, np.pi / 2, KAYU2); s.kursi(1.15, -.95, KAYU, -np.pi / 2, KAYU2); s.kursi(0, -1.65, KAYU, 0, KAYU2)
    s.A.tambah(bola(.3, .2, .3, 18, 8), G(-.35, .7, -1.05) @ S(1, 1, 1), "#C8402F", c2="#E8B23A", pola=12, skala=14)
    for a, b in ((.3, -.7), (-.4, -.65), (.45, -1.2)): s.t(a, .7, b, .12, .12, .015, "#F4F1E6"); s.t(a, .715, b, .08, .08, .01, ("#E8B23A", "#2E8B47", "#C8402F")[int(a * 10) % 3])
    s.t(.05, .7, -1.2, .08, .08, .2, "#DCEAE8", alfa=.6, kilap=.6); s.t(.05, .9, -1.2, .085, .085, .03, "#C8321F"); [s.bl(.05 + .02 * k, .75 + .04 * k, -1.2, .05, .02, .04, "#F2D06A") for k in range(3)]
    s.t(.6, .7, -.95, .045, .05, .11, "#7AC8D8", alfa=.7); s.t(-.6, .7, -.85, .045, .05, .11, "#7AC8D8", alfa=.7)
    # lampu gantung di atas meja (sumber cahaya utama malam), lampu kecil di atas kompor
    lampu_gantung(s, 0, 1.95, -.95, "#2F6B4C", .85); lampu_dinding(s, -1.4, 2.25, -2.55, 0)
    kucing(s, 1.9, -1.9, -.6, "#E39A4A")
    s.figuran = [("Warga Bi Enok", -1.4, -1.75, 180, "masak", False)]


# ---------------- RM6 ruang tamu ramai
def RM6(s, malam=False):
    s.ruang(6.6, 7, 2.9, "#A8C8A4", "#E6D8BC", 6, 1.3, plafon="#D8CFB8", bawah="#8DAE8A", tb=.9)
    g = "#7E2A2E"; s.k(-.35, .30, -2.05, 2.5, .32, .85, g, .06, c2="#6A2226", pola=7, skala=18); s.k(-.35, .72, -2.38, 2.5, .62, .24, g, .08, c2="#6A2226", pola=7, skala=18)
    for a in (-1.68, .98): s.k(a, .45, -2.05, .22, .62, .88, g, .08)
    for a, c in ((-1.15, "#E8B23A"), (.45, "#2F6FA8")): s.k(a, .62, -2.22, .42, .38, .14, c, .06, c2="#F4F1E6", pola=4, skala=5, rx=-.2)
    s.k(-.35, .48, -1.62, .3, .02, .25, "#F4F1E6", flag=TANPA_BAYANG)
    kucing(s, -1.66, -2.05, np.pi / 2, "#5A4A40")
    s.k(-.3, .82, -2.5, 3.0, .06, .02, "#F4F1E6", flag=TANPA_BAYANG)
    pigura(s, -1.25, 1.75, -2.57, .62, .44, "KELUARGA\nBAHAGIA", "#E8D8B0", "#6E4220"); pigura(s, -.2, 1.85, -2.57, .5, .6, "LEBARAN\n2026", "#2E6B4C", "#F4EBD2"); pigura(s, .7, 1.75, -2.57, .44, .34, "WISUDA", "#F4EBD2", "#2A4C9A")
    s.jam(-.2, 2.45, -2.58, .17, "#6E4220")
    s.jendela(1.9, 1.65, -2.58, 1.3, 1.15, 0, "teralis", luar="#1E2448" if malam else "#BEE0EE")
    gorden_hidup(s, 1.1, .8, -2.48, .4, 1.75, "#8E5A2C", "#D9B06A", 0, .6); gorden_hidup(s, 2.7, .8, -2.48, .4, 1.75, "#8E5A2C", "#D9B06A", 0, .6)
    if not malam:
        sinar(s, [(1.3, 2.2, -2.55), (2.5, 2.2, -2.55), (2.5, 1.1, -2.55), (1.3, 1.1, -2.55)], [(2.3, .01, -.4), (3.2, .01, -.4), (3.2, .01, 1.2), (1.6, .01, 1.2)], .18)
        tambal(s, 2.3, .4, 1.2, 1.4, alfa=.4)
    # meja tamu, toples kue, gelas teh, asbak hias, karpet
    s.k(-.35, .004, -.9, 2.8, .012, 1.9, "#A93A2C", c2="#E8C87A", pola=3, skala=3, flag=TANPA_BAYANG)
    s.k(-.35, .40, -.95, 1.2, .04, .6, "#5A3418", .01, pola=9, skala=2.5); s.k(-.35, .42, -.95, 1.1, .01, .5, "#CFE8EE", alfa=.5, flag=TANPA_BAYANG)
    [s.k(-.35 + a, .2, -.95 + b, .05, .4, .05, "#4A2A12") for a in (-.54, .54) for b in (-.25, .25)]
    for k, (a, c) in enumerate(((-.7, "#E8B23A"), (-.45, "#C8402F"), (-.2, "#F4F1E6"))): s.t(a, .42, -1.0, .07, .07, .14, "#E8F2F2", alfa=.55, kilap=.6); s.t(a, .56, -1.0, .075, .075, .03, c); s.bl(a, .46, -1.0, .05, .03, .05, ("#D8922F", "#F2D06A", "#8E5A2C")[k])
    for a in (.05, .2): s.t(a, .42, -.8, .04, .045, .1, "#C97F57"); s.t(a, .52, -.8, .05, .05, .01, "#F4F1E6")
    # kanan: bufet, TV, lemari pajangan, kipas berdiri
    s.k(3.0, .35, .2, .5, .7, 1.6, "#6E4220", .01); [s.k(2.74, .35, .2 + a, .02, .6, .7, "#5A3418") for a in (-.4, .4)]
    tv(s, 3.12, 1.0, .2, -np.pi / 2); s.t(3.0, .7, -.55, .08, .1, .3, "#2E6B8E", kilap=.5); s.bl(3.0, 1.05, -.55, .1, .1, .1, "#E8B23A")
    s.k(3.0, 1.0, 1.7, .5, 2.0, 1.1, "#7A4A24", .01); s.k(2.74, 1.05, 1.7, .02, 1.8, 1.0, "#CFE8EE", alfa=.3, flag=TANPA_BAYANG | TANPA_GARIS)
    for j in range(3):
        for i in range(3): s.A.tambah(tabung(.12, .12, .01, 16), G(2.9, .55 + .5 * j, 1.4 + i * .3) @ RZ(np.pi / 2), ("#F4F1E6", "#CFE6E8", "#E8B23A")[(i + j) % 3])
    kipas_berdiri(s, 2.5, -1.7, -.6)
    # kiri: pintu depan, sandal, rak sepatu, tanaman
    s.pintu(-3.26, .6, np.pi / 2, c="#7A4A20"); s.k(-3.0, .01, .6, .5, .01, .9, "#7A5A3A", flag=TANPA_BAYANG)
    sandal(s, -2.8, 1.4, "#2E6FB8", .3); sandal(s, -2.75, 1.85, "#C8402F", -.2)
    tanaman(s, -2.9, -1.95, 0., 1.2, "#3E8F44", "#C86A3A"); tanaman(s, -2.9, 2.4, 0., .9, "#5AAF50", "#B5562F")
    poster(s, -3.27, 1.85, -.7, .6, .44, "RUMAH\nKITA", "#F4EBD2", "#2E6B3C", np.pi / 2)
    lampu_gantung(s, -.35, 2.15, -.95, "#C9A04A", .7)
    s.figuran = [("Warga Aki Jaja", 1.9, -1.35, -40, "dengar", True)]


# ---------------- RM7 kamar ramai
def RM7(s, malam=False):
    s.ruang(5.6, 6.6, 2.8, "#C8C4D8", "#D9C29A", 9, 1.6, plafon="#D8D2C4")
    s.k(-1.35, .25, -1.75, 1.4, .24, 1.75, "#7A4A24", .02); s.k(-1.35, .44, -1.72, 1.32, .18, 1.66, "#F1ECE0", .05)
    s.k(-1.35, .53, -1.4, 1.36, .1, 1.0, "#E8B23A", .04, c2="#2F6FA8", pola=4, skala=4); s.k(-1.35, .6, -2.28, .85, .14, .36, "#F4F1E8", .06); s.k(-1.35, .64, -2.6, 1.46, .9, .07, "#6E4220", .02)
    s.k(-.9, .64, -1.05, .35, .1, .25, "#C8402F", .04)
    s.jendela(1.1, 1.65, -2.58, 1.2, 1.1, 0, "teralis", luar="#1E2448" if malam else "#BEE0EE")
    gorden_hidup(s, .32, .8, -2.48, .38, 1.7, "#2E4C7E", "#E4D3A4", 0, .5); gorden_hidup(s, 1.88, .8, -2.48, .38, 1.7, "#2E4C7E", "#E4D3A4", 0, .5)
    if not malam:
        sinar(s, [(.55, 2.2, -2.55), (1.65, 2.2, -2.55), (1.65, 1.1, -2.55), (.55, 1.1, -2.55)], [(1.0, .01, -.3), (2.2, .01, -.3), (2.2, .01, 1.1), (.8, .01, 1.1)], .2)
        tambal(s, 1.5, .4, 1.3, 1.4, alfa=.42)
    s.p(-1.8, 1.9, -2.58, .62, .82, "JUARA\nKELAS\nTAHUN INI", latar="#3A2A5E", tinta="#F0C94A"); s.p(-.9, 1.85, -2.58, .5, .66, "SEPAK\nBOLA", latar="#2E8B47", tinta="#F4F1E6")
    s.A.tambah(bola(.17, .26, .05, 16, 10), G(-.25, 1.45, -2.55), "#B5622F"); s.k(-.25, 1.85, -2.55, .05, .6, .03, "#6E4220"); s.A.tambah(cincin(.05, .008, 12, 4), G(-.25, 1.45, -2.5), "#2A2420")
    # meja belajar dengan lampu belajar menyala, buku, kipas angin kecil
    s.meja(2.1, -1.05, 1.1, .55, .72, "#B98046", "#2C2624", -np.pi / 2); s.kursi(1.6, -1.05, "#2F6FA8", np.pi / 2)
    for k in range(5): s.k(2.25, .77 + k * .035, -1.35 + .01 * k, .3, .03, .22, ("#C8402F", "#2F6FA8", "#2E8B47", "#E8B23A", "#7A5AA6")[k], ry=.1 * (-1) ** k)
    s.k(2.1, .755, -.9, .3, .01, .22, "#F4F1E6", flag=TANPA_BAYANG); s.t(2.3, .745, -.7, .04, .04, .13, "#E87AA0")
    s.t(2.4, .745, -1.1, .07, .08, .03, "#3A3632"); s.k(2.4, .95, -1.1, .02, .38, .02, "#3A3632", rz=.2); s.A.tambah(tabung(.09, .03, .12, 14), G(2.32, 1.13, -1.0) @ RX(.6), "#E8B23A")
    s.bl(2.3, 1.08, -.97, .035, .035, .035, "#FFF4C8", flag=NYALA)
    s.k(2.6, 1.5, -1.05, .05, .5, .9, "#7A4A24"); [s.k(2.55, 1.3 + .25 * j, -1.05, .2, .02, .85, "#7A4A24") for j in range(2)]
    for i in range(6): s.k(2.52, 1.42, -1.4 + i * .13, .16, .22, .08, ("#2F6FA8", "#C8402F", "#E8B23A", "#2E8B47", "#7A5AA6", "#F4F1E6")[i])
    # lemari pakaian kiri, tas, sepatu, handuk di pintu, jemuran kecil
    s.k(-2.5, 1.0, .2, .55, 2.0, 1.2, "#8E5E34", .01); s.k(-2.22, 1.0, .2, .02, 1.9, .02, "#5A3418"); [s.k(-2.21, 1.0, .2 + a, .03, .12, .03, "#D9A93A") for a in (-.08, .08)]
    s.k(-2.2, 1.25, .2, .02, .22, .16, "#C8D8E8", flag=TANPA_BAYANG); s.p(-2.19, 1.6, -.15, .26, .3, "ARGA", np.pi / 2, latar="#E87A6A", tinta="#F4F1E6")
    s.k(-2.4, .2, 1.3, .32, .4, .16, "#2B4C8C", .05); s.k(-2.4, .14, 1.43, .26, .16, .04, "#24406E")
    for a in (-.1, .1): s.k(-1.9 + a, .05, 1.9, .09, .1, .22, "#26211F", .03); s.k(-1.9 + a, .08, 1.85, .085, .04, .08, "#F4F1E6")
    s.pintu(2.76, 1.4, -np.pi / 2, c="#8BA3AF")
    s.goyang.append(("fungsi", lambda A, t: A.tambah(kotak(.02, .7, .36, .01), G(2.65, 1.75, 1.75) @ RX(.03 * math.sin(t * .9)) @ G(0, -.35, 0), "#E87AA0", c2="#F4F1E6", pola=21, skala=6)))
    s.k(.6, .006, -.5, 1.8, .012, 1.2, "#C9A040", c2="#2E6B4C", pola=4, skala=3, flag=TANPA_BAYANG)
    kipas_berdiri(s, -2.4, -1.0, .6, "#E87A6A")
    lampu_gantung(s, .2, 2.3, -.2, "#E8E2D4", .45); lampu_dinding(s, -.6, 1.9, -2.56, 0)
    kucing(s, -1.0, -1.7, .3, "#F4F1E6")
    s.figuran = []


# ---------------- RM8 teras ramai
def RM8(s, malam=False):
    s.k(0, -.022, .6, 7.4, .04, 6.6, "#C8432A", c2="#EFE2BC", pola=8, skala=4.4, flag=TANPA_BAYANG); s.k(0, -.12, 4.6, 12, .04, 2.6, "#A89C88", pola=16, flag=TANPA_BAYANG)
    s.b(0, 1.5, -2.6, 7.4, 3.0, "#E8D2A4", pola=20, skala=1.6, flag=TANPA_BAYANG); s.k(0, .3, -2.58, 7.4, .6, .04, "#B9A884")
    s.pintu(1.4, -2.56, c="#6E4220"); s.p(1.4, 2.25, -2.55, .5, .18, "No. 17", latar="#2F4C8C")
    s.jendela(-1.4, 1.5, -2.58, 1.5, 1.1, 0, "teralis", luar="#2A2E48" if malam else "#7F96A8"); s.jendela(2.9, 1.5, -2.58, .8, 1.1, 0, "teralis", luar="#2A2E48" if malam else "#7F96A8")
    s.A.tambah(kotak(1.4, 1.0, .02), G(-1.45, 1.5, -2.55), "#E8C87A", c2="#F4F1E6", pola=14, skala=4, flag=TANPA_BAYANG)
    s.k(0, 2.85, -1.6, 7.8, .1, 2.2, "#9A3A24", rx=-.14, pola=11, skala=7); s.k(0, 2.62, -.55, 7.8, .1, .12, "#8F8778")
    for a in (-3.4, 3.4): s.k(a, 1.3, .4, .22, 2.6, .22, "#F1ECE0"); s.k(a, .1, .4, .3, .2, .3, "#B9A884")
    # kursi rotan dan meja kecil dengan teh, kursi plastik hijau, sandal, keset
    for a in (-2.55, -1.35): s.k(a, .38, -1.9, .55, .06, .5, "#B98046", .02, c2="#8E5E34", pola=12, skala=10); s.k(a, .68, -2.13, .55, .55, .05, "#B98046", .02, c2="#8E5E34", pola=12, skala=10); [s.k(a + u, .18, -1.9 + v, .04, .38, .04, "#6E4220") for u in (-.23, .23) for v in (-.2, .2)]
    s.t(-1.95, 0, -1.95, .05, .05, .48, "#6E4220"); s.t(-1.95, .48, -1.95, .26, .26, .03, "#B98046"); s.t(-2.0, .51, -1.95, .04, .045, .1, "#C97F57"); s.t(-1.85, .51, -1.9, .04, .045, .1, "#C97F57"); s.t(-1.92, .51, -2.05, .09, .09, .015, "#F4F1E6")
    kursi_plastik(s, 2.55, -1.7, "#2E8B47", -.4)
    s.k(1.4, .005, -2.1, .7, .01, .4, "#7A5A3A", flag=TANPA_BAYANG); sandal(s, 1.15, -1.7, "#2E6FB8", .4); sandal(s, 1.7, -1.75, "#E8B23A", -.3); sandal(s, .85, -2.0, "#C8402F", .1)
    # pot bunga berjajar, sangkar burung, lampu teras
    for k, (x, z) in enumerate(((-3.1, -2.2), (-3.0, -1.3), (-3.1, 1.3), (3.05, -.8), (3.1, 1.6), (.4, -2.35))): tanaman(s, x, z, 0., .8 + .2 * (k % 3), ("#3E8F44", "#4C9A3E", "#5AAF50")[k % 3], ("#B5562F", "#C86A3A", "#7A8A9A")[k % 3])
    sangkar(s, -.4, 2.55, -1.95); bohlam(s, .5, 2.45, -1.55, .25)
    # sepeda dan motor di samping, jemuran di sisi kanan
    s.t(-3.0, .32, 2.5, .3, .3, .03, "#26211F", rz=np.pi / 2); s.t(-3.0, .32, 3.5, .3, .3, .03, "#26211F", rz=np.pi / 2); s.k(-3.0, .55, 3.0, .03, .03, .9, "#2E6FB8", rx=.3); s.k(-3.0, .75, 3.3, .03, .5, .03, "#2E6FB8")
    motor(s, 3.0, 2.6, "#C8402F", .1)
    jemuran(s, 3.7, 5.6, 1.7, -.6, kuat=.8)
    # rumah tetangga dan pagar di kejauhan
    rumah_baru(s, -6.8, -.5, 4.6, 5, 2.5, "#EFB9A0", np.pi / 2); rumah_baru(s, 7.2, -.5, 4.6, 5, 2.5, "#C8D8B8", -np.pi / 2, atap="#7A4A3A")
    for x in np.arange(-5.5, 5.6, .18): s.k(x, .6, 5.9, .03, 1.2, .03, "#2B2726", flag=TANPA_BAYANG)
    s.k(0, 1.22, 5.9, 11, .05, .05, "#2B2726")
    for x, z in ((-5.0, -4.5), (5.4, -4.0)): s.goyang.append(("fungsi", lambda A, t, x=x, z=z: _pohon_goyang(A, x, z, 3.4, t)))
    s.figuran = [("Warga Bu Tini", 5.4, -1.2, -110, "ngobrol", False), ("Warga Teh Ika", 4.8, -1.8, -60, "dengar", False)]


# ---------------- GG5 gang ramai
def GG5(s, malam=False):
    s.k(0, -.022, -8, 30, .04, 40, "#A99C88", pola=16, skala=1., flag=TANPA_BAYANG); s.k(0, -.018, -8, 3.6, .04, 40, "#B9AD9A", pola=15, skala=2.2, flag=TANPA_BAYANG)
    for i, (z, a, b) in enumerate(((-1.6, "#F0D8A8", "#C8D8E8"), (-7.4, "#D8C8E0", "#F2C8A8"), (-13.2, "#C8E0C0", "#F0D8A8"))):
        rumah_baru(s, -4.2, z, 5.4, 3.2, 2.4, a, np.pi / 2); rumah_baru(s, 4.3, z - 1.1, 5.4, 3.2, 2.4, b, -np.pi / 2, atap="#7A4A3A" if i % 2 else "#A8462A")
    s.k(-2.45, .38, -6, .14, .76, 18, "#E8DCC0"); s.k(2.55, .38, -6.5, .14, .76, 18, "#E8DCC0")
    s.got(-2.15, -6, 18); daun_got(s, -2.15, -14, 2)
    # pot berderet di tembok, sepeda, motor, kursi plastik, ember, gerobak
    for k, z in enumerate((-.6, -2.9, -4.4, -9.8, -11.6)): tanaman(s, -2.48, z, .76, .6, ("#3E8F44", "#5AAF50")[k % 2], ("#B5562F", "#7A8A9A")[k % 2])
    for k, z in enumerate((-1.8, -8.6)): tanaman(s, 2.6, z, .76, .55)
    motor(s, 2.0, -3.6, "#2F6FC8", .05); motor(s, 1.95, -10.4, "#E8E4DA", -.05)
    kursi_plastik(s, -1.95, -8.0, "#2E8B47", .8); kursi_plastik(s, -1.9, -8.7, "#C8402F", 1.6); ember(s, 2.25, -6.0, "#E8B23A")
    s.k(1.95, .45, -7.0, .5, .5, 1.0, "#5AA0C8", .02); s.k(1.95, .75, -7.0, .56, .04, 1.06, "#E8E4DA"); [s.t(1.95, .2, -7.0 + b, .18, .18, .05, "#26211F", rz=np.pi / 2) for b in (-.35,)]
    s.p(1.94, .48, -6.48, .45, .3, "ES\nKELAPA", np.pi, latar="#F4F1E6", tinta="#2E6B8E")
    # gapura dan spanduk RT, tiang listrik dan kabel kusut
    for a in (-1.9, 1.9): s.k(a, 1.4, -15.5, .3, 2.8, .3, "#E8E2D4"); s.k(a, 2.85, -15.5, .4, .1, .4, "#C8402F")
    s.k(0, 2.75, -15.5, 4.2, .4, .14, "#C8402F"); s.p(0, 2.75, -15.42, 3.8, .32, "GANG MELATI RT 03 / RW 05", latar="#C8402F", tinta="#F4F1E6")
    s.p(-2.5, 1.65, -3.6, .6, .3, "AWAS\nANAK-ANAK", np.pi / 2, latar="#E8B23A", tinta="#2A2018"); s.t(-2.45, .76, -3.6, .02, .02, .7, "#8F8778")
    s.tiang(2.2, -4.8); s.tiang(-2.3, -12.0, 4.0)
    for d in (-.4, 0, .4): s.kabel((2.2 + d, 3.85, -4.8), (-2.3 + d, 3.65, -12.0), .55)
    for d in (-.3, .3): s.kabel((2.2 + d, 3.85, -4.8), (3.4 + d, 2.4, -1.5), .25); s.kabel((2.2 + d, 3.6, -4.8), (4.0 + d, 2.4, -7.0), .2)
    jemuran(s, -3.0, -1.0, 2.25, -10.6, kuat=.8)
    for x, z, h in ((-3.0, -5.3, 3.4), (3.0, -12.5, 3.8), (-1.0, -20, 4.2)): s.goyang.append(("fungsi", lambda A, t, x=x, z=z, h=h: _pohon_goyang(A, x, z, h, t)))
    pisang(s, 3.3, -14.6, 2.3, 1.)
    rumah_baru(s, 0, -22, 12, 3, 2.5, "#EFE0B4", atap="#7A4A3A")
    kucing(s, -2.42, -5.4, 0, "#E39A4A"); s.k(-2.45, .76, -5.4, .14, .01, .5, "#E8DCC0")
    if malam:
        for z in (-4.8, -12.0): lampu_dinding(s, 2.2 - .15, 3.0, z + .15, 0)
    s.figuran = [("Warga Bu Tini", -1.55, -5.8, 60, "ngobrol", False), ("Warga Teh Ika", -.95, -6.3, -50, "dengar", False), ("Warga Ucup", .9, -9.0, 200, "diri", False),
                 ("Warga Neng Rara", 1.35, -9.4, 220, "ngobrol", False), ("Warga Pak Odang", -1.9, -8.35, 100, "dengar", True)]


# ---------------- GG6 pos ronda ramai
def GG6(s, malam=False):
    s.k(0, -.022, 0, 30, .04, 24, "#ADA08A", pola=16, skala=1.1, flag=TANPA_BAYANG); z = -2.3
    s.k(0, .08, z, 4.6, .16, 2.8, "#B9A884")
    s.b(0, 1.3, z - .9, 4.4, 2.4, "#E0B45A", c2="#B8883A", pola=12, skala=6, flag=TANPA_BAYANG); s.b(-2.18, 1.3, z, 1.8, 2.4, "#E0B45A", np.pi / 2, pola=12, skala=6, flag=TANPA_BAYANG)
    for a in (-2.15, 2.15):
        for b in (-.9, 1.25): s.k(a, 1.3, z + b, .13, 2.6, .13, "#5A3A20")
    s.k(0, 2.62, z + .2, 5.0, .05, 3.0, "#9A968C", rx=.10, c2="#A8602E", pola=11, skala=10); s.k(0, 2.5, z + 1.3, 4.5, .12, .12, "#5A3A20"); s.k(0, 2.5, z - .9, 4.5, .12, .12, "#5A3A20")
    # bale bambu (tempat duduk di [-1.3, -1.9]) dan meja kopi
    s.k(-1.0, .38, z + .35, 2.3, .06, .9, "#C9A06A", .01, c2="#8E6A3A", pola=12, skala=12); [s.k(-1.0 + a, .19, z + .35 + b, .07, .38, .07, "#7A5A30") for a in (-1.05, 1.05) for b in (-.38, .38)]
    s.k(-1.2, .42, z + .2, .9, .015, .6, "#A93A2C", c2="#E8C87A", pola=21, skala=12, flag=TANPA_BAYANG)
    s.k(1.0, .62, z + .55, 1.3, .05, .6, KAYU, .01, pola=9, skala=2.); [s.k(1.0 + a, .31, z + .55 + b, .06, .62, .06, KAYU2) for a in (-.58, .58) for b in (-.24, .24)]
    s.t(1.35, .645, z + .5, .08, .08, .28, "#C8402F", kilap=.4); s.t(1.35, .925, z + .5, .05, .04, .05, "#E8E2D4")
    for k, a in enumerate((.55, .75, .95)): s.t(a, .645, z + .68 - .05 * k, .04, .045, .1, "#C97F57", alfa=.85); s.t(a, .745, z + .68 - .05 * k, .035, .035, .005, "#3A2418")
    s.k(.8, .655, z + .38, .34, .015, .34, "#F4F1E6", c2="#2A2420", pola=7, skala=16); s.k(1.2, .68, z + .78, .22, .1, .12, "#2A2A2E", .01); s.t(1.27, .73, z + .78, .004, .004, .2, "#B9B4AA", rz=-.4)
    s.t(.35, .645, z + .55, .12, .14, .06, "#F4F1E6"); [s.bl(.35 + .05 * math.cos(i * 1.6), .72, z + .55 + .05 * math.sin(i * 1.6), .04, .02, .03, "#C88A3A") for i in range(5)]
    # papan jadwal ronda, kentongan, bendera kecil, kalender
    s.p(-.5, 1.75, z - .88, 1.2, .62, "JADWAL RONDA RT 03\nSen  Pak Odang   Rab  Kang Dadan\nSel  Aki Jaja   Kam  Pak RT", latar="#F4EBD2", tinta="#2A2018", sejajar="left", ukuran=30)
    s.k(-.5, 1.75, z - .9, 1.28, .7, .02, "#5A3A20")
    def kentong(A, t):
        q = .05 * math.sin(t * 1.0); M = G(1.75, 2.35, z + 1.2) @ RZ(q); A.tambah(tabung(.005, .005, .2, 6), M @ G(0, -.18, 0), "#3A3632", flag=TANPA_BAYANG)
        A.tambah(tabung(.085, .085, .55, 14), M @ G(0, -.75, 0), "#B5862F", c2="#8E5E24", pola=9, skala=6); A.tambah(kotak(.02, .3, .03), M @ G(0, -.48, .085), "#3A2418")
    s.goyang.append(("fungsi", kentong))
    s.p(1.1, 1.85, z - .88, .45, .55, "DESEMBER", latar="#F4F1E6", tinta="#B02A1E")
    # lampu: bohlam di bawah atap, pelita di meja (malam), petromaks digantung (malam)
    bohlam(s, -.4, 2.05, z + .3, .35, nyala=True)
    if malam: pelita(s, .6, .645, z + .4, 0.); petromaks(s, 1.4, 1.95, z + .9, 1.3)
    # sekitar: got di depan, sepeda biru, pohon pisang, rumah, tiang, jemuran, kucing
    s.got(0, z + 2.0, 8); daun_got(s, 0, -3.5, 3.5)
    s.k(0, .0, z + 2.0, 8, .03, .3, "#6E6670", flag=TANPA_BAYANG)
    s.t(2.9, .33, z + .5, .3, .3, .03, "#26211F", rz=np.pi / 2); s.t(2.9, .33, z + 1.5, .3, .3, .03, "#26211F", rz=np.pi / 2); s.k(2.9, .58, z + 1.0, .03, .03, .95, "#2E6FB8", rx=.25); s.k(2.9, .78, z + 1.35, .03, .55, .03, "#2E6FB8"); s.k(2.9, .82, z + .62, .2, .04, .26, "#26211F")
    pisang(s, -3.3, -4.6, 2.4, 0.); pisang(s, 3.6, -4.2, 2.1, 2.); pisang(s, -4.4, -2.0, 2.2, 4.)
    rumah_baru(s, -6.4, -2.8, 4.2, 3, 2.4, "#F0D8A8"); rumah_baru(s, 6.6, -2.8, 4.4, 3, 2.4, "#C8D8E8", atap="#7A4A3A")
    s.tiang(-2.8, 1.6); s.kabel((-2.8, 3.85, 1.6), (6, 3.6, -1.0), .5); s.kabel((-2.8, 3.6, 1.6), (-8, 3.4, -.8), .4)
    if malam: lampu_dinding(s, -2.8 + .15, 3.05, 1.6 - .15, np.pi * .75)
    jemuran(s, 4.6, 6.4, 1.7, -.2, kuat=.7)
    kucing(s, -2.6, -.9, .8, "#6E5A4A")
    for x, zz in ((-1.5, -6.5), (2.0, -7.0)): s.goyang.append(("fungsi", lambda A, t, x=x, zz=zz: _pohon_goyang(A, x, zz, 3.8, t)))
    s.figuran = [("Warga Pak Odang", -1.75, z + .6, 20, "ngobrol", True, dict(kursi=False)), ("Warga Kang Dadan", 1.55, z - .35, -25, "dengar", False)]


# ---------------- GG7 gang sempit ramai
def GG7(s, malam=False):
    s.k(0, -.022, -8, 30, .04, 40, "#A59C8C", pola=16, skala=1., flag=TANPA_BAYANG); s.k(0, -.016, -6, 1.6, .03, 22, "#BDB2A0", pola=15, skala=2.6, flag=TANPA_BAYANG)
    for z, a, b in ((-1.8, "#EFE4C8", "#C6D8BE"), (-7.6, "#D8C8E0", "#F2D8B0"), (-13.4, "#F2C8A8", "#C8E0E8")):
        rumah_baru(s, -3.7, z, 5.6, 2.8, 2.3, a, np.pi / 2, teras=False); rumah_baru(s, 3.7, z, 5.6, 2.8, 2.3, b, -np.pi / 2, atap="#7A4A3A")
    s.k(-2.2, .1, -8, .3, .2, 18, "#B9AD96"); s.k(2.2, .1, -8, .3, .2, 18, "#B9AD96")
    s.k(1.75, .02, -8, .35, .04, 16, "#4B4650", flag=TANPA_BAYANG); daun_got(s, 1.75, -15.5, -.5, 8)
    for k, z in enumerate((-.3, -1.4, -3.6, -5.2, -9.4, -11.0)): tanaman(s, -1.95 + (k % 2) * 3.9, z, 0., .7 + .15 * (k % 3), ("#3E8F44", "#5AAF50", "#4C9A3E")[k % 3], ("#B5562F", "#7A8A9A", "#C86A3A")[k % 3])
    for z, c in ((-2.6, "#2E6FB8"), (-6.8, "#E8B23A")): ember(s, 1.9, z, c)
    s.t(-1.9, .33, -4.5, .3, .3, .03, "#26211F", rz=np.pi / 2); s.t(-1.9, .33, -5.5, .3, .3, .03, "#26211F", rz=np.pi / 2); s.k(-1.9, .58, -5.0, .03, .03, .95, "#C8402F", rx=.25); s.k(-1.9, .78, -4.65, .03, .55, .03, "#C8402F")
    s.k(-.7, .005, -1.2, .7, .01, .45, "#D8432F", c2="#F3E3B0", pola=21, skala=10, flag=TANPA_BAYANG); sandal(s, -1.2, -.5, "#2E8B47", .3)
    for zz, y in ((-3.0, 2.15), (-8.2, 2.1), (-12.5, 2.05)): jemuran(s, -2.2, 2.2, y, zz, tiang=False, kuat=.8)
    s.p(2.22, 1.6, -4.2, .5, .32, "GANG\nSEMPIT", -np.pi / 2, latar="#2E6B3C", tinta="#F4F1E6")
    for k in range(4): s.kabel((-2.2, 2.6 + .1 * k, -1.0 - 3.5 * k), (2.2, 2.7, -2.5 - 3.5 * k), .15, .01)
    kucing(s, 2.0, -1.2, -.8, "#3A3632")
    s.goyang.append(("fungsi", lambda A, t: _pohon_goyang(A, 0, -20, 4.4, t)))
    lampu_dinding(s, -2.15, 2.3, -2.2, np.pi / 2, nyala=malam); lampu_dinding(s, 2.15, 2.3, -9.0, -np.pi / 2, nyala=malam)
    s.figuran = [("Warga Neng Rara", .4, -6.2, 190, "diri", False), ("Warga Bi Enok", -1.0, -9.8, 150, "pinggang", False)]


# ---------------- GG8 pinggir jalan ramai
def GG8(s, malam=False):
    s.k(0, -.022, -2, 40, .04, 5.4, "#CDBB98", pola=15, skala=1.6, flag=TANPA_BAYANG); s.k(0, -.05, 3.4, 40, .05, 5, "#4E4A48", pola=17, flag=TANPA_BAYANG)
    s.k(0, .04, .72, 40, .12, .16, "#E8E2D4", c2="#2A2626", pola=21, skala=1.2); s.k(0, -.02, 3.4, 40, .01, .1, "#F2EDE0", flag=TANPA_BAYANG)
    for x, c, at in ((-7.4, "#EFC888", "#A8462A"), (-1.6, "#F2D8B0", "#7A4A3A"), (4.4, "#D8C8E0", "#A8462A"), (10.2, "#C8E0C0", "#7A4A3A")): rumah_baru(s, x, -4.6, 5.4, 3, 2.4, c, 0, at)
    # warung kecil di kiri, gerobak bakso di kanan dengan uap, pohon, tiang, kabel
    s.k(-3.9, 1.1, -2.6, 2.4, 2.2, .6, "#E8C88A"); s.k(-3.9, 2.3, -2.1, 2.8, .08, 1.4, "#2E6FB8", rx=.12, pola=13, skala=8); s.p(-3.9, 1.95, -2.29, 2.0, .34, "WARUNG MAK IJAH", latar="#C8402F", tinta="#F4EBD2")
    s.k(-3.9, .5, -2.05, 2.2, 1.0, .4, "#CFE8EE", alfa=.45); renteng(s, -3.9, 1.75, -1.95, 6)
    for i in range(5): s.t(-4.7 + i * .38, 1.0, -2.05, .07, .07, .2, ("#E8B23A", "#C8402F", "#2E8B47", "#F4F1E6", "#2E6FB8")[i], alfa=.8)
    galon(s, -2.5, -2.0)
    s.k(3.2, .55, -1.35, 1.3, .9, .6, "#2E6FB8", .03); s.k(3.2, 1.05, -1.35, 1.36, .05, .66, "#E8E4DA"); s.k(3.2, 1.45, -1.35, 1.2, .7, .5, "#CFE8EE", alfa=.35, flag=TANPA_BAYANG); s.k(3.2, 1.82, -1.35, 1.4, .04, .7, "#C8402F")
    s.p(3.2, .65, -1.04, 1.0, .42, "BAKSO\nMANG ASEP", latar="#F4F1E6", tinta="#C8402F"); s.t(2.85, 1.08, -1.35, .16, .17, .26, "#B9BDC0", kilap=.6); s.uap.append((2.85, 1.36, -1.35))
    for b in (-.3, .3): s.t(3.2 + b * 2, .18, -1.0, .18, .18, .06, "#26211F", rz=np.pi / 2)
    kursi_plastik(s, 2.1, -.7, "#C8402F", .5); kursi_plastik(s, 4.3, -.6, "#2E6FB8", -.4)
    motor(s, -1.6, 2.3, "#2E2A2E", np.pi / 2 - .1); motor(s, 5.8, 1.9, "#E8E4DA", -np.pi / 2 + .1)
    for x in (1.9, -6.2): s.goyang.append(("fungsi", lambda A, t, x=x: _pohon_goyang(A, x, -2.5, 3.9, t)))
    s.tiang(-2.6, -1.8); s.tiang(7.6, -1.8)
    for d in (-.4, 0, .4): s.kabel((-2.6, 3.85 + d * .1, -1.8), (7.6, 3.85 + d * .1, -1.8), .55)
    s.k(-.4, 2.8, -1.85, .5, .04, .14, "#8F8778"); lampu_dinding(s, -2.6 + .3, 3.4, -1.75, 0, nyala=malam)
    s.goyang.append(("fungsi", lambda A, t: _bendera_jalan(A, t)))
    s.figuran = [("Warga Kang Dadan", 3.0, -1.95, 10, "ngobrol", False), ("Warga Pak Odang", 2.1, -.75, -150, "dengar", True, dict(kursi=False)), ("Warga Teh Ika", -3.4, -1.45, 160, "ngobrol", False),
                 ("Warga Ucup", -2.6, -1.4, -150, "dengar", False)]


def _bendera_jalan(A, t):
    """Umbul-umbul warna-warni di tali antartiang, melambai pelan."""
    for k in range(10):
        x = -2.4 + k * 1.0; y = 3.3 - .55 * 4 * ((x + 2.6) / 10.2) * (1 - (x + 2.6) / 10.2); q = .12 * math.sin(t * 1.4 + k * .9)
        A.tambah(poligon(((-.12, 0.), (.12, 0.), (0., -.3)), .006), G(x, y, -1.8) @ RX(q), ("#C8402F", "#F4F1E6", "#E8B23A", "#2E6FB8", "#2E8B47")[k % 5], flag=TANPA_BAYANG)


# ---------------- WR2 warung ramai
def WR2(s, malam=False):
    s.k(0, -.022, 0, 20, .04, 14, "#CBC2AE", pola=16, skala=1.1, flag=TANPA_BAYANG); s.k(0, .02, -1.6, 7.2, .04, 2.6, "#D8CCB0", pola=6, skala=2.2)
    s.b(0, 1.6, -3, 7.2, 3.2, "#E8D8B4", pola=20, skala=1.6, flag=TANPA_BAYANG); s.k(0, 1.2, -2.95, 2.6, 2.3, .06, "#9AA0A4", pola=13, skala=9)
    s.k(0, 2.9, -1.6, 7.6, .06, 3.0, "#2E6FB8", rx=.10, pola=13, skala=9); s.k(0, 2.62, -.15, 7.6, .26, .06, "#2E6FB8"); s.p(0, 2.62, -.11, 4.0, .24, "WARUNG BU IMAS  -  SERBA ADA", latar="#2E6FB8", tinta="#F4EBD2")
    for a in (-3.5, 3.5): s.t(a, 0, -.2, .05, .05, 2.6, "#8F8778")
    # meja warung (z -1,35): etalase kaca, toples kerupuk, renteng kopi, termos, kompor
    s.k(.2, .42, -1.35, 2.6, .84, .6, "#7A4A24", pola=9, skala=3); s.k(.2, .87, -1.35, 2.7, .05, .7, "#E8E2D4"); s.k(.2, .55, -1.04, 2.5, .5, .02, "#CFE8EE", alfa=.35, flag=TANPA_BAYANG)
    for i in range(6): s.k(-.9 + i * .44, .5, -1.25, .34, .03, .3, ("#E8B23A", "#C8402F", "#F4F1E6", "#2E8B47", "#E87AA0", "#D8922F")[i]); s.k(-.9 + i * .44, .38, -1.25, .3, .06, .26, ("#F2D06A", "#E87A6A", "#E8E2D4", "#8FD08A", "#F2A0B4", "#E8B23A")[i])
    for k, a in enumerate((-.8, -.45, -.1, .25)): s.t(a, .9, -1.45, .1, .1, .26, "#E8F2F2", alfa=.5, kilap=.6); s.t(a, 1.16, -1.45, .105, .105, .04, ("#C8402F", "#2E6FB8", "#E8B23A", "#2E8B47")[k]); [s.bl(a + .03 * math.cos(j), .96 + .05 * j, -1.45, .06, .02, .05, ("#F2D06A", "#E8E2D4", "#D8922F", "#F2A0B4")[k]) for j in range(3)]
    s.t(.8, .9, -1.5, .09, .09, .3, "#C8402F", kilap=.4); s.t(1.1, .9, -1.4, .04, .045, .1, "#C97F57"); s.t(1.22, .9, -1.45, .04, .045, .1, "#C97F57")
    s.k(1.2, .94, -1.75, .5, .08, .34, "#2A2A2E"); s.A.tambah(tabung(.17, .1, .08, 18), G(1.2, 1.0, -1.75), "#3A3A3E", kilap=.5); s.uap.append((1.2, 1.1, -1.75))
    renteng(s, -1.4, 2.4, -.35, 5); renteng(s, 1.6, 2.4, -.35, 4)
    # rak belakang penuh barang, kulkas minuman menyala, galon, krat botol
    s.k(-1.8, 1.0, -2.75, 1.6, 2.0, .4, "#8E5E34")
    for j in range(4):
        s.k(-1.8, .35 + .45 * j, -2.72, 1.56, .03, .38, "#6E4220")
        for i in range(7): s.k(-2.45 + i * .21, .47 + .45 * j, -2.68, .16, .2 + .04 * (i % 2), .16, ("#C8402F", "#2E6FB8", "#E8B23A", "#2E8B47", "#F4F1E6", "#7A3A24", "#E87AA0")[(i + j * 3) % 7])
    s.k(1.9, .9, -2.6, .8, 1.8, .6, "#C8402F", .04, kilap=.3); s.k(1.9, 1.0, -2.29, .66, 1.4, .02, "#DFF4F8", flag=NYALA, alfa=.85)
    for j in range(3):
        for i in range(4): s.t(1.66 + i * .16, .45 + .45 * j, -2.4, .04, .04, .22, ("#2E8B47", "#E8B23A", "#C8402F", "#2E6FB8")[(i + j) % 4], kilap=.5)
    s.p(1.9, 1.85, -2.28, .6, .14, "DINGIN", latar="#F4F1E6", tinta="#C8402F")
    galon(s, 2.8, -2.3); galon(s, 3.15, -2.1)
    s.k(-3.0, .18, -1.9, .5, .36, .36, "#E8B23A", .02); [s.t(-3.15 + .1 * i, .36, -1.9, .03, .03, .2, "#3E8F44", kilap=.5) for i in range(4)]
    # depan: bangku panjang, kursi plastik, motor, gerobak, spanduk, pohon
    s.k(-2.4, .4, -.2, 1.4, .05, .35, KAYU, pola=9, skala=2); [s.k(-2.4 + a, .2, -.2, .05, .4, .3, KAYU2) for a in (-.6, .6)]
    kursi_plastik(s, 2.6, -.4, "#2E8B47", -.6); kursi_plastik(s, 3.2, .2, "#C8402F", -1.1)
    motor(s, -3.8, 1.8, "#2F6FC8", .4); motor(s, 4.6, 1.2, "#2E2A2E", -.5)
    s.p(-3.5, 1.6, -2.95, .9, .5, "ADA\nPULSA &\nTOKEN", latar="#E8B23A", tinta="#2A2018")
    for x in (-5.6, 5.8): s.goyang.append(("fungsi", lambda A, t, x=x: _pohon_goyang(A, x, -3.4, 3.6, t)))
    rumah_baru(s, -8.6, -2.5, 4.4, 4, 2.5, "#EFC888", np.pi / 2); rumah_baru(s, 8.8, -2.5, 4.4, 4, 2.5, "#C8D8E8", -np.pi / 2, atap="#7A4A3A")
    bohlam(s, -.5, 2.3, -1.2, .35); bohlam(s, 1.0, 2.3, -1.9, .35)
    kucing(s, -2.0, -2.4, .5, "#E39A4A")
    s.figuran = [("Warga Bu Imas", .3, -2.05, 0, "ngobrol", False), ("Warga Ucup", -2.7, -.25, 20, "dengar", True, dict(kursi=False)), ("Warga Aki Jaja", 2.6, -.5, -40, "ngobrol", True, dict(kursi=False))]


KAMPUNG = ("RM5", "RM6", "RM7", "RM8", "GG5", "GG6", "GG7", "GG8", "WR2")
DALAM_KAMPUNG = ("RM5", "RM6", "RM7")


# ---------------- cahaya per lokasi dan waktu
def _kedip_minyak(lampu_i):
    """Terang lampu minyak ikut berkedip seperti apinya."""
    def f(c, t):
        L = [list(x) for x in c.get("lampu", [])]
        for i in lampu_i:
            if i < len(L):
                g = 1 + .14 * math.sin(t * 17) + .08 * math.sin(t * 29.3 + 1) + .05 * math.sin(t * 7.1); L[i][3:6] = [v * g for v in L[i][3:6]]
        c["lampu"] = [tuple(x) for x in L]
    return f


def _arah(dari, ke=(0, .8, .3)):
    v = np.array(dari, float) - np.array(ke, float); v /= np.linalg.norm(v); return tuple(float(x) for x in v)


def cahaya_kampung(kode, waktu, cah, st=None):
    w = waktu or "siang"; malam = w == "malam"
    cah.update(lembut=.012, ao=.6, pantul=.3, kilap_lantai=0., blur=1.8)
    if kode in DALAM_KAMPUNG:
        cah.update(kilap_lantai=.35, langit=4, jarak=60, jari=5.0)
        lp = {"RM5": (0, 1.92, -.95), "RM6": (-.35, 2.12, -.95), "RM7": (.2, 2.27, -.2)}[kode]
        jendela = {"RM5": (-.80, .50, .30), "RM6": (.40, .55, -.73), "RM7": (.35, .55, -.76)}[kode]
        lampu = [(*lp, .55, .40, .18, 4.2)] + ([(2.3, 1.08, -.97, .30, .22, .10, 1.6)] if kode == "RM7" else [(-1.4, 2.1, -2.4, .25, .18, .08, 2.0)] if kode == "RM5" else [])
        if malam: cah.update(arah=_arah(lp, (0, .5, .4)), terang=(1.06, .88, .62), bayang=(.30, .25, .30), kabut=(.30, .24, .22), jarak=26, lampu=[(*lp, .70, .52, .24, 4.8)] + lampu[1:], pantul=.22)
        else:
            cah.update(arah=jendela, terang=(1.20, 1.04, .82), bayang=(.52, .47, .52), kabut=(.90, .84, .74), lampu=lampu)
            if w == "pagi": cah.update(terang=(1.16, 1.06, .90), bayang=(.56, .54, .62))
            if w in ("sore", "senja"): cah.update(terang=(1.18, .90, .66), bayang=(.44, .36, .44), arah=tuple(v * (1, .6, 1)[i] for i, v in enumerate(jendela)))
    else:
        cah.update(jarak=48, langit=0, jari=7.0, kilap_lantai=.18 if kode in ("RM8", "WR2") else 0.)
        cah.update(arah=(-.62, .62, .48), terang=(1.20, 1.08, .88), bayang=(.56, .53, .60), kabut=(.90, .88, .82))
        if w == "pagi": cah.update(arah=(-.78, .46, .42), terang=(1.18, 1.02, .82), bayang=(.58, .54, .64))
        if w == "sore": cah.update(arah=(.80, .40, .45), terang=(1.20, .96, .72), bayang=(.48, .42, .52), langit=2, kabut=(.95, .82, .68))
        if w == "senja": cah.update(arah=(.82, .30, .48), terang=(1.08, .76, .66), bayang=(.40, .32, .46), langit=2, kabut=(.82, .58, .58))
        if w == "subuh": cah.update(arah=(-.3, .8, .5), terang=(.66, .72, .92), bayang=(.34, .40, .60), langit=3, kabut=(.28, .34, .55))
        if malam:
            lp = {"RM8": [(.5, 2.4, -1.55, .70, .52, .26, 4.6)], "GG5": [(2.05, 2.9, -4.6, .60, .45, .22, 5.5), (-2.3, 2.9, -11.8, .50, .38, .2, 5.)],
                  "GG6": [(-.4, 2.0, -2.0, .95, .70, .34, 5.2), (.6, .8, -1.9, .45, .28, .08, 2.2), (1.4, 2.0, -1.4, .55, .45, .25, 3.6), (-2.65, 2.95, 1.45, .45, .34, .18, 5.)],
                  "GG7": [(-2.0, 2.2, -2.2, .7, .52, .26, 4.8), (2.0, 2.2, -9.0, .5, .38, .2, 4.)], "GG8": [(-2.3, 3.3, -1.65, .62, .48, .24, 6.), (3.2, 1.6, -1.35, .35, .3, .2, 2.4)],
                  "WR2": [(-.5, 2.25, -1.2, .65, .5, .25, 4.6), (1.0, 2.25, -1.9, .55, .42, .22, 4.0), (1.9, 1.0, -2.25, .12, .2, .24, 1.6)]}[kode]
            cah.update(arah=_arah(lp[0][:3]), terang=(1.06, .88, .66), bayang=(.34, .29, .40), langit=1, kabut=(.20, .18, .30), jarak=30, lampu=lp, pantul=.24)
            if kode == "GG6" and st is not None: st.cahaya_t = _kedip_minyak((1, 2))
    return cah
