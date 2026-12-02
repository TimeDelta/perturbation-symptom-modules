#!/bin/bash
# the batch of pooling_worlds.py: kinds A B C, seeds 0-9, P = 300 and 1200, 11-point strength grid; 4 at a time.
# One BLAS thread per process: with the default thread count the first single run took 3 min 16 s for work that takes seconds.
cd /home/user/perturbation-symptom-modules; export OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 MKL_NUM_THREADS=1
rm -f /tmp/claude-0/-home-user-perturbation-symptom-modules/bb4ac276-3385-5b5c-bac0-09d70d6ba1f5/scratchpad/fable_weak_links_2026-12-02/outputs/pool_batch.log
( for P in 300 1200; do for seed in 0 1 2 3 4 5 6 7 8 9; do for kind in A B C; do echo "$kind $seed $P"; done; done; done ) | xargs -P 4 -L 1 bash -c 'PYTHONPATH=. python /tmp/claude-0/-home-user-perturbation-symptom-modules/bb4ac276-3385-5b5c-bac0-09d70d6ba1f5/scratchpad/fable_weak_links_2026-12-02/scripts/pooling_worlds.py $0 $1 $2 /tmp/claude-0/-home-user-perturbation-symptom-modules/bb4ac276-3385-5b5c-bac0-09d70d6ba1f5/scratchpad/fable_weak_links_2026-12-02/outputs/pool_${0}_seed${1}_P${2}.json 11 >> /tmp/claude-0/-home-user-perturbation-symptom-modules/bb4ac276-3385-5b5c-bac0-09d70d6ba1f5/scratchpad/fable_weak_links_2026-12-02/outputs/pool_batch.log 2>&1'
