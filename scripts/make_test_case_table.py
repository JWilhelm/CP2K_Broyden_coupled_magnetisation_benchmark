"""Writes the table of all test cases (Markdown): converged or not and SCF steps with the current CP2K master 0fa5e2d5b4 and with this PR.
Usage: python3 scripts/make_test_case_table.py <benchmark folder> <test set folder> ... > table.md"""
import re
import sys
from pathlib import Path

HARTREE_TO_MEV = 27211.386
SET_NAMES = {"fe": "Fe set", "real/fm": "magnetic crystals, start moments", "real/off": "magnetic crystals, no start moments",
             "real/one": "magnetic crystals, DFT+U"}
repo = Path(sys.argv[1])


def scf_result(out_file):
    text = out_file.read_text(errors="ignore") if out_file.exists() else ""
    steps = re.findall(r"SCF run converged in\s+(\d+) steps", text)
    energy = re.findall(r"ENERGY\| Total FORCE_EVAL.*?(-?\d+\.\d+)\s*$", text, re.M)
    converged = bool(steps) and "NOT converged" not in text and bool(energy)
    n_steps = int(steps[-1]) if converged else len(re.findall(r"^\s+\d+ \S+/Diag\.", text, re.M))
    return converged, n_steps, float(energy[-1]) if converged else None


def setting(inp_file):
    text = inp_file.read_text()
    kp = re.search(r"SCHEME\s+MONKHORST-PACK\s+(\d+)\s+(\d+)\s+(\d+)", text)
    alpha = re.search(r"^\s*ALPHA\s+(\S+)", text, re.M)
    temp = re.search(r"ELECTRONIC_TEMPERATURE\s+\[K\]\s+(\S+)", text)
    parts = ["x".join(kp.groups()) + " k-points" if kp else "Γ point"]
    if alpha:
        parts.append(f"ALPHA {alpha.group(1)}")
    if temp:
        parts.append(f"{temp.group(1)} K")
    return ", ".join(parts)


MAGNETIC_ORDER = {"FM": "ferromagnetic", "AFM": "antiferromagnetic", "AFM2": "antiferromagnetic, type II",
                  "AAFM": "antiferromagnetic, A type", "GAFM": "antiferromagnetic, G type", "FiM": "ferrimagnetic",
                  "Neel": "Néel antiferromagnetic"}


def system_name(test_set, case):
    if test_set == "fe":
        m = re.match(r"Fe2_d([\d.]+)_a", case)
        return f"Fe₂ dimer, {m.group(1)} Å" if m else "bcc Fe"
    parts = case.split("_")
    formula = re.sub(r"(?<=[A-Za-z])(\d)", lambda d: "₀₁₂₃₄₅₆₇₈₉"[int(d.group(1))], parts[0])
    structure = " ".join(p for p in parts[1:-1]).replace("2D", "monolayer")
    return f"{structure} {formula} ({MAGNETIC_ORDER[parts[-1]]})".strip()


print("| test set | system | input folder | setting | current CP2K master 0fa5e2d5b4 | this PR | energy PR − master (meV) |")
print("|---|---|---|---|---|---|---|")
for test_set in sys.argv[2:]:
    for case_dir in sorted((repo / "broydenpr" / test_set).iterdir()):
        case = case_dir.name
        master = scf_result(repo / "master0fa" / test_set / case / "run.out")
        pr = scf_result(case_dir / "run.out")
        cells = [f"converged, {r[1]} steps" if r[0] else f"not converged in {r[1]} steps" for r in (master, pr)]
        d_e = f"{(pr[2] - master[2]) * HARTREE_TO_MEV + 0.0:.1f}".replace("-0.0", "0.0") if master[0] and pr[0] else ""
        print(f"| {SET_NAMES[test_set]} | {system_name(test_set, case)} | `{test_set}/{case}` | {setting(case_dir / 'run.inp')} | {cells[0]} | {cells[1]} | {d_e} |")
