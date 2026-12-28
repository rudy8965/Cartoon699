"""Figuran latar: murid baru yang berdiri, mengobrol, atau duduk di belakang tokoh utama.
Bergerak sedikit tiap frame (napas, kepala menoleh, kedip, tangan, mulut saat mengobrol) supaya latar tidak beku.
Tokoh-tokoh ini baru, dibuat khusus untuk latar ramai; tokoh database tidak diubah."""
import math
from dasar import *
import tokoh as T

SEK_PA = dict(T.SEK)
SEK_PI = dict(T.SEK, lengan="panjang", sarung=1, rok=1)
BARU = {
    "Murid Bayu": dict(dasar="Siswa", kulit="#B07440", rambut="dimas", cr="#2A1E16", t=1.02, kostum=SEK_PA),
    "Murid Rina": dict(dasar="Siswi", kulit="#D9A068", hijab="#F4F1EA", hijab2="#DCD6C8", t=.93, kostum=SEK_PI),
    "Murid Fajar": dict(dasar="Siswa", kulit="#8E5A34", rambut="raka", cr="#1E1612", kacamata="tipis", t=.99, ramping=.92, kostum=SEK_PA),
    "Murid Eko": dict(dasar="Siswa", kulit="#C98A50", rambut="abah", cr="#2B221C", gemuk=1.12, t=.97, kostum=dict(SEK_PA, sepatu="#3A2E28")),
    "Murid Putri": dict(dasar="Siswi", kulit="#C88651", hijab="#EDE7F2", hijab2="#B9B0C8", t=.91, kostum=SEK_PI),
    "Murid Sinta": dict(dasar="Lala", kulit="#E0A46C", rambut="lala", cr="#2A1C14", t=.90, besar=1.0, kostum=dict(SEK_PA, rok=1, overall=None, bintang=None, celana="pendek")),
    "Murid Dodi": dict(dasar="Siswa", kulit="#A86A3A", rambut="darto", cr="#1E1612", t=1.04, panjang=1.05, kostum=dict(SEK_PA, lengan="panjang")),
}
_siap = set()
_cache = {}


def tokoh(nama):
    if nama not in _siap:
        T.tambah_kustom(nama, BARU[nama]); _siap.add(nama)
    if nama not in _cache: _cache[nama] = T.Tokoh(nama)
    return _cache[nama]


ISTI = ((-.325, .13, .09), (.325, .13, .09))
PINGGANG = ((-.27, .10, .07), (.27, .10, .07))
UCAP = ((-.24, .32, .30), (.325, .13, .09))


def _campur(a, b, w): return tuple(tuple(x + (y - x) * w for x, y in zip(p, q)) for p, q in zip(a, b))


def pose(u, x, z, yaw, t, ph, gaya="diri", duduk=False):
    """gaya: diri (berdiri santai), pinggang, ngobrol (bicara dengan satu tangan), dengar (mengangguk)."""
    p = T.pose_diam(); akar0 = G(x, 0, z) @ RY(yaw); mj = akar0[:3, 2]
    kaki = [akar0 @ G(sx * .115 * u, 0, 0) @ RY(sx * .12) for sx in (-1, 1)]
    sw = .012 * u * math.sin(t * .55 + ph); akar = G(sw * math.cos(yaw), 0, -sw * math.sin(yaw)) @ akar0; pg = T.PINGGUL * u
    if duduk:
        akar = G(*(-mj * .20)) @ akar0; pg = .43
        for j in (0, 1): k = kaki[j].copy(); k[:3, 3] += mj * .10 * u; kaki[j] = k
    tg = ISTI
    if gaya == "pinggang": tg = PINGGANG
    if gaya == "ngobrol": tg = _campur(ISTI, UCAP, .5 + .5 * math.sin(t * 1.3 + ph))
    ngomong = gaya == "ngobrol" and math.sin(t * .7 + ph) > -.2
    kk = (t * .9 + ph * 3.1) % 4.3; kedip = 1. if kk < .12 else 0.
    p.update(akar=akar, pinggul=pg, kaki=kaki, napas=1 + .011 * math.sin(t * 1.9 + ph), bahu=.004 * math.sin(t * 1.9 + ph),
             b_yaw=.05 * math.sin(t * .3 + ph), tangan=list(tg),
             k_yaw=.42 * math.sin(t * .37 + ph) + .18 * math.sin(t * .13 + 2 * ph), k_pitch=(.10 * max(0., math.sin(t * 2.4 + ph)) if gaya == "dengar" else .04 * math.sin(t * .5 + ph)),
             k_roll=.05 * math.sin(t * .29 + ph), kedip=kedip, senyum=.35 + .25 * math.sin(t * .2 + ph),
             buka=(.18 + .16 * math.sin(t * 11 + ph)) if ngomong else 0., lebar=.55)
    return p


def kursi(A, x, z, yaw, c="#C98A48"):
    M = G(x, 0, z) @ RY(yaw); k = "#2C2624"
    for a, b, e, w, h, d, q in ((0, .36, 0, .44, .04, .40, c), (0, .68, -.24, .44, .16, .035, c), (0, .52, -.24, .44, .07, .03, c), (-.19, .18, .17, .035, .36, .035, k), (.19, .18, .17, .035, .36, .035, k), (-.19, .38, -.24, .035, .76, .035, k), (.19, .38, -.24, .035, .76, .035, k)):
        A.tambah(kotak(w, h, d), M @ G(a, b, e), q)


def pasang(A, daftar, t):
    """daftar: (nama, x, z, hadap_derajat, gaya, duduk) per figuran."""
    for k, (nama, x, z, hd, gaya, duduk) in enumerate(daftar):
        o = tokoh(nama); y = math.radians(hd); ph = k * 1.7 + len(nama)
        if duduk: mj = np.array([math.sin(y), math.cos(y)]) * -.20 * o.u; kursi(A, x + mj[0], z + mj[1], y)
        o.pasang(A, pose(o.u, x, z, y, t, ph, gaya, duduk))
