"""Consistency checks that need no random-number generator: they read the transcribed sheets,
compare.csv and blocks.csv (both written by replay.py; run it first). Needs numpy and scipy."""
import csv
from collections import defaultdict
from pathlib import Path

import numpy as np
from scipy import stats

HERE = Path(__file__).resolve().parent
SHEETS = {"ed4d": "Extended Data Fig. 4d", "ed4f": "Extended Data Fig. 4f", "fig1f": "Fig 1f",
          "fig3c": "Fig. 3c", "fig4g": "Fig. 4g", "fig5e": "Fig. 5e"}
LABEL_COL = {"ed4d": True, "ed4f": True, "fig1f": False, "fig3c": True, "fig4g": True, "fig5e": True}
HEADER_ROW = {"ed4d": True, "ed4f": True, "fig1f": True, "fig3c": True, "fig4g": False, "fig5e": True}


def table(name):
    with open(HERE / f"{name}.csv", newline="", encoding="utf-8") as fh:
        return list(csv.reader(fh))


def col_letter(i):
    s, i = "", i + 1
    while i:
        i, r = divmod(i - 1, 26)
        s = chr(65 + r) + s
    return s


compare = list(csv.DictReader(open(HERE / "compare.csv", encoding="utf-8")))
blocks = list(csv.DictReader(open(HERE / "blocks.csv", encoding="utf-8")))

print("1. Which numeric cells of each sheet are reproduced")
claimed = defaultdict(set)
shifted = defaultdict(set)
for r in compare:
    (shifted if r["block"].endswith(("cell10", "line1")) else claimed)[r["sheet"]].add(r["cell"])
total = 0
for name, sheet in SHEETS.items():
    t = table(name)
    cells = []
    for ri, row in enumerate(t):
        if HEADER_ROW[name] and ri == 0:
            continue
        for ci, v in enumerate(row):
            if LABEL_COL[name] and ci == 0:
                continue
            if v != "":
                cells.append((col_letter(ci) + str(ri + 1), v))
    rest = [(a, v) for a, v in cells if a not in claimed[sheet] and a not in shifted[sheet]]
    total += len(cells)
    dec = defaultdict(int)
    for a, v in rest:
        dec[len(v.split(".")[1]) if "." in v else 0] += 1
    print(f"   {sheet:24s} {len(cells):4d} numeric cells: {len(claimed[sheet]):4d} reproduced, "
          f"{len(shifted[sheet])} equal to a generated value plus/minus 10, {len(rest)} not reproduced"
          + (f" (printed decimals of those: {dict(sorted(dec.items()))})" if rest else ""))
    if rest and len(rest) <= 60:
        print("      not reproduced:", " ".join(a for a, _ in rest))

print("\n2. Stream positions used by more than one block (randn, MATLAB rng(0))")
use = defaultdict(list)
for b in blocks:
    if b["stream"] != "randn":
        continue
    n = int(b["last"]) - int(b["first"]) + 1
    for k in range(n):
        use[int(b["position_of_first"]) + k].append((b["block"], b["sheet"]))
pairs = defaultdict(int)
for pos, lst in use.items():
    for i in range(len(lst)):
        for j in range(i + 1, len(lst)):
            pairs[(lst[i][0].split("-")[0] + " " + lst[i][1], lst[j][0].split("-")[0] + " " + lst[j][1])] += 1
for (x, y), n in sorted(pairs.items()):
    print(f"   {x}  /  {y}: {n} shared stream positions")
print(f"   {sum(1 for v in use.values() if len(v) > 1)} of {len(use)} used positions are shared by two or more blocks")

print("\n3. Stream positions covered (randn) and gaps between them")
pos = sorted(use)
runs, start = [], pos[0]
for p, q in zip(pos, pos[1:] + [None]):
    if q != p + 1:
        runs.append((start, p))
        start = q
print("   covered:", ", ".join(f"{a}-{b}" for a, b in runs))
print("   gaps inside 100-420:", ", ".join(f"{b + 1}-{c - 1}" for (a, b), (c, d) in zip(runs, runs[1:]) if 100 <= b < 420))
print("   gaps inside 1600-2010:", ", ".join(f"{b + 1}-{c - 1}" for (a, b), (c, d) in zip(runs, runs[1:]) if 1600 <= b < 2010))

print("\n4. Fig. 3c: each channel is uniform on an interval centred on a round value")
for b in blocks:
    if b["sheet"] == "Fig. 3c":
        a, w = float(b["a"]), float(b["b"])
        print(f"   {b['block']:14s} interval {a:.6f} to {a + w:.6f}, centre {a + w / 2:.6f}, half-width/centre {w / 2 / (a + w / 2):.4f}")

print("\n5. The paper's own statistics, recomputed from the sheet values")
t = table("fig1f")
cols = np.array([[float(r[c]) for r in t[1:]] for c in range(4)])
print("   Fig 1f (caption: n = 24, one-way ANOVA and Dunnett vs light healthy rat; p = 0.9828, <0.0001, 0.1516)")
print("   group means:", np.round(cols.mean(1), 2), "SDs:", np.round(cols.std(1, ddof=1), 2))
d = stats.dunnett(cols[1], cols[2], cols[3], control=cols[0])
fmt = lambda p: "<0.0001" if p < 1e-4 else f"{p:.4f}"
print("   Dunnett vs light healthy: US healthy %s, light blind %s, US blind %s" % tuple(fmt(p) for p in d.pvalue))
t = table("fig5e")
print("   Fig 5e (caption: n = 8 per group, Dunnett vs Control_Normal; p = 0.002, 0.0018)")
for ri in (1, 2, 3):
    v = np.array([float(x) for x in t[ri][1:33]])
    g = [v[0:8], v[8:16], v[16:24], v[24:32]]
    p = stats.dunnett(g[1], g[2], g[3], control=g[0]).pvalue
    print(f"   {t[ri][0]:18s} Dunnett p (Control_Blind, Normal, Blind) = {fmt(p[0])}, {fmt(p[1])}, {fmt(p[2])}")
t = table("ed4d")
print("   Extended Data Fig. 4d (text: no significant change; n = 8): Welch t, Before vs After")
for ri in range(1, 5):
    b = np.array([float(x) for x in t[ri][1:9]])
    a = np.array([float(x) for x in t[ri][10:18]])
    print(f"   {t[ri][0]:7s} means {b.mean():.2f} / {a.mean():.2f}, p = {stats.ttest_ind(b, a, equal_var=False).pvalue:.3f}")

print("\n6. Fig. 5d, last row, against Fig. 5e 'Anticipatory lick'")
e = table("fig5e")
d5 = table("fig5d")
anti = sorted(float(x) for x in e[2][17:33])
last = sorted(float(x) for x in d5[-1])
print(f"   16 values equal as sets: {anti == last}; the Control_Normal and Control_Blind cells (B3:Q3) are not in Fig. 5d")
print("   Fig. 5e cells matched by the generator: Baseline Control_Blind/Normal/Blind (24), Anticipatory lick Control_Normal/Control_Blind (16)")
print("   Fig. 5e cells not matched: Baseline Control_Normal (8, printed as 0.675 ...), Anticipatory lick Normal/Blind (16), Water lick (32)")

print("\n7. Fig. 4g: 80 values per frequency row; caption says n = 8 animals")
t = table("fig4g")
print("   values per row:", [len([x for x in r[1:] if x != ""]) for r in t])
