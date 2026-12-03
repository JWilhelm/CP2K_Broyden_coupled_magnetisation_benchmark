#!/bin/bash
# Runs every case of the benchmark (folders master0fa, broydenpr, repeats) with its binary, inside one Slurm allocation of 128 cores.
# Run from the benchmark folder. CP2K_MASTER: cp2k.psmp of the current CP2K master 0fa5e2d5b4; CP2K_PR: the same commit plus the PR.
# Fe cases: 8 MPI x 2 OpenMP; real crystals: 4 MPI x 8 OpenMP. Several cases share the node until its 128 cores are used.
export OMP_PLACES=cores OMP_PROC_BIND=close OPENBLAS_NUM_THREADS=1 OMP_STACKSIZE=256M
declare -A cores
for d in $(find master0fa broydenpr repeats -name run.inp -printf '%h\n' | sort); do
  X=$CP2K_PR; [[ $d == master0fa/* || $d == repeats/master0fa/* ]] && X=$CP2K_MASTER
  np=4; nt=8; [[ $d == */fe/* || $d == repeats/*/Fe* ]] && { np=8; nt=2; }
  while :; do
    used=0; for p in "${!cores[@]}"; do kill -0 $p 2>/dev/null && used=$((used + cores[$p])) || unset "cores[$p]"; done
    [ $((used + np * nt)) -le 128 ] && break; wait -n
  done
  (cd $d && OMP_NUM_THREADS=$nt srun --exact -n $np -c $nt --cpu-bind=cores $X -i run.inp -o run.out < /dev/null) &
  cores[$!]=$((np * nt))
done
wait
