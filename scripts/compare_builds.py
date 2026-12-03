# Compares the outputs of the two binaries for every test case: converged or not, SCF steps, total energy, integrated absolute spin density.
# Usage: python3 scripts/compare_builds.py . > results_table.txt
import os, re, sys, statistics
R = sys.argv[1]
rows = []
for root, dirs, files in os.walk(os.path.join(R, "broydenpr")):
    if "run.out" not in files: continue
    case = os.path.relpath(root, os.path.join(R, "broydenpr"))
    res = {}
    for b in ("master0fa", "broydenpr"):
        f = os.path.join(R, b, case, "run.out")
        t = open(f, errors="ignore").read() if os.path.exists(f) else ""
        conv = re.findall(r"SCF run converged in\s+(\d+) steps", t)
        steps = sum(int(x) for x in conv)
        e = re.findall(r"ENERGY\| Total FORCE_EVAL.*?(-?\d+\.\d+)\s*$", t, re.M)
        sp = re.findall(r"Integrated absolute spin density:\s+(-?\d+\.\d+)", t)
        mg = re.findall(r"Total magnetization.*?(-?\d+\.\d+)\s*$", t, re.M) or re.findall(r"Total spin density.*?(-?\d+\.\d+)\s*$", t, re.M)
        ok = bool(conv) and "NOT converged" not in t and bool(e)
        res[b] = (ok, steps, float(e[-1]) if e else None, float(sp[-1]) if sp else None, mg[-1] if mg else None)
    rows.append((case, res))
rows.sort()
H = 27211.386
for c, r in rows:
    a, b = r["master0fa"], r["broydenpr"]
    d = (b[2] - a[2]) * H if a[0] and b[0] else None
    print(f"{c:32s} master {'C' if a[0] else 'NC':2s} {a[1]:5d} {a[2] if a[2] else 0:.9f} {a[3]}  PR {'C' if b[0] else 'NC':2s} {b[1]:5d} {b[2] if b[2] else 0:.9f} {b[3]}  dE_meV {'' if d is None else f'{d:.3f}'}")
for grp in ("fe", "real"):
    sel = [r for c, r in rows if c.startswith(grp)]
    print(grp, "n", len(sel), "master conv", sum(r["master0fa"][0] for r in sel), "PR conv", sum(r["broydenpr"][0] for r in sel))
    both = [(c, r) for c, r in rows if c.startswith(grp) and r["master0fa"][0] and r["broydenpr"][0]]
    if both:
        rat = [(r["broydenpr"][1] / r["master0fa"][1], c) for c, r in both]
        print(grp, "both", len(both), "median ratio PR/master", round(statistics.median([x for x, _ in rat]), 3), "worst", max(rat), "slower", sum(x > 1 for x, _ in rat), "faster", sum(x < 1 for x, _ in rat))
        de = [(abs(r["broydenpr"][2] - r["master0fa"][2]) * H, c) for c, r in both]
        print(grp, "max |dE| meV", max(de))
        print(grp, "different (>0.1 meV or |dspin|>0.01):", [c for c, r in both if abs(r["broydenpr"][2]-r["master0fa"][2])*H > 0.1 or (r["broydenpr"][3] is not None and r["master0fa"][3] is not None and abs(r["broydenpr"][3]-r["master0fa"][3]) > 0.01)])
