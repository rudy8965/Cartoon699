#!/usr/bin/env python3
"""Pemeriksa naskah dan voice over untuk vriziurus-skil. Hanya memakai pustaka bawaan Python.

  python3 cek_produksi.py naskah NASKAH.txt MENIT
  python3 cek_produksi.py audio FOLDER
  python3 cek_produksi.py ide IDE.txt
  python3 cek_produksi.py scene SCENE.txt
"""
import re, sys, shutil, subprocess, wave
from pathlib import Path


def naskah(path, menit):
    menit = float(menit.replace(",", "."))
    teks = Path(path).read_text(encoding="utf-8")
    inti = re.split(r"^PEMBAGIAN SCENE|^URUTAN CERITA", teks, flags=re.M)[0]
    tokoh, nomor, per, baris = None, None, {}, []
    for raw in inti.splitlines():
        s = raw.strip()
        m = re.match(r"(?:=+\s*)?KARAKTER\s+\d+\s*[:\-\u2013]\s*(.+?)\s*:?\s*=*$", s, re.I)
        if m:
            tokoh, nomor = m[1], None
            per.setdefault(tokoh, 0)
            continue
        m = re.match(r"\[(\d+)\]", s)
        if m and tokoh:
            nomor = int(m[1])
            baris.append((nomor, tokoh, 0))
            s = s[m.end():]
        if nomor is None or not s:
            continue
        s = re.sub(r"\(emosi:.*?\)", " ", s, flags=re.I)
        s = re.sub(r"<[^>]*>|\[[^\]]*\]", " ", s)
        n = len(re.findall(r"[^\W_]+(?:-[^\W_]+)*", s))
        per[tokoh] += n
        no, t, k = baris[-1]
        baris[-1] = (no, t, k + n)
    total, masalah = sum(per.values()), []
    if not baris:
        print("GAGAL: tidak ada baris bernomor. Pakai format templates/naskah.md.")
        return 1
    lo, hi = round(105 * menit), round(125 * menit)
    urut = [b[0] for b in baris]
    ganda = sorted({x for x in urut if urut.count(x) > 1})
    hilang = sorted(set(range(1, max(urut) + 1)) - set(urut))
    if ganda: masalah.append(f"nomor ganda: {ganda}")
    if hilang: masalah.append(f"nomor terlewat: {hilang}")
    panjang = [b[0] for b in baris if b[2] > 18]
    if panjang: masalah.append(f"lebih dari 18 kata: baris {panjang}")
    kosong = [b[0] for b in baris if b[2] == 0]
    if kosong: masalah.append(f"tanpa teks: baris {kosong}")
    if total < lo: masalah.append(f"kurang {lo - total} kata")
    if total > hi: masalah.append(f"lebih {total - hi} kata")
    for t, k in per.items(): print(f"{t}: {k} kata")
    print(f"TOTAL {total} kata, target {lo} sampai {hi} untuk {menit:g} menit, perkiraan {total / 115 * 60:.0f} detik")
    print("PERLU DIPERBAIKI: " + "; ".join(masalah) if masalah else "LULUS")
    return 1 if masalah else 0


def durasi(p):
    if shutil.which("ffprobe"):
        r = subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", str(p)], capture_output=True, text=True)
        try: return float(r.stdout.strip())
        except ValueError: return None
    if p.suffix.lower() == ".wav":
        try:
            with wave.open(str(p)) as w: return w.getnframes() / w.getframerate()
        except (wave.Error, EOFError): return None
    return None


def audio(folder):
    ext = {".wav", ".mp3", ".m4a", ".ogg", ".aac", ".flac"}
    kunci = lambda p: (int(m[1]) if (m := re.match(r"(\d+)", p.name)) else 10**9, p.name)
    berkas = sorted((p for p in Path(folder).iterdir() if p.suffix.lower() in ext), key=kunci)
    if not berkas:
        print("Belum ada berkas audio di folder ini.")
        return 1
    t = 0.0
    print("berkas | durasi | mulai | selesai")
    for p in berkas:
        d = durasi(p)
        if d is None:
            print(f"{p.name} | tidak terbaca | - | -")
            continue
        print(f"{p.name} | {d:.2f} | {t:.2f} | {t + d:.2f}")
        t += d
    print(f"TOTAL {t:.2f} detik (belum termasuk jeda)")
    return 0


def ide(path):
    teks = Path(path).read_text(encoding="utf-8")
    blok = re.split(r"^\W*IDE\s+(\d+)\s*[\u2013:\-]\s*", teks, flags=re.M)[1:]
    daftar, masalah = list(zip(map(int, blok[::2]), blok[1::2])), []
    if [n for n, _ in daftar] != list(range(1, 16)): masalah.append(f"nomor harus 1 sampai 15, ditemukan {[n for n, _ in daftar]}")
    judul, konflik, genre, lokasi = [], [], set(), set()
    for n, b in daftar:
        judul.append(b.strip().splitlines()[0].strip(" *#").lower() if b.strip() else "")
        isi = {}
        for k in ("Kategori", "Genre", "Karakter", "Lokasi", "Sinopsis", "Konflik", "Daya tarik", "Akhir cerita"):
            m = re.search(rf"^\W*{k}\W*:\W*?\s*(\w.*)", b, re.M | re.I)
            if m and not re.match(r"(Kategori|Genre|Karakter|Lokasi|Sinopsis|Konflik|Daya tarik|Akhir cerita)\W*:", m[1], re.I): isi[k] = m[1].strip()
            else: masalah.append(f"IDE {n}: {k} kosong")
        harus = "sekolah" if n <= 5 else "bebas"
        if isi.get("Kategori") and harus not in isi["Kategori"].lower(): masalah.append(f"IDE {n}: kategori harus {harus.title()}")
        konflik.append(isi.get("Konflik", "").lower())
        if n > 5: genre.add(isi.get("Genre", "").lower())
        lokasi |= set(re.findall(r"\b(?:RM|SK|GG|NT|WR|XX)\d\b", isi.get("Lokasi", "")))
    if len(set(judul)) < len(judul): masalah.append("ada judul kembar")
    if len(set(konflik)) < len(konflik): masalah.append("ada konflik kembar")
    if len(genre) < 7: masalah.append(f"genre ide bebas baru {len(genre)}, minimal 7")
    if len(lokasi) < 6: masalah.append(f"kode lokasi baru {len(lokasi)}, minimal 6")
    print(f"{len(daftar)} ide, {len(genre)} genre bebas, {len(lokasi)} lokasi")
    print("PERLU DIPERBAIKI: " + "; ".join(masalah) if masalah else "LULUS (kemiripan alur tetap dinilai dengan membaca)")
    return 1 if masalah else 0


KOLOM = ["SCENE", "DURASI", "LOKASI", "KARAKTER", "POSISI KARAKTER", "CHARACTER ACTING", "GERAKAN TUBUH", "GERAKAN KAKI",
         "EKSPRESI WAJAH", "LIP SYNC", "GERAKAN TANGAN", "INTERAKSI KARAKTER", "SECONDARY ANIMATION", "CAMERA MOVEMENT",
         "LIGHTING", "BACKGROUND", "SOUND EFFECTS", "TRANSISI", "MOTION CONTINUITY", "NEGATIVE MOTION"]


def scene(path):
    teks = Path(path).read_text(encoding="utf-8")
    bagian = re.split(r"^\W*(?=1\.\s*SCENE\s*:)", teks, flags=re.M)[1:]
    if not bagian:
        print("GAGAL: tidak ada '1. SCENE:'. Pakai format references/scene-production.md.")
        return 1
    gagal = 0
    for b in bagian:
        no = (re.search(r"1\.\s*SCENE\s*:\W*(\S+)", b) or [0, "?"])[1]
        m = [k for i, k in enumerate(KOLOM, 1) if not re.search(rf"^\W*{i}\.\s*{k}\W*:[ *]*\S", b, re.M)]
        catat = [f"kolom kosong: {', '.join(m)}"] if m else []
        bg = re.split(r"^\W*PROMPT VIDEO\W*:", b, flags=re.M)
        if len(bg) < 2 or "PROMPT KEYFRAME" not in b: catat.append("PROMPT KEYFRAME atau PROMPT VIDEO tidak ada")
        else:
            v = bg[1]
            t = [(float(a), float(z)) for a, z in re.findall(r"(\d+(?:\.\d+)?)\s*-\s*(\d+(?:\.\d+)?)\s*s\s*:", v)]
            d = re.search(r"2\.\s*DURASI\W*(\d+(?:[.,]\d+)?)", b); d = float(d[1].replace(",", ".")) if d else 0
            perlu = 2 if d <= 3 else 3 if d <= 5.5 else 4 if d <= 8 else 5
            if len(t) < perlu: catat.append(f"baru {len(t)} ketukan waktu, perlu {perlu} untuk {d:g} detik")
            elif t[0][0] > .05 or abs(t[-1][1] - d) > .11 or any(abs(p[1] - q[0]) > .11 for p, q in zip(t, t[1:])): catat.append("ketukan waktu tidak menyambung dari 0 sampai akhir")
            for lock in ("MOTION LOCK", "LIP LOCK", "NEGATIVE MOTION"):
                if lock not in v: catat.append(f"{lock} tidak ada di PROMPT VIDEO")
            if re.search(r"\b(walk|walks|step|steps|run|runs)\b", " ".join(l for l in v.splitlines() if re.match(r"\s*\d", l))) and "WALK LOCK" not in v: catat.append("tokoh melangkah tetapi WALK LOCK tidak ada")
            if "disalin utuh" in b: catat.append("blok LOCK masih disingkat")
        if re.search(r"kacaurus", b, re.I): catat.append("hapus nama KACAURUS")
        gagal += bool(catat)
        print(f"SCENE {no}: " + ("; ".join(catat) if catat else "LULUS"))
    return 1 if gagal else 0


if __name__ == "__main__":
    a = sys.argv[1:]
    if len(a) == 3 and a[0] == "naskah": sys.exit(naskah(a[1], a[2]))
    if len(a) == 2 and a[0] == "audio": sys.exit(audio(a[1]))
    if len(a) == 2 and a[0] == "ide": sys.exit(ide(a[1]))
    if len(a) == 2 and a[0] == "scene": sys.exit(scene(a[1]))
    print(__doc__); sys.exit(2)
