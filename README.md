# Benchmark: Broyden mixing with one common history for total density and magnetisation

## What is tested

A spin-polarised SCF with Broyden mixing mixes two channels: the total density (spin up plus spin down) and the magnetisation density (spin up minus spin down). In the current CP2K master 0fa5e2d5b4, `broyden_mixing` and `modified_broyden_mixing` keep one Broyden history for the total density and a separate one for the magnetisation, so the update of each channel ignores how the other one responds. Magnetic metals and oxides then often do not converge. This benchmark runs 65 spin-polarised inputs once with the current CP2K master 0fa5e2d5b4 and once with the same code plus the change, and compares whether the SCF converges, the number of SCF steps, the total energy and the integrated absolute spin density.

The change (+148/-127 lines in `src/qs_gspace_mixing.F`, no new keyword):

- The residual norms and the Broyden coefficients are built from both channels together, so there is one common history.
- Each channel keeps its own mixing parameter (`ALPHA` for the total density, `ALPHA_MAG` for the magnetisation) and its own Kerker factor.
- With one spin channel the arithmetic is the same as before.

## Cases

All cases use PBE, diagonalisation, Broyden mixing (`METHOD BROYDEN_MIXING`) and Fermi-Dirac smearing. The inputs of the two binaries are identical.

| folder | cases | content |
|---|---|---|
| `fe/` | 12 | bcc Fe with 2x2x2, 3x3x3, 4x4x4 k-points (`Fe_bcc_k2`, `_k3`, `_k4`) and the Fe₂ dimer at 2.0, 2.2, 2.5 Å (`Fe2_d2.0`, `_d2.2`, `_d2.5`), each with `ALPHA` 0.1 and 0.2 (`_a0.1`, `_a0.2`); 1000 K, start moment only through `MULTIPLICITY`, `EPS_SCF 1e-6`, `MAX_SCF 200` |
| `real/fm/` | 14 | magnetic crystals (Fe, Co, Ni, Cr, MnO, FeO, CoO, NiO, Fe₂O₃, Fe₃O₄, CoFe₂O₄, KCuF₃, NaOsO₃, Sr₂FeMoO₆) with atomic start moments (`MAGNETIZATION` per kind); `ALPHA 0.2` |
| `real/off/` | 14 | the same 14 crystals without start moments (no `MAGNETIZATION`) |
| `real/one/` | 25 | transition-metal oxides and fluorides, a 2D magnet (MnPS₃), lanthanides and actinides, all with DFT+U (`PLUS_U_METHOD LOWDIN`), `ALPHA 0.2`, `BETA 0.5`, `ALPHA_MAG 0.8`, `BETA_MAG 0`, `EPS_SCF 1e-7`, `MAX_SCF 300` |

The 12 Fe cases are hard on purpose (small k-meshes, dimer with stretched bond). The 53 inputs in `real/` are production-like inputs with k-meshes from 4x4x6 and 9x9x1 (2D) to 14x14x14 and smearing at 300 K or 1000 K.

## The two binaries

- `master0fa`: the current CP2K master, commit 0fa5e2d5b4.
- `broydenpr`: the same commit 0fa5e2d5b4 plus the change.

## Repeated runs

The step count of a long SCF run varies from run to run of the same binary, and a case close to the convergence limit can converge in one run and not in the next. Three such cases were therefore run 5 more times with each binary, with identical inputs (`repeats/`): `Fe2_d2.5_a0.1`, `Fe2_d2.2_a0.1` and `Ce_fcc_FM`.

## Folder layout

```
master0fa/fe/<case>/run.inp, run.out               12 Fe cases, current CP2K master 0fa5e2d5b4
master0fa/real/fm/<case>/run.inp, run.out          14 crystals with start moments
master0fa/real/off/<case>/run.inp, run.out         the same 14 crystals without start moments
master0fa/real/one/<case>/run.inp, run.out         25 DFT+U systems
broydenpr/...                                      the same tree, 0fa5e2d5b4 plus the change
repeats/master0fa/<case>/r1 ... r5/run.inp, run.out   5 identical runs of Fe2_d2.5_a0.1, Fe2_d2.2_a0.1, Ce_fcc_FM
repeats/broydenpr/<case>/r1 ... r5/run.inp, run.out   the same with the change
scripts/run_all.sh                                 runs every case with its binary inside one Slurm allocation
scripts/compare_builds.py                          builds results_table.txt from the outputs
scripts/plot_residuals.py                          draws figures/ from the bcc Fe outputs
figures/residuals_bcc_Fe_k4.png                    density residual per SCF step, bcc Fe 4x4x4 k-points, ALPHA 0.2
figures/residuals_bcc_Fe_k2.png                    the same for bcc Fe 2x2x2 k-points
results_table.txt                                  per-case table
```

## How to reproduce

1. Build CP2K twice: commit 0fa5e2d5b4 and the same commit plus the change.
2. Set `CP2K_MASTER` and `CP2K_PR` to the two `cp2k.psmp` binaries (and `CP2K_DATA_DIR`), then run `scripts/run_all.sh` from the benchmark folder inside a Slurm allocation of 128 cores. The Fe cases use 8 MPI ranks x 2 OpenMP threads, the others 4 MPI ranks x 8 OpenMP threads; several cases share the node.
3. `python3 scripts/compare_builds.py . > results_table.txt`

## Results

`results_table.txt` has one line per case. Columns: case, then for the current CP2K master 0fa5e2d5b4 (`master`) and for the change (`PR`): `C` (converged) or `NC` (not converged within `MAX_SCF`), number of SCF steps, total energy in Ha, integrated absolute spin density; last column `dE_meV`: total energy with the change minus total energy with the current CP2K master 0fa5e2d5b4, in meV, given when both converge. For a run that did not converge the step count is printed as 0, and energy and spin density are the last printed values (0 and `None` if CP2K printed none). The lines at the end give the counts per group.

One example from the table:

| `fe/Fe_bcc_k2_a0.2` (bcc Fe, 2x2x2 k-points, `ALPHA 0.2`) | SCF | total energy |
|---|---|---|
| the current CP2K master 0fa5e2d5b4 | not converged in 200 steps (residual 1.2e-3) | |
| with the change | converged in 26 steps | -247.184066200 Ha |

### 12 Fe cases

- 3 of 12 converge with the current CP2K master 0fa5e2d5b4. With the change 11 of 12 converge, and the twelfth, the Fe₂ dimer at 2.2 Å with `ALPHA 0.1` (`Fe2_d2.2_a0.1`), converges in some runs only: in the run of `results_table.txt` (195 steps) and in 2 of 5 repeated runs.
- In the 3 cases that converge with both, the change needs fewer steps in all 3 (median 0.45 of the steps of the current CP2K master 0fa5e2d5b4) and the energies agree within 0.18 meV.
- Repeated runs (only these two Fe cases were repeated; the other 10 were run once): `Fe2_d2.5_a0.1` converges in 0 of 5 runs with the current CP2K master 0fa5e2d5b4 and in 5 of 5 with the change; `Fe2_d2.2_a0.1` in 0 of 5 and in 2 of 5.

### 53 magnetic crystals and DFT+U systems

- 43 of 53 converge with the current CP2K master 0fa5e2d5b4, 52 of 53 with the change. No case converges with the current CP2K master 0fa5e2d5b4 only.
- The one case that fails with both is fcc Ce (`real/one/Ce_fcc_FM`, DFT+U, 14x14x14 k-points, 1000 K): the residual oscillates between 2e-3 and 2e-1 for all 300 SCF steps. In the 5 repeated runs it converges in 0 of 5 with the current CP2K master 0fa5e2d5b4 and in 1 of 5 with the change.
- Of the 43 cases that converge with both, the median ratio of SCF steps (change / current CP2K master 0fa5e2d5b4) is 1.0: 14 need more steps, 12 fewer, 17 the same number.
- 40 of these 43 end in the same state: energies within 1.4 meV and the same integrated absolute spin density. The largest differences are MnO 1.3 meV and Gd 0.39 meV, of the size of the energy change in their last SCF steps, and Cr 0.43 meV, non-magnetic with both binaries.
- 3 end in a different state:

| case | the current CP2K master 0fa5e2d5b4 | with the change | energy with the change minus current master |
|---|---|---|---|
| `real/fm/CoO_AFM2` | non-magnetic, 76 steps | antiferromagnetic, 43 steps | -1342 meV |
| `real/fm/NiO_AFM2` | non-magnetic, 50 steps | antiferromagnetic, 101 steps | -180 meV |
| `real/one/Md_fcc_FM` | 185 steps | 188 steps | +1333 meV |

For CoO and NiO the current CP2K master 0fa5e2d5b4 ends non-magnetic, while the change reaches the antiferromagnetic state of lower energy; NiO is also the largest slowdown in steps (50 to 101), for a different final state. For fcc Md both binaries end far above the lowest state known for this input (7.4 eV above it with the current CP2K master 0fa5e2d5b4, 8.8 eV with the change), so neither result is the ground state; here the change is worse by 1333 meV.

## Changed regtest references

The change moves 6 reference values of 5 spin-polarised CP2K regtests; no spin-restricted regtest changes. Differences are given as the value with the change minus the value with the current CP2K master 0fa5e2d5b4, as absolute values.

| regtest | difference | reason |
|---|---|---|
| `QS/regtest-gpw-3/O2-UKS-mixing` | 2.9e-4 Ha = 7.8 meV | both converge (10 and 14 steps) to the same state (integrated absolute spin density 2.029603 and 2.029605) along a different SCF path; with the default `EPS_SCF 1e-5` the last steps still change the energy by about 2e-4 Ha |
| `QS/regtest-constant-potential/cp-mixing` | 9.7e-6 Ha = 0.26 meV | all 4 SCF runs converge with both (33, 19, 2, 6 and 18, 19, 6, 6 steps) to the same state along a different SCF path, `EPS_SCF 1e-5` |
| `QS/regtest-kp-1/cn_1` | 2.2e-6 Ha = 0.06 meV | both converge (13 and 14 steps) to the same state along a different SCF path, `EPS_SCF 5e-6` |
| `QS/regtest-gapw-1/c8_broy_gapw_all_xashh` | 7.9e-4 Ha = 21 meV | X-ray absorption run with `EPS_SCF 5e-2`: both stop after 4 steps while the energy still changes by 0.36 Ha per step; steps 1 and 2 are identical, step 3 is the first Broyden step with the common history |
| `QS/regtest-gpw-6-3/si8_lsd_broy_fm0.2` (2 values) | | `MAX_SCF 5`: not converged with either binary, so the values after 5 steps differ |
