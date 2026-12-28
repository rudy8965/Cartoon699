#!/usr/bin/env python3
"""Pasangkan berkas voice over ke baris film.json. Yang pasti langsung dipasang, yang meragukan dilaporkan, tidak ditebak.

  python3 scripts/pasang_audio.py FILM.json FOLDER_AUDIO

Dikenali: 07_DIMAS.wav (nomor baris + nama), DIMAS_1.wav DIMAS_2.wav (urutan baris Dimas),
atau satu berkas panjang DIMAS.wav yang dipotong otomatis di jeda antar kalimat."""
import json, os, re, subprocess, sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "engine"))
import numpy as np
import suara as Sr
from tokoh import nama_baku, tambah_kustom, D

EKS = {".wav", ".mp3", ".m4a", ".ogg", ".opus", ".aac", ".flac", ".mp4", ".webm"}
kunci = lambda s: "".join(c for c in s.lower() if c.isalnum())


def tokoh_di(nama, ada):
    q = kunci(nama); c = [t for t in ada if kunci(t) in q]
    if not c:
        for t in ada:
            for k in re.findall(r"[a-z]+", t.lower()):
                if k not in ("pak", "bu", "kak", "mang", "nek") and k in q: c.append(t)
        if re.search(r"(^|[^a-z])rt([^a-z]|$)", nama.lower()) and "Pak RT" in ada: c.append("Pak RT")
    c = list(dict.fromkeys(c)); return c[0] if len(c) == 1 else None


def pecah(x, bobot):
    """Potong satu rekaman menjadi len(bobot) bagian di jeda terpanjang yang sesuai panjang kalimat. None bila meragukan."""
    n = len(bobot); h = Sr.SR // 100; e = np.sqrt((x[:len(x) // h * h].reshape(-1, h) ** 2).mean(1)); s = e > max(e.max() * .05, 1e-4); i = np.where(s)[0]
    if not len(i): return None
    jd = []; a = i[0]
    for p, q in zip(i, i[1:]):
        if q - p > 18: jd.append((p, q))
    if len(jd) < n - 1: return None
    T = i[-1] - a; B = np.cumsum(bobot) / sum(bobot); biaya = np.full((n, len(jd) + 1), 1e9); asal = np.zeros((n, len(jd) + 1), int); biaya[0, 0] = 0
    for k in range(1, n):  # program dinamis: dekat dengan porsi kata, jeda panjang lebih disukai
        for j, (p, q) in enumerate(jd, 1):
            c = biaya[k - 1, :j]; m = int(c.argmin()); biaya[k, j] = c[m] + abs((p - a) / T - B[k - 1]) * 6 - 2.2 * min((q - p) / 100, 1.2); asal[k, j] = m
    j = int(biaya[n - 1].argmin()); ptg = []
    for k in range(n - 1, 0, -1): ptg.append(jd[j - 1]); j = asal[k, j]
    ptg = ptg[::-1]; tepi = [a] + [z for p in ptg for z in p] + [i[-1]]; bag = [(tepi[2 * k], tepi[2 * k + 1]) for k in range(n)]
    lj = np.array([(z - y) / b for (y, z), b in zip(bag, bobot)]); 
    if lj.max() / max(lj.min(), 1e-6) > 2.4 or (ptg and min(q - p for p, q in ptg) < 22): return None
    return [x[max(0, y - 6) * h:(z + 9) * h] for y, z in bag]


def main():
    if len(sys.argv) != 3: print(__doc__); return 1
    fp, fo = Path(sys.argv[1]).resolve(), Path(sys.argv[2]).resolve(); f = json.loads(fp.read_text(encoding="utf-8"))
    for n, d in f.get("tokoh_kustom", {}).items(): tambah_kustom(n, d)
    br = [b for s in f["scene"] for b in s.get("baris", [])]
    for b in br: b["_t"] = nama_baku(b["tokoh"])
    ada = list(dict.fromkeys(b["_t"] for b in br)); no = {int(b["no"]): b for b in br}; per = {t: [b for b in br if b["_t"] == t] for t in ada}
    fs = sorted((p for p in fo.rglob("*") if p.suffix.lower() in EKS and not p.name.startswith("potong_")), key=lambda p: [int(q) if q.isdigit() else q for q in re.split(r"(\d+)", p.name.lower())]); ragu, pakai, milik = [], {}, {}
    for p in fs:
        t = tokoh_di(p.stem, ada)
        if t is None and len(ada) == 1: t = ada[0]
        if t is None: ragu.append(f"{p.name}: tidak jelas milik siapa"); continue
        milik.setdefault(t, []).append(p)
    for t, ps in milik.items():
        ang = {p: next((int(q) for q in re.findall(r"\d+", p.stem)), None) for p in ps}; L = per[t]; nb = [int(b["no"]) for b in L]
        if len(ps) == 1 and len(L) == 1 and (ang[ps[0]] in (None, 1, nb[0])): pakai[nb[0]] = ps[0]
        elif all(a in nb for a in ang.values()) and len(set(ang.values())) == len(ps): pakai.update({a: p for p, a in ang.items()})
        elif len(ps) == len(L) and all(a is not None for a in ang.values()) and sorted(ang.values()) == list(range(1, len(L) + 1)): pakai.update({nb[a - 1]: p for p, a in ang.items()})
        elif len(ps) == 1 and len(L) > 1:
            h = pecah(Sr.baca(ps[0]), [len(b["teks"]) + 5 for b in L])
            if h is None: ragu.append(f"{ps[0].name}: satu rekaman untuk {len(L)} baris {t}, jedanya tidak cukup jelas untuk dipotong"); continue
            for b, x in zip(L, h):
                q = fo / f"potong_{int(b['no']):02d}_{kunci(t).upper()}.wav"; subprocess.run(["ffmpeg", "-v", "error", "-y", "-f", "f32le", "-ar", str(Sr.SR), "-ac", "1", "-i", "-", str(q)], input=np.asarray(x, np.float32).tobytes(), check=True); pakai[int(b["no"])] = q
        else: ragu.append(f"{t}: {len(ps)} berkas ({', '.join(p.name for p in ps)}) untuk baris {nb}, nomornya tidak cocok")
    print(f"{'BARIS':<6}{'TOKOH':<12}{'BERKAS':<30}{'DETIK':>6}  CATATAN"); tot = 0
    for b in br:
        n = int(b["no"]); p = pakai.get(n); cat = ""
        b.pop("audio", None)
        if p is None: print(f"{n:<6}{b['_t']:<12}{'BELUM ADA':<30}"); continue
        try: x, ok = Sr.potong(Sr.baca(p))
        except RuntimeError: ragu.append(f"{p.name}: berkas rusak atau tidak terbaca"); continue
        if not ok: ragu.append(f"{p.name}: hening"); continue
        d = len(x) / Sr.SR; tot += d; w = len(b["teks"].split()) / d
        if w > 6.5 or (w < .7 and d > 2): cat = f"{w:.1f} kata/detik, periksa isinya"; ragu.append(f"baris {n} ({p.name}): {d:.1f} detik untuk {len(b['teks'].split())} kata, mungkin tertukar")
        b["audio"] = os.path.relpath(p, fo); print(f"{n:<6}{b['_t']:<12}{p.name:<30}{d:>6.2f}  {cat}")
    for b in br: b.pop("_t")
    f["folder_audio"] = os.path.relpath(fo, fp.parent); fp.write_text(json.dumps(f, ensure_ascii=False, indent=1), encoding="utf-8")
    kr = [int(b["no"]) for b in br if "audio" not in b]; print(f"\nTotal suara {tot:.1f} detik. Terpasang {len(br) - len(kr)} dari {len(br)} baris.")
    if ragu: print("PERLU DITANYAKAN:"); [print("-", r) for r in ragu]
    if kr: print("BELUM ADA AUDIO: baris", ", ".join(map(str, kr)))
    if not ragu and not kr: print("LENGKAP: langsung render.")
    return 0 if not ragu and not kr else 2


if __name__ == "__main__": sys.exit(main())
