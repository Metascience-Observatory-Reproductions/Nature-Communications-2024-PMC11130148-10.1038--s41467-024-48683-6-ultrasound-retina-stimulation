"""Search every numeric run of five or more cells in every sheet of the Source Data workbook
(sources/41467_2024_48683_MOESM4_ESM.xlsx, from the PMC Open Access bucket) for an affine image of
a window of the exported MATLAB randn stream (first 4000 draws after rng(0)) or of the first
16000 rand draws (rng('default')). A window of 5 cells matches when it is a + b*draw to within
1e-9 in correlation. Prints, per sheet, how many numeric cells fall in a matching window.
Needs openpyxl; the workbook is not committed."""
from pathlib import Path

import numpy as np
import openpyxl

HERE = Path(__file__).resolve().parent
L = 5
zn = np.loadtxt(HERE / "matlab_randn_seed0.txt")
zu = np.random.RandomState(5489).random_sample(16000)


def windows(z):
    w = z[np.arange(len(z) - L + 1)[:, None] + np.arange(L)]
    w = w - w.mean(1, keepdims=True)
    return w / np.linalg.norm(w, axis=1, keepdims=True)


W = {"randn": windows(zn), "rand": windows(zu)}
wb = openpyxl.load_workbook(HERE / "sources" / "41467_2024_48683_MOESM4_ESM.xlsx", data_only=True)
for ws in wb.worksheets:
    grid = [[c.value for c in r] for r in ws.iter_rows()]
    cells = {(i, j) for i, r in enumerate(grid) for j, v in enumerate(r)
             if isinstance(v, (int, float)) and not isinstance(v, bool)}
    hit = {k: set() for k in W}
    lines = [[(i, j) for j in range(len(grid[i]))] for i in range(len(grid))]
    lines += [[(i, j) for i in range(len(grid))] for j in range(ws.max_column)]
    for line in lines:
        run = []
        for rc in line + [None]:
            if rc is not None and rc in cells:
                run.append(rc)
                continue
            for s in range(len(run) - L + 1):
                y = np.array([grid[i][j] for i, j in run[s:s + L]], float)
                y = y - y.mean()
                if np.linalg.norm(y) < 1e-12:
                    continue
                y /= np.linalg.norm(y)
                for k, M in W.items():
                    if (np.abs(M @ y) > 1 - 1e-9).any():
                        hit[k].update(run[s:s + L])
            run = []
    print(f"{ws.title:24s} {len(cells):4d} numeric cells; in a matching window: "
          f"randn {len(hit['randn']):4d}, rand {len(hit['rand']):4d}")
