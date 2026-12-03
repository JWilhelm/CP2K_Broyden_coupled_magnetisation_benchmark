| test set | system | input folder | setting | current CP2K master 0fa5e2d5b4 | this PR | energy PR − master (meV) |
|---|---|---|---|---|---|---|
| Fe set | Fe₂ dimer, 2.0 Å | `fe/Fe2_d2.0_a0.1` | Γ point, ALPHA 0.1, 1000 K | not converged in 200 steps | converged, 51 steps |  |
| Fe set | Fe₂ dimer, 2.0 Å | `fe/Fe2_d2.0_a0.2` | Γ point, ALPHA 0.2, 1000 K | not converged in 200 steps | converged, 54 steps |  |
| Fe set | Fe₂ dimer, 2.2 Å | `fe/Fe2_d2.2_a0.1` | Γ point, ALPHA 0.1, 1000 K | not converged in 200 steps | converged, 195 steps |  |
| Fe set | Fe₂ dimer, 2.2 Å | `fe/Fe2_d2.2_a0.2` | Γ point, ALPHA 0.2, 1000 K | not converged in 200 steps | converged, 70 steps |  |
| Fe set | Fe₂ dimer, 2.5 Å | `fe/Fe2_d2.5_a0.1` | Γ point, ALPHA 0.1, 1000 K | not converged in 200 steps | converged, 184 steps |  |
| Fe set | Fe₂ dimer, 2.5 Å | `fe/Fe2_d2.5_a0.2` | Γ point, ALPHA 0.2, 1000 K | not converged in 200 steps | converged, 60 steps |  |
| Fe set | bcc Fe | `fe/Fe_bcc_k2_a0.1` | 2x2x2 k-points, ALPHA 0.1, 1000 K | not converged in 200 steps | converged, 37 steps |  |
| Fe set | bcc Fe | `fe/Fe_bcc_k2_a0.2` | 2x2x2 k-points, ALPHA 0.2, 1000 K | not converged in 200 steps | converged, 26 steps |  |
| Fe set | bcc Fe | `fe/Fe_bcc_k3_a0.1` | 3x3x3 k-points, ALPHA 0.1, 1000 K | not converged in 200 steps | converged, 69 steps |  |
| Fe set | bcc Fe | `fe/Fe_bcc_k3_a0.2` | 3x3x3 k-points, ALPHA 0.2, 1000 K | converged, 185 steps | converged, 108 steps | -0.2 |
| Fe set | bcc Fe | `fe/Fe_bcc_k4_a0.1` | 4x4x4 k-points, ALPHA 0.1, 1000 K | converged, 156 steps | converged, 50 steps | 0.1 |
| Fe set | bcc Fe | `fe/Fe_bcc_k4_a0.2` | 4x4x4 k-points, ALPHA 0.2, 1000 K | converged, 93 steps | converged, 42 steps | 0.0 |
| magnetic crystals, start moments | CoFe₂O₄ (ferrimagnetic) | `real/fm/CoFe2O4_FiM` | 6x6x6 k-points, ALPHA 0.2, 300 K | not converged in 500 steps | converged, 120 steps |  |
| magnetic crystals, start moments | CoO (antiferromagnetic, type II) | `real/fm/CoO_AFM2` | 8x8x8 k-points, ALPHA 0.2, 300 K | converged, 76 steps | converged, 43 steps | -1342.2 |
| magnetic crystals, start moments | hcp Co (ferromagnetic) | `real/fm/Co_hcp_FM` | 12x12x8 k-points, ALPHA 0.2, 1000 K | converged, 17 steps | converged, 22 steps | 0.0 |
| magnetic crystals, start moments | bcc Cr (antiferromagnetic) | `real/fm/Cr_bcc_AFM` | 12x12x12 k-points, ALPHA 0.2, 1000 K | converged, 17 steps | converged, 15 steps | 0.4 |
| magnetic crystals, start moments | Fe₂O₃ (antiferromagnetic) | `real/fm/Fe2O3_AFM` | 6x6x2 k-points, ALPHA 0.2, 300 K | not converged in 300 steps | converged, 112 steps |  |
| magnetic crystals, start moments | Fe₃O₄ (ferrimagnetic) | `real/fm/Fe3O4_FiM` | 6x6x6 k-points, ALPHA 0.2, 300 K | not converged in 500 steps | converged, 41 steps |  |
| magnetic crystals, start moments | FeO (antiferromagnetic, type II) | `real/fm/FeO_AFM2` | 8x8x8 k-points, ALPHA 0.2, 300 K | not converged in 300 steps | converged, 25 steps |  |
| magnetic crystals, start moments | bcc Fe (ferromagnetic) | `real/fm/Fe_bcc_FM` | 12x12x12 k-points, ALPHA 0.2, 1000 K | converged, 14 steps | converged, 15 steps | 0.1 |
| magnetic crystals, start moments | KCuF₃ (antiferromagnetic, A type) | `real/fm/KCuF3_AAFM` | 6x6x5 k-points, ALPHA 0.2, 1000 K | converged, 224 steps | converged, 21 steps | 0.0 |
| magnetic crystals, start moments | MnO (antiferromagnetic, type II) | `real/fm/MnO_AFM2` | 8x8x8 k-points, ALPHA 0.2, 300 K | converged, 21 steps | converged, 20 steps | 1.3 |
| magnetic crystals, start moments | NaOsO₃ (antiferromagnetic, G type) | `real/fm/NaOsO3_GAFM` | 6x6x6 k-points, ALPHA 0.2, 1000 K | converged, 17 steps | converged, 20 steps | 0.0 |
| magnetic crystals, start moments | NiO (antiferromagnetic, type II) | `real/fm/NiO_AFM2` | 8x8x8 k-points, ALPHA 0.2, 300 K | converged, 50 steps | converged, 101 steps | -179.6 |
| magnetic crystals, start moments | fcc Ni (ferromagnetic) | `real/fm/Ni_fcc_FM` | 12x12x12 k-points, ALPHA 0.2, 1000 K | converged, 15 steps | converged, 18 steps | 0.0 |
| magnetic crystals, start moments | Sr₂FeMoO₆ (ferrimagnetic) | `real/fm/Sr2FeMoO6_FiM` | 6x6x6 k-points, ALPHA 0.2, 1000 K | converged, 28 steps | converged, 22 steps | 0.0 |
| magnetic crystals, no start moments | CoFe₂O₄ (ferrimagnetic) | `real/off/CoFe2O4_FiM` | 6x6x6 k-points, ALPHA 0.2, 300 K | converged, 46 steps | converged, 77 steps | 0.0 |
| magnetic crystals, no start moments | CoO (antiferromagnetic, type II) | `real/off/CoO_AFM2` | 8x8x8 k-points, ALPHA 0.2, 300 K | converged, 13 steps | converged, 13 steps | 0.0 |
| magnetic crystals, no start moments | hcp Co (ferromagnetic) | `real/off/Co_hcp_FM` | 12x12x8 k-points, ALPHA 0.2, 1000 K | converged, 12 steps | converged, 12 steps | 0.0 |
| magnetic crystals, no start moments | bcc Cr (antiferromagnetic) | `real/off/Cr_bcc_AFM` | 12x12x12 k-points, ALPHA 0.2, 1000 K | converged, 10 steps | converged, 10 steps | 0.0 |
| magnetic crystals, no start moments | Fe₂O₃ (antiferromagnetic) | `real/off/Fe2O3_AFM` | 6x6x2 k-points, ALPHA 0.2, 300 K | converged, 41 steps | converged, 42 steps | 0.0 |
| magnetic crystals, no start moments | Fe₃O₄ (ferrimagnetic) | `real/off/Fe3O4_FiM` | 6x6x6 k-points, ALPHA 0.2, 300 K | converged, 23 steps | converged, 23 steps | 0.0 |
| magnetic crystals, no start moments | FeO (antiferromagnetic, type II) | `real/off/FeO_AFM2` | 8x8x8 k-points, ALPHA 0.2, 300 K | converged, 13 steps | converged, 13 steps | 0.0 |
| magnetic crystals, no start moments | bcc Fe (ferromagnetic) | `real/off/Fe_bcc_FM` | 12x12x12 k-points, ALPHA 0.2, 1000 K | converged, 8 steps | converged, 8 steps | 0.0 |
| magnetic crystals, no start moments | KCuF₃ (antiferromagnetic, A type) | `real/off/KCuF3_AAFM` | 6x6x5 k-points, ALPHA 0.2, 1000 K | converged, 21 steps | converged, 22 steps | 0.0 |
| magnetic crystals, no start moments | MnO (antiferromagnetic, type II) | `real/off/MnO_AFM2` | 8x8x8 k-points, ALPHA 0.2, 300 K | converged, 16 steps | converged, 16 steps | 0.0 |
| magnetic crystals, no start moments | NaOsO₃ (antiferromagnetic, G type) | `real/off/NaOsO3_GAFM` | 6x6x6 k-points, ALPHA 0.2, 1000 K | converged, 17 steps | converged, 17 steps | 0.0 |
| magnetic crystals, no start moments | NiO (antiferromagnetic, type II) | `real/off/NiO_AFM2` | 8x8x8 k-points, ALPHA 0.2, 300 K | converged, 12 steps | converged, 12 steps | 0.0 |
| magnetic crystals, no start moments | fcc Ni (ferromagnetic) | `real/off/Ni_fcc_FM` | 12x12x12 k-points, ALPHA 0.2, 1000 K | converged, 9 steps | converged, 9 steps | 0.0 |
| magnetic crystals, no start moments | Sr₂FeMoO₆ (ferrimagnetic) | `real/off/Sr2FeMoO6_FiM` | 6x6x6 k-points, ALPHA 0.2, 1000 K | converged, 20 steps | converged, 20 steps | 0.0 |
| magnetic crystals, DFT+U | fcc Ac (ferromagnetic) | `real/one/Ac_fcc_FM` | 14x14x14 k-points, ALPHA 0.2, 1000 K | converged, 11 steps | converged, 15 steps | 0.0 |
| magnetic crystals, DFT+U | fcc Ce (ferromagnetic) | `real/one/Ce_fcc_FM` | 14x14x14 k-points, ALPHA 0.2, 1000 K | not converged in 300 steps | not converged in 300 steps |  |
| magnetic crystals, DFT+U | CoF₂ (antiferromagnetic) | `real/one/CoF2_AFM` | 4x4x6 k-points, ALPHA 0.2, 300 K | converged, 28 steps | converged, 23 steps | 0.0 |
| magnetic crystals, DFT+U | CoO (antiferromagnetic, type II) | `real/one/CoO_AFM2` | 8x8x8 k-points, ALPHA 0.2, 300 K | not converged in 300 steps | converged, 42 steps |  |
| magnetic crystals, DFT+U | hcp Er (ferromagnetic) | `real/one/Er_hcp_FM` | 10x10x6 k-points, ALPHA 0.2, 1000 K | not converged in 300 steps | converged, 71 steps |  |
| magnetic crystals, DFT+U | EuO (ferromagnetic) | `real/one/EuO_FM` | 8x8x8 k-points, ALPHA 0.2, 300 K | converged, 39 steps | converged, 21 steps | 0.0 |
| magnetic crystals, DFT+U | bcc Eu (ferromagnetic) | `real/one/Eu_bcc_FM` | 14x14x14 k-points, ALPHA 0.2, 1000 K | converged, 19 steps | converged, 19 steps | 0.0 |
| magnetic crystals, DFT+U | FeF₂ (antiferromagnetic) | `real/one/FeF2_AFM` | 4x4x6 k-points, ALPHA 0.2, 300 K | converged, 38 steps | converged, 21 steps | 0.0 |
| magnetic crystals, DFT+U | FeO (antiferromagnetic, type II) | `real/one/FeO_AFM2` | 8x8x8 k-points, ALPHA 0.2, 300 K | not converged in 300 steps | converged, 26 steps |  |
| magnetic crystals, DFT+U | fcc Fm (ferromagnetic) | `real/one/Fm_fcc_FM` | 14x14x14 k-points, ALPHA 0.2, 1000 K | not converged in 300 steps | converged, 170 steps |  |
| magnetic crystals, DFT+U | GdN (ferromagnetic) | `real/one/GdN_FM` | 8x8x8 k-points, ALPHA 0.2, 1000 K | converged, 16 steps | converged, 19 steps | 0.0 |
| magnetic crystals, DFT+U | hcp Gd (ferromagnetic) | `real/one/Gd_hcp_FM` | 10x10x6 k-points, ALPHA 0.2, 1000 K | converged, 20 steps | converged, 20 steps | 0.4 |
| magnetic crystals, DFT+U | dhcp La (ferromagnetic) | `real/one/La_dhcp_FM` | 10x10x3 k-points, ALPHA 0.2, 1000 K | converged, 13 steps | converged, 13 steps | 0.0 |
| magnetic crystals, DFT+U | fcc Lr (ferromagnetic) | `real/one/Lr_fcc_FM` | 14x14x14 k-points, ALPHA 0.2, 1000 K | converged, 12 steps | converged, 17 steps | 0.0 |
| magnetic crystals, DFT+U | hcp Lu (ferromagnetic) | `real/one/Lu_hcp_FM` | 10x10x6 k-points, ALPHA 0.2, 1000 K | converged, 13 steps | converged, 13 steps | 0.0 |
| magnetic crystals, DFT+U | fcc Md (ferromagnetic) | `real/one/Md_fcc_FM` | 14x14x14 k-points, ALPHA 0.2, 1000 K | converged, 185 steps | converged, 188 steps | 1333.0 |
| magnetic crystals, DFT+U | MnF₂ (antiferromagnetic) | `real/one/MnF2_AFM` | 4x4x6 k-points, ALPHA 0.2, 300 K | converged, 18 steps | converged, 17 steps | 0.0 |
| magnetic crystals, DFT+U | MnO₂ (antiferromagnetic) | `real/one/MnO2_AFM` | 4x4x6 k-points, ALPHA 0.2, 300 K | converged, 20 steps | converged, 21 steps | 0.0 |
| magnetic crystals, DFT+U | MnO (antiferromagnetic, type II) | `real/one/MnO_AFM2` | 8x8x8 k-points, ALPHA 0.2, 300 K | converged, 20 steps | converged, 17 steps | 0.0 |
| magnetic crystals, DFT+U | monolayer MnPS₃ (Néel antiferromagnetic) | `real/one/MnPS3_2D_Neel` | 9x9x1 k-points, ALPHA 0.2, 300 K | converged, 29 steps | converged, 27 steps | -0.1 |
| magnetic crystals, DFT+U | NiF₂ (antiferromagnetic) | `real/one/NiF2_AFM` | 4x4x6 k-points, ALPHA 0.2, 300 K | converged, 27 steps | converged, 20 steps | 0.0 |
| magnetic crystals, DFT+U | fcc No (ferromagnetic) | `real/one/No_fcc_FM` | 14x14x14 k-points, ALPHA 0.2, 1000 K | converged, 12 steps | converged, 12 steps | 0.0 |
| magnetic crystals, DFT+U | bct Pa (ferromagnetic) | `real/one/Pa_bct_FM` | 14x14x14 k-points, ALPHA 0.2, 1000 K | converged, 24 steps | converged, 28 steps | 0.0 |
| magnetic crystals, DFT+U | fcc Th (ferromagnetic) | `real/one/Th_fcc_FM` | 14x14x14 k-points, ALPHA 0.2, 1000 K | converged, 13 steps | converged, 13 steps | 0.0 |
| magnetic crystals, DFT+U | hcp Tm (ferromagnetic) | `real/one/Tm_hcp_FM` | 10x10x6 k-points, ALPHA 0.2, 1000 K | not converged in 300 steps | converged, 71 steps |  |
