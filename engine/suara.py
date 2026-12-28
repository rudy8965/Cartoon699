"""Voice over, musik latar, efek suara. Semua musik dan efek dibuat dari sintesis sendiri, jadi bebas lisensi."""
import subprocess, sys, shutil
from pathlib import Path
import numpy as np
SR = 48000
sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "scripts"))


def baca(p):
    r = subprocess.run(["ffmpeg", "-v", "error", "-i", str(p), "-ac", "1", "-ar", str(SR), "-f", "f32le", "-"], capture_output=True)
    if r.returncode or not r.stdout: raise RuntimeError(f"audio tidak terbaca: {p}")
    return np.frombuffer(r.stdout, np.float32).copy()


def potong(x):
    """Buang hening di ujung (sisakan 60 ms) dan ratakan kenyaringan."""
    n = SR // 100; e = np.sqrt((x[:len(x) // n * n].reshape(-1, n) ** 2).mean(1)); 
    if not len(e) or e.max() < 1e-4: return x, False
    m = np.where(e > e.max() * .04)[0]; a, b = max(0, m[0] - 6) * n, min(len(e), m[-1] + 9) * n; x = x[a:b]; ak = e[e > e.max() * .15]; return x * (.105 / np.sqrt((ak ** 2).mean())), True


def _lp(x, f):  # tapis rendah lewat FFT
    X = np.fft.rfft(x); q = np.fft.rfftfreq(len(x), 1 / SR); return np.fft.irfft(X / (1 + (q / f) ** 4), len(x))


def langkah(k, r):
    n = int(.13 * SR); t = np.arange(n) / SR; return k * (.5 * np.sin(2 * np.pi * (82 - 200 * t) * t) * np.exp(-t * 48) + .22 * _lp(r.normal(size=n), 1500) * np.exp(-t * 70) * 3)
def ketuk(r): n = int(.16 * SR); t = np.arange(n) / SR; return .35 * np.sin(2 * np.pi * 210 * t) * np.exp(-t * 45) + .2 * _lp(r.normal(size=n), 2600) * np.exp(-t * 90) * 2
def pop(f=520): n = int(.12 * SR); t = np.arange(n) / SR; return .28 * np.sin(2 * np.pi * (f + 2600 * t) * t) * np.exp(-t * 30)
def desir(r, d=.28): n = int(d * SR); t = np.linspace(0, 1, n); return .10 * _lp(r.normal(size=n), 2400) * np.sin(np.pi * t) ** 2 * 3
def petik(f, d=.7, k=.12): n = int(d * SR); t = np.arange(n) / SR; return k * (np.sin(2 * np.pi * f * t) + .35 * np.sin(4 * np.pi * f * t) * np.exp(-t * 9) + .12 * np.sin(8 * np.pi * f * t) * np.exp(-t * 25)) * np.exp(-t * 5.5) * np.minimum(1, t * 400)


SUASANA = {"RM": (500, .006, None), "SK": (900, .010, "gumam"), "GG": (1500, .009, "burung"), "NT": (700, .010, "jangkrik"), "WR": (1100, .010, "burung"), "XX": (400, .004, None)}


def suasana(kode, n, r, malam=False):
    f, k, j = SUASANA[kode[:2]]; w = _lp(r.normal(size=n), f); w *= k / (w.std() + 1e-9); t = np.arange(n) / SR
    if kode in ("RM4", "RM8"): j = "burung"
    if malam and j == "burung": j = "jangkrik"
    if j == "burung":
        a = r.uniform(.3, 2)
        while a < n / SR - .4:
            for q in range(r.integers(2, 5)):
                i = int((a + q * .13) * SR); m = int(.09 * SR)
                if i + m < n: u = np.arange(m) / SR; w[i:i + m] += .018 * np.sin(2 * np.pi * (3100 + 900 * np.sin(u * 60)) * u) * np.sin(np.pi * u / .09)
            a += r.uniform(1.6, 4.5)
    if j == "jangkrik": w += .006 * np.sin(2 * np.pi * 4300 * t) * (np.sin(2 * np.pi * 14 * t) > .2) * (np.sin(2 * np.pi * .9 * t) > -.2)
    if j == "gumam": g = _lp(r.normal(size=n), 420); w += .010 * g / (g.std() + 1e-9) * (.6 + .4 * np.sin(2 * np.pi * .4 * t))
    return w


def musik(n, gaya, r):
    out = np.zeros(n + SR * 2)
    if gaya in ("tidak", None, ""): return out[:n]
    bpm, akor, sk = {"ceria": (112, ((0, 4, 7), (5, 9, 12), (7, 11, 14), (0, 4, 7)), .055), "hangat": (76, ((0, 4, 7), (9, 12, 16), (5, 9, 12), (7, 11, 14)), .060), "tegang": (92, ((0, 3, 7), (0, 3, 8), (0, 5, 8), (0, 3, 7)), .055), "misteri": (84, ((0, 3, 7), (8, 12, 15), (5, 8, 12), (7, 10, 14)), .055)}.get(gaya, (100, ((0, 4, 7), (5, 9, 12), (7, 11, 14), (0, 4, 7)), .05))
    b = 60 / bpm / 2; i = 0; po = {"ceria": (0, 2, 1, 2, 0, 2, 1, 3), "hangat": (0, 1, 2, 3, 2, 1, 2, 1)}.get(gaya, (0, None, 1, None, 2, None, 1, None))
    while i * b < n / SR:
        a = akor[(i // 8) % 4]; q = po[i % 8]; p = int(i * b * SR)
        if q is not None: f = 261.6 * 2 ** ((a[q % 3] + (12 if q == 3 else 0)) / 12); s = petik(f, .8, sk * (1.1 if i % 4 == 0 else .8)); out[p:p + len(s)] += s[:len(out) - p]
        if i % 8 in (0, 4): s = petik(130.8 * 2 ** (a[0] / 12), 1.1, sk * 1.2); out[p:p + len(s)] += s[:len(out) - p]
        i += 1
    return out[:n]


# ---- efek suara per adegan (kunci "suara" di scene). Semua sintesis sendiri; tidak ada suara derak api.
def _t(d): return np.arange(int(d * SR)) / SR
def _hp(x, f): X = np.fft.rfft(x); q = np.fft.rfftfreq(len(x), 1 / SR); return np.fft.irfft(X * (1 - 1 / (1 + (q / f) ** 4)), len(x))
def _bp(x, a, b): return _hp(_lp(x, b), a)
def _ruang(x, r, d=.35, k=.22):
    """Gaung ruangan pendek: konvolusi dengan ekor desis yang meluruh."""
    n = int(d * SR); e = _lp(r.normal(size=n), 3000) * np.exp(-np.arange(n) / SR * 14); e[0] = 0
    y = np.convolve(x, e)[:len(x) + n] * k / (np.abs(e).sum() ** .5 + 1e-9); y[:len(x)] += x; return y
def _klik(f, r, k=.3, d=.035): t = _t(d); return k * (np.sin(2 * np.pi * f * t) * np.exp(-t * 160) + .6 * _hp(r.normal(size=len(t)), 2500) * np.exp(-t * 260))
def _gabung(*p):
    p = [(max(0., a), x) for a, x in p]; n = max(int(a * SR) + len(x) for a, x in p); o = np.zeros(n)
    for a, x in p: i = int(a * SR); o[i:i + len(x)] += x
    return o


def kunci(r):
    """Anak kunci diputar: masuk lubang, dua klik mekanis, gemerincing kecil."""
    t = _t(.5); g = sum(np.sin(2 * np.pi * f * t + r.uniform(0, 6)) * np.exp(-t * dk) for f, dk in ((3170, 16), (4630, 22), (6210, 28))) * .035
    return _ruang(_gabung((0, .06 * _bp(r.normal(size=int(.08 * SR)), 1500, 6000) * np.hanning(int(.08 * SR))), (.12, _klik(2300, r, .32)), (.25, _klik(1800, r, .42, .05)), (.1, g)), r, .25, .15)
def tutup_pintu(r):
    """Pintu kayu ditutup: dentum rendah, badan kayu, klik gerendel."""
    t = _t(.6); b = .55 * np.sin(2 * np.pi * (70 + 30 * np.exp(-t * 20)) * t) * np.exp(-t * 11) + .25 * _lp(r.normal(size=len(t)), 900) * np.exp(-t * 18) * 3
    return _ruang(_gabung((0, b), (.03, _klik(1500, r, .2))), r, .5, .3)
def pintu(r):
    """Pintu dibuka: klik gerendel lalu engsel berderit pelan (nada naik turun, bukan derak api)."""
    t = _t(.95); j = _lp(r.normal(size=len(t)), 6); f = 380 + 140 * np.sin(2 * np.pi * .9 * t) + np.clip(j / (j.std() + 1e-9), -2, 2) * 18; ph = 2 * np.cumsum(np.pi * f / SR)
    c = sum(np.sin(k * ph) / k for k in range(1, 7)); en = np.sin(np.pi * np.minimum(1, t / .95)) ** .7 * (.7 + .3 * np.sin(2 * np.pi * 7 * t))
    return _ruang(_gabung((0, _klik(1700, r, .3)), (.1, .05 * _bp(c * en, 250, 3500))), r, .4, .2)
def gedor(r, kali=3):
    """Menggedor pintu dengan kepalan: beberapa pukulan berat."""
    def satu(k):
        t = _t(.3); return k * (.6 * np.sin(2 * np.pi * (95 + 40 * np.exp(-t * 30)) * t) * np.exp(-t * 22) + .3 * _lp(r.normal(size=len(t)), 1400) * np.exp(-t * 35) * 3)
    return _ruang(_gabung(*[(i * .27 + r.uniform(-.02, .02), satu(1 - .12 * i + .1 * (i == kali - 1))) for i in range(kali)]), r, .5, .3)
def toa(r):
    """Pengeras suara sekolah: klik mik, dengung tipis, lalu bunyi ding-dong lewat corong."""
    t = _t(2.1); dd = np.zeros(len(t))
    for a, f in ((.25, 659.3), (.85, 523.3)):
        u = t - a; m = u >= 0; dd[m] += sum(h * np.sin(2 * np.pi * f * k * u[m]) * np.exp(-u[m] * (2.2 + k)) for k, h in ((1, 1), (2, .35), (3, .18), (4.2, .08))) * np.minimum(1, u[m] * 300)
    hum = .012 * np.sin(2 * np.pi * 100 * t) * (t < 1.9)
    x = _bp(np.tanh((dd * .22 + hum) * 2.2), 420, 3600) * .6
    return _ruang(_gabung((0, _klik(900, r, .25, .05)), (0, x)), r, .8, .35)
def sapu(r, kali=3):
    """Sapu ijuk menyapu lantai: beberapa usapan desis."""
    def satu():
        n = int(r.uniform(.30, .42) * SR); u = np.linspace(0, 1, n); return .16 * _bp(r.normal(size=n), 1800, 7000) * np.sin(np.pi * u) ** 1.5 * (.75 + .25 * np.sin(2 * np.pi * 30 * u))
    return _gabung(*[(i * .45 + r.uniform(0, .05), satu()) for i in range(kali)])
def tulis(r, d=1.2):
    """Pulpen menulis di kertas: goresan pendek yang tidak teratur."""
    t = _t(d); g = np.zeros(len(t)); a = .02
    while a < d - .08:
        b = a + r.uniform(.05, .16); m = (t >= a) & (t < b); g[m] = np.sin(np.pi * (t[m] - a) / (b - a)) * r.uniform(.6, 1); a = b + r.uniform(.02, .09)
    return .09 * _bp(r.normal(size=len(t)), 2500, 9000) * g
def kertas(r):
    """Kertas dibalik atau dilipat: dua desir lembut (bukan kresek berderak)."""
    def satu(d, k):
        n = int(d * SR); u = np.linspace(0, 1, n); return k * _bp(r.normal(size=n), 900, 6500) * np.sin(np.pi * u) ** 2
    return _gabung((0, satu(.22, .14)), (.2, satu(.3, .1)))
def kursi(r):
    """Kursi digeser di lantai: gesekan bernada lalu benturan kecil."""
    t = _t(.5); j = _lp(r.normal(size=len(t)), 12); f = 190 + 70 * t + np.clip(j / (j.std() + 1e-9), -2, 2) * 15; ph = 2 * np.pi * np.cumsum(f / SR)
    g = (np.sin(ph) + .5 * np.sin(2 * ph) + .25 * np.sin(3 * ph)) * .05 + .05 * _bp(r.normal(size=len(t)), 400, 2500)
    g *= np.sin(np.pi * t / .5) ** .6; t2 = _t(.2); b = .3 * np.sin(2 * np.pi * 120 * t2) * np.exp(-t2 * 30)
    return _ruang(_gabung((0, g), (.48, b)), r, .3, .2)


EFEK = {"kunci": kunci, "tutup_pintu": tutup_pintu, "pintu": pintu, "gedor": gedor, "toa": toa, "sapu": sapu, "tulis": tulis, "kertas": kertas, "kursi": kursi, "ketuk": ketuk, "langkah": lambda r: langkah(.6, r), "pop": lambda r: pop(), "desir": desir}


def efek(jenis, r, kuat=1.):
    return EFEK[jenis](r) * float(kuat)
