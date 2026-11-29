#!/usr/bin/env python3
"""Re-export stock JK / MotS .mat files to PNG with the colormap each one is really used with.

Reference layout (Dropbox "JK & Mots Modding/Reference", extracted from the GOB/GOO files):
  mat/<game>/*.mat, mat/<game>/3do/*.mat   cmp/<game>/*.cmp   jkl/<game>/**/*.jkl   3do/<game>/*.3do
  spr/<game>/*.spr   par/<game>/*.par   misc/<game>/*.dat, *.per
  MotS extras: jkl/mots/cutscenes.goo (in-engine cutscenes, from Resource/VIDEO/CUTSCENES.ZIP) and
  jkl/mots/UNSUPPORTED.ZIP/S6L1.jkl (the hidden Bespin level, from Resource/VIDEO/UNSUPPORTED.ZIP),
  with their cogs in cog/cutscenes.goo and cog/UNSUPPORTED.ZIP.   cog/<GOB name>/*.cog  (*.gob folders = jk, *.goo folders = mots)
Output: mat_png/<game>/[3do/]<name>.png (one cel) or <name>_c<cel>.png (several) plus mat_png/mat_png_index.csv.

How the colormap is picked for each mat:
  1. "level": everything a level loads is drawn with that level's first colormap ("World
     Colormaps" entry 0). What a level loads = every .mat/.3do/.spr/.par/.cog named anywhere in
     its .jkl (materials, models, sprites, templates, cog scripts) plus everything in the
     game's static.jkl (weapons, player, shared effects) and, for multiplayer levels (jkl files
     in the JK1MP/JK1CTF/JKM_MP/JKM_KFY/JKM_SABER folders), misc/<game>/*.dat + *.per (skins, sabers), followed through: .3do -> its
     MATERIALS, .spr/.par -> their material, .cog -> every file its symbols name. A mat used
     by several levels takes the colormap most of them use; on a tie, the tied colormap that
     shows the fewest magenta pixels (then 01narsh.cmp).
  2. "other-game level": not loaded by this game's levels -> the colormap the other game's
     levels use it with (same cmp name, this game's copy if it has one).
  3. "sibling <prefix>": not loaded by any level -> the colormap of mapped mats sharing the
     longest name prefix (>= 3 chars), unless that shows >2% magenta and another cmp shows less.
  4. "previous export": the first export's pick, if it wasn't dflt.cmp.
  5. "best fit": anything still unmapped (menu/UI/unused) -> the game's colormap that shows the
     fewest magenta pixels (ties: 01narsh.cmp). Never dflt.cmp, a placeholder palette that
     turned the old exports purple.
16-bit mats need no colormap. Colour-only (type 0) mats are skipped, as before.
Usage: python mat_png_export.py <Reference dir> <out mat_png dir>
"""
from __future__ import annotations
import collections, csv, re, struct, sys
from pathlib import Path
import numpy as np
from PIL import Image

# Picked by eye from contact sheets of every stock colormap (cmp_source "by eye"); no level loads these.
#   13sky*: MotS ships them unused. Only JK's 12escape.cmp (JK level 12, Escape Cargo Ship) renders all six as
#   one coherent pink-violet cloud family, matching 12sky/12sky3, the real skies of 12escape.jkl. They likely
#   belonged to the cut file-number-13 JK level and were dumped into the MotS texture pool.
#   21fslab3/21wglyf*: JK level 21 textures -> 20val.cmp (levels 20/21). 53dtsite1 -> 54sith.cmp.
#   dw* (dwback/dwinside/dwoutsde/dwouttop): only coherent (rusty brown, no speckle) on 20val.cmp.
BY_EYE = {("mots", n): "12escape.cmp" for n in
          ("13sky.mat", "13sky02.mat", "13sky04.mat", "13sky05.mat", "13sky06.mat", "13sky07.mat")}
BY_EYE.update({("mots", n): "20val.cmp" for n in
               ("21fslab3.mat", "21wglyf1.mat", "21wglyf2.mat", "dwback.mat", "dwinside.mat", "dwoutsde.mat", "dwouttop.mat")})
BY_EYE[("mots", "53dtsite1.mat")] = "54sith.cmp"
MP_DIRS = {"jk1mp.gob", "jk1ctf.gob", "jkm_mp.goo", "jkm_kfy.goo", "jkm_saber.goo"}
FALLBACK = {"jk": "01narsh.cmp", "mots": "01narsh.cmp"}


def read_cmp(p: Path):
    d = p.read_bytes()
    assert d[:4] == b"CMP ", p
    return np.frombuffer(d, np.uint8, 768, 64).reshape(256, 3)


def read_mat(p: Path):
    """-> (type, bits, [(w, h, pixels)]) ; pixels uint8 (8-bit) or uint16 (16-bit)."""
    d = p.read_bytes()
    if d[:4] != b"MAT ":
        raise ValueError("not a MAT file")
    ver, typ, ntex, ntex1 = struct.unpack_from("<4I", d, 4)
    hdr = struct.unpack_from("<14I", d, 20)       # colormode, bits, r/g/b bits, shifts, shl, ...
    bits = hdr[1]
    if typ != 2:
        return typ, bits, None, hdr
    off = 76 + 40 * ntex
    bpp = 2 if bits == 16 else 1
    cells = []
    for _ in range(ntex1):
        w, h, _t, _p1, _p2, nm = struct.unpack_from("<6I", d, off)
        off += 24
        px = np.frombuffer(d, np.uint16 if bpp == 2 else np.uint8, w * h, off).reshape(h, w)
        ww, hh, tot = w, h, 0
        for _m in range(max(1, nm)):
            tot += ww * hh; ww = max(1, ww // 2); hh = max(1, hh // 2)
        off += tot * bpp
        cells.append((w, h, px))
    return typ, bits, cells, hdr


def rgb16(px, hdr):
    rb, gb, bb, rs, gs, bs = hdr[2], hdr[3], hdr[4], hdr[5], hdr[6], hdr[7]
    out = np.zeros(px.shape + (3,), np.uint8)
    for i, (b, s) in enumerate(((rb, rs), (gb, gs), (bb, bs))):
        b = b or 5
        v = (px.astype(np.uint32) >> s) & ((1 << b) - 1)
        out[..., i] = (v * 255 // ((1 << b) - 1)).astype(np.uint8)
    return out


def jkl_info(p: Path):
    t = p.read_text(errors="ignore")
    cm = re.search(r"World Colormaps\s+(\d+)\s*\n\s*0:\s*(\S+)", t, re.I)
    mats = re.findall(r"^\s*\d+:\s*(\S+\.mat)\b", section(t, "World materials"), re.I | re.M)
    models = re.findall(r"^\s*\d+:\s*(\S+\.3do)\b", section(t, "World models"), re.I | re.M)
    return (cm.group(2).lower() if cm else None), [m.lower() for m in mats], [m.lower() for m in models]


def section(t, key):
    m = re.search(key + r"\s+(\d+)", t, re.I)
    if not m:
        return ""
    end = re.search(r"^\s*end\s*$|^\s*SECTION:", t[m.end():], re.I | re.M)
    return t[m.end(): m.end() + (end.start() if end else len(t))]


FILE_RE = re.compile(r"([\w\-~.]+\.(?:mat|3do|spr|par|cog))\b", re.I)


def refs(text):
    return {m.lower() for m in FILE_RE.findall(text)}


def magenta(rgb):
    r, g, b = (rgb[..., i].astype(int) for i in range(3))
    return float(((r > 140) & (b > 140) & (g < 0.6 * np.minimum(r, b))).mean())


def model_mats(p: Path):
    t = p.read_text(errors="ignore")
    m = re.search(r"MATERIALS\s+(\d+)", t)
    if not m:
        return []
    return [x.lower() for x in re.findall(r"^\s*\d+:\s*(\S+\.mat)", t[m.end():], re.I | re.M)[: int(m.group(1))]]


def main(ref: Path, out: Path):
    ref, out = Path(ref), Path(out)
    cmps = {g: {c.name.lower(): c for c in (ref / "cmp" / g).glob("*.cmp")} for g in ("jk", "mots")}
    models = {}
    for g in ("mots", "jk"):
        for f in (ref / "3do" / g).glob("*.3do") if (ref / "3do" / g).exists() else []:
            models[f.name.lower()] = f
    rows = []
    old = {}
    oi = out / "mat_png_index.csv"
    if oi.exists():   # the previous export's non-dflt picks, used only as a late fallback
        for r in csv.DictReader(open(oi, newline="")):
            if r.get("cmp_used") and not r["cmp_used"].endswith("dflt.cmp"):
                old[(r["folder"].split("/")[0], r["name"].lower())] = r["cmp_used"].split("/")[-1].lower()
    files = {g: {} for g in ("jk", "mots")}   # name -> path for followable files, per game
    for g in ("jk", "mots"):
        for kind in ("3do", "spr", "par"):
            d = ref / kind / g
            for f in sorted(d.glob("*.*")) if d.exists() else []:
                files[g].setdefault(f.name.lower(), f)
    for d in sorted((ref / "cog").glob("*")) if (ref / "cog").exists() else []:
        g = "mots" if d.name.lower().endswith(".goo") or d.name.lower() == "unsupported.zip" else "jk"
        for f in d.glob("*.cog"):
            files[g][f.name.lower()] = f
    for g in ("jk", "mots"):   # JK models missing from JK fall back to MotS copies
        for n, f in models.items():
            if n.endswith(".3do"):
                files[g].setdefault(n, f)
    reach_cache = {}

    def reach(g, names):
        """All .mat names reachable from these file names (follows 3do/spr/par/cog)."""
        mats, seen, todo = set(), set(), list(names)
        while todo:
            n = todo.pop()
            if n in seen:
                continue
            seen.add(n)
            if n.endswith(".mat"):
                mats.add(n); continue
            if (g, n) not in reach_cache:
                f = files[g].get(n)
                reach_cache[(g, n)] = refs(f.read_text(errors="ignore")) if f else set()
            todo.extend(reach_cache[(g, n)])
        return mats

    allvotes = {}
    for g in ("jk", "mots"):
        votes = collections.defaultdict(collections.Counter)
        jkls = sorted((ref / "jkl" / g).rglob("*.jkl"))
        static = set()
        for j in jkls:
            if j.name.lower() == "static.jkl":
                static |= refs(j.read_text(errors="ignore"))
        mp = set()   # misc/<game>/*.dat, *.per: multiplayer skins, sabers, items, personalities
        for f in sorted((ref / "misc" / g).glob("*.*")) if (ref / "misc" / g).exists() else []:
            if f.suffix.lower() in (".dat", ".per"):
                mp |= refs(f.read_text(errors="ignore"))
        for j in jkls:
            cm, _m, _md = jkl_info(j)
            if not cm or j.name.lower() == "static.jkl":
                continue
            extra = mp if j.parent.name.lower() in MP_DIRS else set()   # MP/CTF/KFY/saber levels
            for m in reach(g, refs(j.read_text(errors="ignore")) | static | extra):
                votes[m][cm] += 1
        allvotes[g] = votes
    for g in ("jk", "mots"):
        votes, ovotes = allvotes[g], allvotes["mots" if g == "jk" else "jk"]
        def cmp_path(name):
            other = "mots" if g == "jk" else "jk"
            return cmps[g].get(name) or cmps[other].get(name)
        pals = {}
        for sub in ("", "3do"):
            src = ref / "mat" / g / sub
            dst = out / g / sub
            dst.mkdir(parents=True, exist_ok=True)
            for f in sorted(p for p in src.iterdir() if p.suffix.lower() == ".mat"):
                n = f.name.lower()
                folder = f"{g}/{sub}".rstrip("/")
                try:
                    typ, bits, cells, hdr = read_mat(f)
                except Exception as e:  # noqa
                    rows.append([f.name, folder, "", "", "", "", f"error: {e}", ""]); continue
                if cells is None:
                    rows.append([f.name, folder, "", "", "", "", f"skipped: type {typ} (not a texture MAT)", ""]); continue
                if bits == 16:
                    used, how = "", "16-bit"
                else:
                    def mag(c):
                        cp = cmp_path(c)
                        if not cp:
                            return 9.0
                        k = f"{cp.parent.name}/{cp.name}"
                        if k not in pals:
                            pals[k] = read_cmp(cp)
                        return sum(magenta(pals[k][px]) for _w, _h, px in cells) / len(cells)

                    def least(cands):
                        return min(cands, key=lambda c: (round(mag(c), 3), c != FALLBACK[g], c))

                    def top(counter):
                        hi = max(counter.values())
                        tied = sorted(c for c, v in counter.items() if v == hi)
                        return tied[0] if len(tied) == 1 else least(tied)

                    if (g, n) in BY_EYE:
                        best, how = BY_EYE[(g, n)], "by eye"
                    elif votes.get(n):
                        best, how = top(votes[n]), "level"
                    elif ovotes.get(n):
                        best, how = top(ovotes[n]), "other-game level"
                    else:
                        best = None
                        stem = n[:-4]
                        for k in range(len(stem) - 1, 2, -1):
                            sib = collections.Counter()
                            for m2, c2 in votes.items():
                                if m2.startswith(stem[:k]):
                                    sib.update(c2)
                            if sib:
                                best, how = top(sib), f"sibling {stem[:k]}*"
                                break
                        if best and mag(best) > 0.02:
                            alt = least(sorted(c for c in cmps[g] if c != "dflt.cmp"))
                            if mag(alt) < mag(best) - 0.01:
                                best, how = alt, f"best fit (sibling {stem[:k]}* showed magenta)"
                        if not best and (g, n) in old:
                            best, how = old[(g, n)], "previous export"
                        if not best:
                            best, how = least(sorted(c for c in cmps[g] if c != "dflt.cmp")), "best fit (least magenta)"
                    cp = cmp_path(best) or cmp_path(FALLBACK[g])
                    used = f"{cp.parent.name}/{cp.name}"
                    if used not in pals:
                        pals[used] = read_cmp(cp)
                for i, (w, h, px) in enumerate(cells):
                    rgb = rgb16(px, hdr) if bits == 16 else pals[used][px]
                    nm = f"{f.stem}.png" if len(cells) == 1 else f"{f.stem}_c{i}.png"   # same names as the first export
                    Image.fromarray(rgb).save(dst / nm)
                rows.append([f.name, folder, cells[0][0], cells[0][1], len(cells), used, "ok", how])
    with open(out / "mat_png_index.csv", "w", newline="") as fh:
        w = csv.writer(fh); w.writerow(["name", "folder", "width", "height", "cells", "cmp_used", "status", "cmp_source"]); w.writerows(rows)
    c = collections.Counter((r[1].split("/")[0], r[7]) for r in rows if r[6] == "ok")
    print(dict(c))


if __name__ == "__main__":
    main(*sys.argv[1:3])
