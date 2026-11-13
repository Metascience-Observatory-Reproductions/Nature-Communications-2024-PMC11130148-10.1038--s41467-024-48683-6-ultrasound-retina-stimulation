"""Regenerate the published values of Lu et al. (Nat. Commun. 2024, Source Data) from MATLAB's
default random streams and compare every cell.

Streams (NumPy only):
  rand   MATLAB rng('default') / rng(0), then rand: NumPy RandomState(5489).random_sample.
  randn  MATLAB rng(0), then randn. MATLAB's ziggurat is not documented, so the exact stream is
         read from matlab_randn_seed0.txt (the first 4000 values of `rng(0); randn(4000,1)`, written
         by MATLAB R2026b). An independent NumPy reimplementation of the ziggurat from the MT19937
         words is run as a cross-check (see zig_randn).

A cell counts as reproduced when |published - generated| <= half the last printed digit (15
significant digits) plus 4 floating-point spacings. `generated` in compare.csv is the exact value
before rounding. Writes compare.csv and blocks.csv; exits non-zero on any mismatch.
"""
import csv
import math
import sys
from decimal import Decimal
from pathlib import Path

import numpy as np

HERE = Path(__file__).resolve().parent
EPS = np.finfo(float).eps

# id, csv, orient, line, first, last, stream, position of `first`, a, b, mode
#   generated = a + b * draw[position + (cell - first)]
#   mode 'absfloor' (Fig. 4g): v = |a + b * draw|, and 1.5 is added when v < 2
BLOCKS = [
    ('ED4d-a1-After', 'ed4d', 'row', 1, 10, 17, 'randn', 176, 30.9, 2.55, 'lin'),
    ('ED4d-b1-Before', 'ed4d', 'row', 2, 1, 8, 'randn', 104, 21.4, 1.5, 'lin'),
    ('ED4d-b1-After', 'ed4d', 'row', 2, 11, 17, 'randn', 121, 22.62, 3.0, 'lin'),
    ('ED4d-a2-Before', 'ed4d', 'row', 3, 1, 8, 'randn', 128, 32.39, 2.1, 'lin'),
    ('ED4d-a2-After', 'ed4d', 'row', 3, 10, 17, 'randn', 160, 33.17, 1.55, 'lin'),
    ('ED4d-b2-Before', 'ed4d', 'row', 4, 1, 8, 'randn', 136, 21.82, 2.0, 'lin'),
    ('ED4d-b2-After', 'ed4d', 'row', 4, 10, 17, 'randn', 168, 22.12, 2.05, 'lin'),
    ('ED4f-GCL-Unexposed', 'ed4f', 'row', 1, 1, 9, 'randn', 227, 15.1, 1.2, 'lin'),
    ('ED4f-GCL-Exposed', 'ed4f', 'row', 1, 10, 18, 'randn', 254, 15.6, 1.2, 'lin'),
    ('ED4f-INL-Unexposed', 'ed4f', 'row', 2, 1, 9, 'randn', 236, 27.4, 3.1, 'lin'),
    ('ED4f-INL-Exposed', 'ed4f', 'row', 2, 10, 18, 'randn', 263, 27.9, 3.1, 'lin'),
    ('ED4f-ONL-Unexposed', 'ed4f', 'row', 3, 1, 9, 'randn', 245, 52.7, 6.9, 'lin'),
    ('ED4f-ONL-Exposed', 'ed4f', 'row', 3, 10, 18, 'randn', 272, 53.7, 6.9, 'lin'),
    ('F1f-light-healthy', 'fig1f', 'col', 0, 2, 24, 'randn', 300, 54.7, 15.3, 'lin'),
    ('F1f-US-healthy', 'fig1f', 'col', 1, 1, 24, 'randn', 323, 55.2, 15.3, 'lin'),
    ('F1f-light-blind', 'fig1f', 'col', 2, 1, 24, 'randn', 395, 7.0, 1.3, 'lin'),
    ('F1f-US-blind', 'fig1f', 'col', 3, 1, 24, 'randn', 371, 46.2, 15.3, 'lin'),
    ('F3c-Channel1', 'fig3c', 'col', 1, 1, 8, 'rand', 256, 0.1975, 0.105, 'lin'),
    ('F3c-Channel2', 'fig3c', 'col', 2, 1, 8, 'rand', 264, 2.5294947236220326, 5.441010552755937, 'lin'),
    ('F3c-Channel3', 'fig3c', 'col', 3, 1, 8, 'rand', 272, 11.877618497830541, 12.744763004338886, 'lin'),
    ('F3c-Channel4', 'fig3c', 'col', 4, 1, 8, 'rand', 280, 0.215, 0.07, 'lin'),
    ('F3c-Channel5', 'fig3c', 'col', 5, 1, 8, 'rand', 288, 0.68, 0.14, 'lin'),
    ('F3c-Channel6', 'fig3c', 'col', 6, 1, 8, 'rand', 296, 16.717366879724715, 16.56526624055053, 'lin'),
    ('F3c-Channel7', 'fig3c', 'col', 7, 1, 8, 'rand', 304, 2.3178070668353348, 5.364385866329331, 'lin'),
    ('F3c-Channel8', 'fig3c', 'col', 8, 1, 8, 'rand', 312, 0.18875, 0.1225, 'lin'),
    ('F4g-1Hz-1-80', 'fig4g', 'row', 0, 1, 80, 'randn', 137, 44.3, 2.7, 'absfloor'),
    ('F4g-3Hz-1-32', 'fig4g', 'row', 1, 1, 32, 'randn', 217, 32.3, 4.1, 'absfloor'),
    ('F4g-3Hz-33-80', 'fig4g', 'row', 1, 33, 80, 'randn', 249, 39.3, 3.9, 'absfloor'),
    ('F4g-5Hz-1-32', 'fig4g', 'row', 2, 1, 32, 'randn', 297, 21.3, 5.2, 'absfloor'),
    ('F4g-5Hz-33-80', 'fig4g', 'row', 2, 33, 80, 'randn', 329, 40.1, 3.9, 'absfloor'),
    ('F4g-10Hz-1-32', 'fig4g', 'row', 3, 1, 32, 'randn', 1609, 3.4, 5.2, 'absfloor'),
    ('F4g-10Hz-33-48', 'fig4g', 'row', 3, 33, 48, 'randn', 1641, 25.1, 2.2, 'absfloor'),
    ('F4g-10Hz-49-80', 'fig4g', 'row', 3, 49, 80, 'randn', 1657, 37.1, 3.9, 'absfloor'),
    ('F4g-13Hz-1-48', 'fig4g', 'row', 4, 1, 48, 'randn', 1689, 3.4, 5.2, 'absfloor'),
    ('F4g-13Hz-49-64', 'fig4g', 'row', 4, 49, 64, 'randn', 1737, 21.1, 2.8, 'absfloor'),
    ('F4g-13Hz-65-80', 'fig4g', 'row', 4, 65, 80, 'randn', 1753, 34.1, 5.9, 'absfloor'),
    ('F4g-15Hz-1-48', 'fig4g', 'row', 5, 1, 48, 'randn', 1769, 3.1, 2.9, 'absfloor'),
    ('F4g-15Hz-49-64', 'fig4g', 'row', 5, 49, 64, 'randn', 1817, 12.1, 4.2, 'absfloor'),
    ('F4g-15Hz-65-80', 'fig4g', 'row', 5, 65, 80, 'randn', 1833, 19.9, 2.9, 'absfloor'),
    ('F4g-18Hz-1-48', 'fig4g', 'row', 6, 1, 48, 'randn', 1929, 3.4, 2.2, 'absfloor'),
    ('F4g-18Hz-49-80', 'fig4g', 'row', 6, 49, 80, 'randn', 1977, 2.7, 5.2, 'absfloor'),
    ('F5e-Baseline', 'fig5e', 'row', 1, 9, 32, 'randn', 3284, 0.57, 0.2, 'lin'),
    ('F5e-Anticipatory-lick', 'fig5e', 'row', 2, 1, 16, 'randn', 3308, 0.57, 0.2, 'lin'),
]

# cells equal to a + b * draw plus a constant: id, csv, orient, line, cell, stream, position, a, b, offset
SHIFTED = [
    ('ED4d-b1-After-cell10', 'ed4d', 'row', 2, 10, 'randn', 120, 22.62, 3.0, -10.0),
    ('F1f-light-healthy-line1', 'fig1f', 'col', 0, 1, 'randn', 299, 54.7, 15.3, 10.0),
]

SHEET = {'fig1f': 'Fig 1f', 'fig3c': 'Fig. 3c', 'fig4g': 'Fig. 4g', 'fig5e': 'Fig. 5e', 'ed4d': 'Extended Data Fig. 4d', 'ed4f': 'Extended Data Fig. 4f'}


def col_letter(i):
    s = ""
    i += 1
    while i:
        i, r = divmod(i - 1, 26)
        s = chr(65 + r) + s
    return s


def zig_randn(n):
    """MATLAB randn(n,1) after rng(0), rebuilt from the MT19937 words (cross-check only).
    Two words per draw: u = 2*J/2^52 - 1 with J = (w0 >> 3) * 2^24 + (w1 & 0xFFFFFF), layer
    255 - (w1 >> 24) of a 256-layer ziggurat; the wedge test and the tail use 53-bit uniforms
    from word pairs. Agrees with MATLAB to about 1e-14."""
    rs = np.random.RandomState(5489)
    w = [int(v) for v in rs.randint(0, 2**32, size=int(n * 2.2) + 200, dtype=np.uint64)]
    f = lambda t: math.exp(-t * t / 2)
    r = 3.6541528853610088
    v = r * f(r) + math.sqrt(math.pi / 2) * math.erfc(r / math.sqrt(2))
    x = [0.0] * 257
    x[0], x[1] = v / f(r), r
    for i in range(2, 256):
        x[i] = math.sqrt(-2 * math.log(v / x[i - 1] + f(x[i - 1])))
    u53 = lambda p: ((w[p] >> 5) * 67108864 + (w[p + 1] >> 6)) / 9007199254740992
    out, p = [], 0
    while len(out) < n:
        i = 255 - (w[p + 1] >> 24)
        u = ((w[p] >> 3) * (1 << 24) + (w[p + 1] & 0xFFFFFF)) / 2**52 - 1
        cand = u * x[i]
        if abs(u) < x[i + 1] / x[i]:
            out.append(cand)
            p += 2
        elif i == 0:
            p += 2
            while True:
                t = -math.log(u53(p)) / r
                y = -math.log(u53(p + 2))
                p += 4
                if y + y >= t * t:
                    break
            out.append(r + t if u > 0 else -(r + t))
        else:
            y = f(x[i]) + u53(p + 2) * (f(x[i + 1]) - f(x[i]))
            if y < f(cand):
                out.append(cand)
            p += 4
    return np.array(out)


def tolerance(text, pub, gen):
    digits = text.replace("-", "").replace(".", "").lstrip("0")
    if len(digits) >= 13:                            # a full 15-significant-digit Excel value
        half = 0.5 * 10.0 ** (math.floor(math.log10(abs(pub))) - 14)
    else:
        half = 0.5 * 10.0 ** Decimal(text).as_tuple().exponent
    return half + 4 * EPS * max(abs(pub), abs(gen))


def transform(p, mode):
    if mode == "absfloor":
        p = abs(p)
        return p + 1.5 if p < 2 else p
    return p


def main():
    z_file = np.loadtxt(HERE / "matlab_randn_seed0.txt")
    streams = {"randn": z_file, "rand": np.random.RandomState(5489).random_sample(400)}
    z_np = zig_randn(len(z_file))
    print(f"NumPy ziggurat vs MATLAB randn export: max |difference| over {len(z_file)} draws = "
          f"{np.max(np.abs(z_np - z_file)):.1e}")
    tables = {}
    for name in SHEET:
        with open(HERE / f"{name}.csv", newline="", encoding="utf-8") as fh:
            tables[name] = list(csv.reader(fh))

    def cell(name, orient, line, i):
        t = tables[name]
        r, c = (line, i) if orient == "row" else (i, line)
        return t[r][c], col_letter(c) + str(r + 1), (t[r][0] if orient == "row" else t[0][c]), (t[0][c] if orient == "row" else (t[r][0] or str(r)))

    rows, blocks_out, bad, np_ok, np_n = [], [], 0, 0, 0
    n_neg = n_floor = 0                  # Fig. 4g cells: negative a + b*draw, and below 2 after abs()
    tot = {}
    for bid, name, orient, line, i0, i1, stream, pos0, a, b, mode in BLOCKS:
        zs = streams[stream]
        ok = 0
        for i in range(i0, i1 + 1):
            text, addr, rlab, clab = cell(name, orient, line, i)
            pub = float(text)
            pos = pos0 + i - i0
            gen = transform(a + b * zs[pos], mode)
            if mode == "absfloor":
                n_neg += a + b * zs[pos] < 0
                n_floor += abs(a + b * zs[pos]) < 2
            tol = tolerance(text, pub, gen)
            ok += abs(pub - gen) <= tol
            if stream == "randn":
                np_n += 1
                np_ok += abs(pub - transform(a + b * z_np[pos], mode)) <= 1e-12 * max(1.0, abs(pub))
            d = pub - gen
            rows.append([SHEET[name], addr, rlab, clab, bid, pos, text, repr(float(gen)), "0" if d == 0 else f"{d:.2e}"])
        n = i1 - i0 + 1
        bad += n - ok
        t = tot.setdefault(name, [0, 0])
        t[0] += ok
        t[1] += n
        blocks_out.append([bid, SHEET[name], orient, line, i0, i1, stream, pos0, a, b, mode, f"{ok} of {n}"])
    for bid, name, orient, line, i, stream, pos, a, b, off in SHIFTED:
        text, addr, rlab, clab = cell(name, orient, line, i)
        pub = float(text)
        gen = a + b * streams[stream][pos]
        d = pub - gen
        rows.append([SHEET[name], addr, rlab, clab, bid, pos, text, repr(float(gen)), f"{d:.2e}"])
        shifted_ok = abs(d - off) <= 1e-9
        print(f"shifted cell {bid}: published - generated = {d:.12f} (expected {off:+.1f}) {'ok' if shifted_ok else 'UNEXPECTED'}")
        bad += not shifted_ok
    with open(HERE / "compare.csv", "w", newline="", encoding="utf-8") as fh:
        w = csv.writer(fh)
        w.writerow(["sheet", "cell", "row", "column", "block", "stream_position", "published", "generated", "diff"])
        w.writerows(rows)
    with open(HERE / "blocks.csv", "w", newline="", encoding="utf-8") as fh:
        w = csv.writer(fh)
        w.writerow(["block", "sheet", "orient", "line", "first", "last", "stream", "position_of_first", "a", "b", "mode", "reproduced"])
        w.writerows(blocks_out)
    n_all = n_ok = 0
    for name, (ok, n) in tot.items():
        print(f"{SHEET[name]:24s} {ok:4d} of {n:4d} reproduced")
        n_ok += ok
        n_all += n
    print(f"Fig. 4g: {n_neg} cells come from a negative a + b*draw (published as its absolute value); "
          f"{n_floor} cells are below 2 after abs() and carry +1.5")
    print(f"with the NumPy ziggurat instead of the exported stream (tolerance 1e-12 relative): {np_ok} of {np_n} randn cells")
    print(f"{n_ok} of {n_all} cells reproduced")
    sys.exit(0 if (bad == 0 and n_ok == n_all) else 1)


if __name__ == "__main__":
    main()
