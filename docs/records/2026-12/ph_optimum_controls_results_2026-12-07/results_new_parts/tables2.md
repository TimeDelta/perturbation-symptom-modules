<!-- /tmp/claude-0/-home-user-perturbation-symptom-modules/bb4ac276-3385-5b5c-bac0-09d70d6ba1f5/scratchpad/ph_controls_1207/control2.json: code 185088ff, run 2026-12-07 20:02:49 UTC -->

Control 2, untrained head, seed c = r_p +0, s = 1.5 (means over world seeds [0, 1, 2])

| arm | group | proteins | median norm dP/dc | median norm dP/ds | rank 0 | rank 1 | rank 2 | median sigma2/sigma1 | mirror-blind | median largest mirror change | rank <= 1 or mirror-blind | pair inside gate span: reactions / reactions and protein | median perturbations moved (> 1e-6 / > 1e-4) | unsettled perturbations left out (largest over seeds) | seconds |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| post_loop/raw/inert/own_field | one | 25.0 | 0.000 | 0.000 | 1.00 | 0.00 | 0.00 | 0.000 | 0.00 | - | 1.00 | 1.00 / 1.00 | 0.0 / 0.0 | 0 | 83.5 |
| post_loop/raw/inert/own_field | two | 12.0 | 3.1e-04 | 0.003 | 0.00 | 0.00 | 1.00 | 0.841 | 0.00 | 5.8e-04 | 0.00 | 1.00 / 1.00 | 118.5 / 0.0 | 0 | 83.5 |
| post_loop/raw/inert/own_field | three_or_more | 10.0 | 0.002 | 0.009 | 0.00 | 0.00 | 1.00 | 0.125 | 0.00 | 1.5e-04 | 0.00 | 1.00 / 1.00 | 143.8 / 5.3 | 0 | 83.5 |
| post_loop/raw/live/own_field | one | 25.0 | 4.8e-04 | 9.8e-05 | 0.00 | 0.00 | 1.00 | 0.434 | 0.00 | - | 0.00 | 0.00 / 0.00 | 21.7 / 0.7 | 0 | 101.3 |
| post_loop/raw/live/own_field | two | 12.0 | 5.2e-04 | 0.003 | 0.00 | 0.00 | 1.00 | 0.711 | 0.00 | 5.7e-04 | 0.00 | 0.00 / 0.00 | 116.5 / 0.5 | 0 | 101.3 |
| post_loop/raw/live/own_field | three_or_more | 10.0 | 0.003 | 0.009 | 0.00 | 0.00 | 1.00 | 0.146 | 0.00 | 2.2e-04 | 0.00 | 0.00 / 0.00 | 145.8 / 5.7 | 0 | 101.3 |
| post_loop/normalised/inert/own_field | one | 25.0 | 0.000 | 0.000 | 1.00 | 0.00 | 0.00 | 0.000 | 0.00 | - | 1.00 | 1.00 / 1.00 | 0.0 / 0.0 | 0 | 60.5 |
| post_loop/normalised/inert/own_field | two | 12.0 | 0.000 | 0.000 | 1.00 | 0.00 | 0.00 | 0.000 | 1.00 | 0.000 | 1.00 | 1.00 / 1.00 | 0.0 / 0.0 | 0 | 60.5 |
| post_loop/normalised/inert/own_field | three_or_more | 10.0 | 0.000 | 0.000 | 1.00 | 0.00 | 0.00 | 0.000 | 1.00 | 0.000 | 1.00 | 1.00 / 1.00 | 0.0 / 0.0 | 0 | 60.5 |
| post_loop/normalised/live/own_field | one | 25.0 | 4.8e-04 | 9.7e-05 | 0.00 | 0.00 | 1.00 | 0.413 | 0.00 | - | 0.00 | 0.00 / 0.00 | 21.7 / 0.7 | 0 | 141.0 |
| post_loop/normalised/live/own_field | two | 12.0 | 5.7e-04 | 3.1e-04 | 0.00 | 0.00 | 1.00 | 0.386 | 0.00 | 1.5e-04 | 0.00 | 0.00 / 0.00 | 38.2 / 0.8 | 0 | 141.0 |
| post_loop/normalised/live/own_field | three_or_more | 10.0 | 0.002 | 8.6e-04 | 0.00 | 0.00 | 1.00 | 0.464 | 0.00 | 7.8e-05 | 0.00 | 0.00 / 0.00 | 48.7 / 2.3 | 0 | 141.0 |
| inside/raw/inert/edge | one | 25.0 | 0.000 | 0.000 | 1.00 | 0.00 | 0.00 | 0.000 | 0.00 | - | 1.00 | 1.00 / 1.00 | 0.0 / 0.0 | 0 | 99.3 |
| inside/raw/inert/edge | two | 12.0 | 2.8e-04 | 0.004 | 0.00 | 0.00 | 1.00 | 0.007 | 0.00 | 6.7e-04 | 0.00 | 0.00 / 1.00 | 10.2 / 0.0 | 0 | 99.3 |
| inside/raw/inert/edge | three_or_more | 10.0 | 0.003 | 0.010 | 0.00 | 0.00 | 1.00 | 0.001 | 0.00 | 1.3e-04 | 0.00 | 0.00 / 1.00 | 11.0 / 6.0 | 0 | 99.3 |
| inside/raw/live/edge | one | 25.0 | 5.9e-04 | 4.1e-05 | 0.00 | 0.00 | 1.00 | 0.399 | 0.00 | - | 0.00 | 0.00 / 0.16 | 7.7 / 0.7 | 0 | 239.8 |
| inside/raw/live/edge | two | 12.0 | 5.9e-04 | 0.004 | 0.00 | 0.00 | 1.00 | 0.270 | 0.00 | 6.7e-04 | 0.00 | 0.00 / 0.14 | 10.5 / 1.3 | 0 | 239.8 |
| inside/raw/live/edge | three_or_more | 10.0 | 0.003 | 0.010 | 0.00 | 0.00 | 1.00 | 0.104 | 0.00 | 2.1e-04 | 0.00 | 0.00 / 0.30 | 11.0 / 6.0 | 0 | 239.8 |
| inside/normalised/inert/edge | one | 25.0 | 0.000 | 0.000 | 1.00 | 0.00 | 0.00 | 0.000 | 0.00 | - | 1.00 | 1.00 / 1.00 | 0.0 / 0.0 | 0 | 99.6 |
| inside/normalised/inert/edge | two | 12.0 | 0.000 | 0.000 | 1.00 | 0.00 | 0.00 | 0.000 | 1.00 | 0.000 | 1.00 | 1.00 / 1.00 | 0.0 / 0.0 | 0 | 99.6 |
| inside/normalised/inert/edge | three_or_more | 10.0 | 0.000 | 0.000 | 1.00 | 0.00 | 0.00 | 0.000 | 1.00 | 0.000 | 1.00 | 1.00 / 1.00 | 0.0 / 0.0 | 0 | 99.6 |
| inside/normalised/live/edge | one | 25.0 | 5.7e-04 | 4.1e-05 | 0.00 | 0.00 | 1.00 | 0.384 | 0.00 | - | 0.00 | 0.00 / 0.17 | 8.0 / 0.7 | 5 | 205.3 |
| inside/normalised/live/edge | two | 12.0 | 6.1e-04 | 2.5e-04 | 0.00 | 0.00 | 1.00 | 0.361 | 0.00 | 1.4e-04 | 0.00 | 0.00 / 0.14 | 9.3 / 0.8 | 5 | 205.3 |
| inside/normalised/live/edge | three_or_more | 10.0 | 0.002 | 0.001 | 0.00 | 0.00 | 1.00 | 0.416 | 0.00 | 9.1e-05 | 0.00 | 0.00 / 0.30 | 9.0 / 2.3 | 5 | 205.3 |
| inside/raw/inert/node | one | 25.0 | 0.000 | 0.000 | 1.00 | 0.00 | 0.00 | 0.000 | 0.00 | - | 1.00 | 1.00 / 1.00 | 0.0 / 0.0 | 0 | 113.2 |
| inside/raw/inert/node | two | 12.0 | 4.1e-04 | 0.004 | 0.00 | 0.00 | 1.00 | 0.433 | 0.00 | 5.7e-04 | 0.00 | 1.00 / 1.00 | 117.3 / 0.5 | 0 | 113.2 |
| inside/raw/inert/node | three_or_more | 10.0 | 0.003 | 0.010 | 0.00 | 0.00 | 1.00 | 0.082 | 0.00 | 1.3e-04 | 0.00 | 1.00 / 1.00 | 140.5 / 6.2 | 0 | 113.2 |
| inside/raw/live/node | one | 25.0 | 5.1e-04 | 7.5e-05 | 0.00 | 0.00 | 1.00 | 0.537 | 0.00 | - | 0.00 | 0.00 / 0.00 | 18.0 / 0.7 | 0 | 145.0 |
| inside/raw/live/node | two | 12.0 | 6.7e-04 | 0.004 | 0.00 | 0.00 | 1.00 | 0.436 | 0.00 | 5.7e-04 | 0.00 | 0.00 / 0.00 | 116.3 / 1.2 | 0 | 145.0 |
| inside/raw/live/node | three_or_more | 10.0 | 0.003 | 0.010 | 0.00 | 0.00 | 1.00 | 0.156 | 0.00 | 2.1e-04 | 0.00 | 0.00 / 0.00 | 142.5 / 6.7 | 0 | 145.0 |
| inside/normalised/inert/node | one | 25.0 | 0.000 | 0.000 | 1.00 | 0.00 | 0.00 | 0.000 | 0.00 | - | 1.00 | 1.00 / 1.00 | 0.0 / 0.0 | 0 | 42.1 |
| inside/normalised/inert/node | two | 12.0 | 0.000 | 0.000 | 1.00 | 0.00 | 0.00 | 0.000 | 1.00 | 0.000 | 1.00 | 1.00 / 1.00 | 0.0 / 0.0 | 0 | 42.1 |
| inside/normalised/inert/node | three_or_more | 10.0 | 0.000 | 0.000 | 1.00 | 0.00 | 0.00 | 0.000 | 1.00 | 0.000 | 1.00 | 1.00 / 1.00 | 0.0 / 0.0 | 0 | 42.1 |
| inside/normalised/live/node | one | 25.0 | 5.1e-04 | 7.5e-05 | 0.00 | 0.00 | 1.00 | 0.494 | 0.00 | - | 0.00 | 0.00 / 0.00 | 22.3 / 0.7 | 5 | 99.9 |
| inside/normalised/live/node | two | 12.0 | 5.7e-04 | 2.8e-04 | 0.00 | 0.00 | 1.00 | 0.377 | 0.00 | 1.4e-04 | 0.00 | 0.00 / 0.00 | 40.0 / 0.8 | 5 | 99.9 |
| inside/normalised/live/node | three_or_more | 10.0 | 0.002 | 0.001 | 0.00 | 0.00 | 1.00 | 0.501 | 0.00 | 9.1e-05 | 0.00 | 0.00 / 0.00 | 50.0 / 2.3 | 5 | 99.9 |

Control 2, untrained head, seed c = r_p +0: readings at the tolerances 1e-07 / 0.0001 / 0.01, and the centre's standard error (means over world seeds [0, 1, 2])

| arm | group | rank <= 1 at 1e-07 / 0.0001 / 0.01 | rank <= 1 or mirror-blind at 1e-07 / 0.0001 / 0.01 | rank <= 1, mirror- or second-solution-blind at 1e-07 / 0.0001 / 0.01 | pair inside gate span (reactions and protein) at 1e-07 / 0.0001 / 0.01 | median standard error of c, pH (width fixed / width free / width and gates free / and the compartments' sensitivities free) | proteins with no mirror at this seed | second solutions inside the width bounds / of them output-blind |
|---|---|---|---|---|---|---|---|---|
| post_loop/raw/inert/own_field | one | 1.00 / 1.00 / 1.00 | 1.00 / 1.00 / 1.00 | 1.00 / 1.00 / 1.00 | 1.00 / 1.00 / 1.00 | inf / inf / inf / inf | 75 | 0 / 0 |
| post_loop/raw/inert/own_field | two | 0.00 / 0.00 / 0.00 | 0.00 / 0.00 / 0.00 | 0.00 / 0.00 / 0.00 | 1.00 / 1.00 / 1.00 | 1486.09 / 1577.53 / 9.9e+16 / 9.9e+16 | 0 | 0 / 0 |
| post_loop/raw/inert/own_field | three_or_more | 0.00 / 0.00 / 0.00 | 0.00 / 0.00 / 0.00 | 0.00 / 0.00 / 0.00 | 1.00 / 1.00 / 1.00 | 187.30 / 1245.89 / 4.9e+16 / 4.9e+16 | 0 | 0 / 0 |
| post_loop/raw/live/own_field | one | 0.00 / 0.00 / 0.00 | 0.00 / 0.00 / 0.00 | 0.00 / 0.00 / 0.00 | 0.00 / 0.00 / 0.03 | 1823.68 / 3215.65 / 6928.28 / 6987.45 | 75 | 0 / 0 |
| post_loop/raw/live/own_field | two | 0.00 / 0.00 / 0.00 | 0.00 / 0.00 / 0.00 | 0.00 / 0.00 / 0.00 | 0.00 / 0.00 / 0.00 | 978.16 / 1123.07 / 6044.79 / 6943.09 | 0 | 0 / 0 |
| post_loop/raw/live/own_field | three_or_more | 0.00 / 0.00 / 0.00 | 0.00 / 0.00 / 0.00 | 0.00 / 0.00 / 0.00 | 0.00 / 0.00 / 0.03 | 150.95 / 902.64 / 3784.42 / 4821.68 | 0 | 0 / 0 |
| post_loop/normalised/inert/own_field | one | 1.00 / 1.00 / 1.00 | 1.00 / 1.00 / 1.00 | 1.00 / 1.00 / 1.00 | 1.00 / 1.00 / 1.00 | inf / inf / inf / inf | 75 | 0 / 0 |
| post_loop/normalised/inert/own_field | two | 1.00 / 1.00 / 1.00 | 1.00 / 1.00 / 1.00 | 1.00 / 1.00 / 1.00 | 1.00 / 1.00 / 1.00 | inf / inf / inf / inf | 0 | 0 / 0 |
| post_loop/normalised/inert/own_field | three_or_more | 1.00 / 1.00 / 1.00 | 1.00 / 1.00 / 1.00 | 1.00 / 1.00 / 1.00 | 1.00 / 1.00 / 1.00 | inf / inf / inf / inf | 0 | 0 / 0 |
| post_loop/normalised/live/own_field | one | 0.00 / 0.00 / 0.00 | 0.00 / 0.00 / 0.00 | 0.00 / 0.00 / 0.00 | 0.00 / 0.00 / 0.03 | 1835.59 / 3240.03 / 7365.94 / 7484.40 | 75 | 0 / 0 |
| post_loop/normalised/live/own_field | two | 0.00 / 0.00 / 0.00 | 0.00 / 0.00 / 0.00 | 0.00 / 0.00 / 0.00 | 0.00 / 0.00 / 0.00 | 972.38 / 2321.33 / 4719.25 / 5620.28 | 0 | 0 / 0 |
| post_loop/normalised/live/own_field | three_or_more | 0.00 / 0.00 / 0.00 | 0.00 / 0.00 / 0.00 | 0.00 / 0.00 / 0.00 | 0.00 / 0.00 / 0.00 | 574.55 / 879.52 / 2543.46 / 3271.91 | 0 | 0 / 0 |
| inside/raw/inert/edge | one | 1.00 / 1.00 / 1.00 | 1.00 / 1.00 / 1.00 | 1.00 / 1.00 / 1.00 | 1.00 / 1.00 / 1.00 | inf / inf / inf / inf | 75 | 0 / 0 |
| inside/raw/inert/edge | two | 0.00 / 0.00 / 0.56 | 0.00 / 0.00 / 0.56 | 0.00 / 0.00 / 0.56 | 1.00 / 1.00 / 1.00 | 1843.93 / 1.6e+05 / 1.1e+18 / 1.1e+18 | 0 | 0 / 0 |
| inside/raw/inert/edge | three_or_more | 0.00 / 0.03 / 0.83 | 0.00 / 0.03 / 0.83 | 0.00 / 0.03 / 0.83 | 1.00 / 1.00 / 1.00 | 158.62 / 6.0e+04 / 8.7e+16 / 8.7e+16 | 0 | 0 / 0 |
| inside/raw/live/edge | one | 0.00 / 0.00 / 0.01 | 0.00 / 0.00 / 0.01 | 0.00 / 0.00 / 0.01 | 0.16 / 0.16 / 0.16 | 1829.98 / 6640.67 / 4.9e+04 / 4.9e+04 | 75 | 0 / 0 |
| inside/raw/live/edge | two | 0.00 / 0.00 / 0.03 | 0.00 / 0.00 / 0.03 | 0.00 / 0.00 / 0.03 | 0.14 / 0.14 / 0.17 | 743.74 / 2677.03 / 3.6e+04 / 3.6e+04 | 0 | 0 / 0 |
| inside/raw/live/edge | three_or_more | 0.00 / 0.00 / 0.07 | 0.00 / 0.00 / 0.07 | 0.00 / 0.00 / 0.07 | 0.30 / 0.30 / 0.37 | 152.06 / 1799.57 / 1.9e+13 / 7.0e+12 | 0 | 0 / 0 |
| inside/normalised/inert/edge | one | 1.00 / 1.00 / 1.00 | 1.00 / 1.00 / 1.00 | 1.00 / 1.00 / 1.00 | 1.00 / 1.00 / 1.00 | inf / inf / inf / inf | 75 | 0 / 0 |
| inside/normalised/inert/edge | two | 1.00 / 1.00 / 1.00 | 1.00 / 1.00 / 1.00 | 1.00 / 1.00 / 1.00 | 1.00 / 1.00 / 1.00 | inf / inf / inf / inf | 0 | 0 / 0 |
| inside/normalised/inert/edge | three_or_more | 1.00 / 1.00 / 1.00 | 1.00 / 1.00 / 1.00 | 1.00 / 1.00 / 1.00 | 1.00 / 1.00 / 1.00 | inf / inf / inf / inf | 0 | 0 / 0 |
| inside/normalised/live/edge | one | 0.00 / 0.00 / 0.03 | 0.00 / 0.00 / 0.03 | 0.00 / 0.00 / 0.03 | 0.17 / 0.17 / 0.17 | 1771.93 / 6055.29 / 3.1e+04 / 3.1e+04 | 75 | 0 / 0 |
| inside/normalised/live/edge | two | 0.00 / 0.00 / 0.06 | 0.00 / 0.00 / 0.06 | 0.00 / 0.00 / 0.06 | 0.14 / 0.14 / 0.14 | 812.78 / 3772.93 / 1.2e+04 / 1.2e+04 | 0 | 0 / 0 |
| inside/normalised/live/edge | three_or_more | 0.00 / 0.00 / 0.00 | 0.00 / 0.00 / 0.00 | 0.00 / 0.00 / 0.00 | 0.30 / 0.30 / 0.33 | 531.90 / 2394.68 / 6.0e+12 / 1.5e+12 | 0 | 0 / 0 |
| inside/raw/inert/node | one | 1.00 / 1.00 / 1.00 | 1.00 / 1.00 / 1.00 | 1.00 / 1.00 / 1.00 | 1.00 / 1.00 / 1.00 | inf / inf / inf / inf | 75 | 0 / 0 |
| inside/raw/inert/node | two | 0.00 / 0.00 / 0.00 | 0.00 / 0.00 / 0.00 | 0.00 / 0.00 / 0.00 | 1.00 / 1.00 / 1.00 | 1108.77 / 1526.64 / 1.3e+17 / 1.3e+17 | 0 | 0 / 0 |
| inside/raw/inert/node | three_or_more | 0.00 / 0.00 / 0.00 | 0.00 / 0.00 / 0.00 | 0.00 / 0.00 / 0.00 | 1.00 / 1.00 / 1.00 | 159.12 / 1278.70 / 4.2e+16 / 4.2e+16 | 0 | 0 / 0 |
| inside/raw/live/node | one | 0.00 / 0.00 / 0.00 | 0.00 / 0.00 / 0.00 | 0.00 / 0.00 / 0.00 | 0.00 / 0.00 / 0.01 | 1722.61 / 3012.64 / 8326.05 / 8786.76 | 75 | 0 / 0 |
| inside/raw/live/node | two | 0.00 / 0.00 / 0.00 | 0.00 / 0.00 / 0.00 | 0.00 / 0.00 / 0.00 | 0.00 / 0.00 / 0.03 | 677.95 / 1153.07 / 7976.11 / 8294.09 | 0 | 0 / 0 |
| inside/raw/live/node | three_or_more | 0.00 / 0.00 / 0.00 | 0.00 / 0.00 / 0.00 | 0.00 / 0.00 / 0.00 | 0.00 / 0.00 / 0.07 | 154.08 / 872.07 / 4785.86 / 5813.90 | 0 | 0 / 0 |
| inside/normalised/inert/node | one | 1.00 / 1.00 / 1.00 | 1.00 / 1.00 / 1.00 | 1.00 / 1.00 / 1.00 | 1.00 / 1.00 / 1.00 | inf / inf / inf / inf | 75 | 0 / 0 |
| inside/normalised/inert/node | two | 1.00 / 1.00 / 1.00 | 1.00 / 1.00 / 1.00 | 1.00 / 1.00 / 1.00 | 1.00 / 1.00 / 1.00 | inf / inf / inf / inf | 0 | 0 / 0 |
| inside/normalised/inert/node | three_or_more | 1.00 / 1.00 / 1.00 | 1.00 / 1.00 / 1.00 | 1.00 / 1.00 / 1.00 | 1.00 / 1.00 / 1.00 | inf / inf / inf / inf | 0 | 0 / 0 |
| inside/normalised/live/node | one | 0.00 / 0.00 / 0.00 | 0.00 / 0.00 / 0.00 | 0.00 / 0.00 / 0.00 | 0.00 / 0.00 / 0.00 | 1714.89 / 3024.55 / 7510.28 / 8102.82 | 75 | 0 / 0 |
| inside/normalised/live/node | two | 0.00 / 0.00 / 0.00 | 0.00 / 0.00 / 0.00 | 0.00 / 0.00 / 0.00 | 0.00 / 0.00 / 0.00 | 848.83 / 2537.44 / 4241.46 / 4931.92 | 0 | 0 / 0 |
| inside/normalised/live/node | three_or_more | 0.00 / 0.00 / 0.00 | 0.00 / 0.00 / 0.00 | 0.00 / 0.00 / 0.00 | 0.00 / 0.00 / 0.00 | 533.56 / 986.49 / 2690.86 / 3352.84 | 0 | 0 / 0 |

Control 2, untrained head, seed c = r_p +1, s = 1.5 (means over world seeds [0, 1, 2])

| arm | group | proteins | median norm dP/dc | median norm dP/ds | rank 0 | rank 1 | rank 2 | median sigma2/sigma1 | mirror-blind | median largest mirror change | rank <= 1 or mirror-blind | pair inside gate span: reactions / reactions and protein | median perturbations moved (> 1e-6 / > 1e-4) | unsettled perturbations left out (largest over seeds) | seconds |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| post_loop/raw/inert/own_field | one | 25.0 | 0.005 | 0.004 | 0.00 | 1.00 | 0.00 | 3.5e-16 | 1.00 | 0.000 | 1.00 | 1.00 / 1.00 | 95.3 / 10.0 | 0 | 98.2 |
| post_loop/raw/inert/own_field | two | 12.0 | 0.005 | 0.005 | 0.00 | 0.00 | 1.00 | 0.014 | 0.00 | 3.8e-04 | 0.00 | 1.00 / 1.00 | 120.8 / 7.7 | 0 | 98.2 |
| post_loop/raw/inert/own_field | three_or_more | 10.0 | 0.007 | 0.008 | 0.00 | 0.00 | 1.00 | 0.017 | 0.00 | 1.7e-04 | 0.00 | 1.00 / 1.00 | 149.8 / 9.5 | 0 | 98.2 |
| post_loop/raw/live/own_field | one | 25.0 | 0.005 | 0.003 | 0.00 | 0.00 | 1.00 | 0.020 | 0.00 | 1.6e-04 | 0.00 | 0.00 / 0.00 | 94.0 / 10.0 | 0 | 104.6 |
| post_loop/raw/live/own_field | two | 12.0 | 0.005 | 0.005 | 0.00 | 0.00 | 1.00 | 0.044 | 0.00 | 4.1e-04 | 0.00 | 0.00 / 0.00 | 121.0 / 7.5 | 0 | 104.6 |
| post_loop/raw/live/own_field | three_or_more | 10.0 | 0.007 | 0.008 | 0.00 | 0.00 | 1.00 | 0.052 | 0.00 | 3.8e-04 | 0.00 | 0.00 / 0.00 | 149.7 / 9.7 | 0 | 104.6 |
| post_loop/normalised/inert/own_field | one | 25.0 | 0.000 | 0.000 | 1.00 | 0.00 | 0.00 | 0.000 | 1.00 | 0.000 | 1.00 | 1.00 / 1.00 | 0.0 / 0.0 | 0 | 61.2 |
| post_loop/normalised/inert/own_field | two | 12.0 | 0.000 | 0.000 | 1.00 | 0.00 | 0.00 | 0.000 | 1.00 | 0.000 | 1.00 | 1.00 / 1.00 | 0.0 / 0.0 | 0 | 61.2 |
| post_loop/normalised/inert/own_field | three_or_more | 10.0 | 0.000 | 0.000 | 1.00 | 0.00 | 0.00 | 0.000 | 1.00 | 0.000 | 1.00 | 1.00 / 1.00 | 0.0 / 0.0 | 0 | 61.2 |
| post_loop/normalised/live/own_field | one | 25.0 | 6.5e-04 | 6.7e-04 | 0.00 | 0.00 | 1.00 | 0.080 | 0.00 | 2.4e-04 | 0.00 | 0.00 / 0.00 | 22.0 / 0.3 | 0 | 137.8 |
| post_loop/normalised/live/own_field | two | 12.0 | 6.1e-04 | 0.001 | 0.00 | 0.00 | 1.00 | 0.136 | 0.00 | 1.6e-04 | 0.00 | 0.00 / 0.00 | 38.5 / 1.3 | 0 | 137.8 |
| post_loop/normalised/live/own_field | three_or_more | 10.0 | 0.002 | 0.003 | 0.00 | 0.00 | 1.00 | 0.233 | 0.00 | 2.2e-04 | 0.00 | 0.00 / 0.00 | 50.3 / 2.7 | 0 | 137.8 |
| inside/raw/inert/edge | one | 25.0 | 0.006 | 0.004 | 0.00 | 1.00 | 0.00 | 1.8e-16 | 1.00 | 0.000 | 1.00 | 0.00 / 1.00 | 9.7 / 9.0 | 0 | 69.0 |
| inside/raw/inert/edge | two | 12.0 | 0.006 | 0.006 | 0.00 | 0.00 | 1.00 | 1.5e-04 | 0.00 | 3.9e-04 | 0.00 | 0.00 / 1.00 | 10.7 / 8.7 | 0 | 69.0 |
| inside/raw/inert/edge | three_or_more | 10.0 | 0.008 | 0.010 | 0.00 | 0.00 | 1.00 | 2.9e-04 | 0.00 | 2.0e-04 | 0.00 | 0.00 / 1.00 | 11.0 / 9.7 | 0 | 69.0 |
| inside/raw/live/edge | one | 25.0 | 0.005 | 0.004 | 0.00 | 0.00 | 1.00 | 0.011 | 0.00 | 1.3e-04 | 0.00 | 0.00 / 0.16 | 9.7 / 8.7 | 0 | 196.9 |
| inside/raw/live/edge | two | 12.0 | 0.006 | 0.006 | 0.00 | 0.00 | 1.00 | 0.016 | 0.00 | 4.1e-04 | 0.00 | 0.00 / 0.14 | 10.7 / 8.8 | 0 | 196.9 |
| inside/raw/live/edge | three_or_more | 10.0 | 0.008 | 0.010 | 0.00 | 0.00 | 1.00 | 0.028 | 0.00 | 3.4e-04 | 0.00 | 0.00 / 0.30 | 11.0 / 9.5 | 0 | 196.9 |
| inside/normalised/inert/edge | one | 25.0 | 0.000 | 0.000 | 1.00 | 0.00 | 0.00 | 0.000 | 1.00 | 0.000 | 1.00 | 1.00 / 1.00 | 0.0 / 0.0 | 0 | 115.4 |
| inside/normalised/inert/edge | two | 12.0 | 0.000 | 0.000 | 1.00 | 0.00 | 0.00 | 0.000 | 1.00 | 0.000 | 1.00 | 1.00 / 1.00 | 0.0 / 0.0 | 0 | 115.4 |
| inside/normalised/inert/edge | three_or_more | 10.0 | 0.000 | 0.000 | 1.00 | 0.00 | 0.00 | 0.000 | 1.00 | 0.000 | 1.00 | 1.00 / 1.00 | 0.0 / 0.0 | 0 | 115.4 |
| inside/normalised/live/edge | one | 25.0 | 4.8e-04 | 6.2e-04 | 0.00 | 0.01 | 0.99 | 0.005 | 0.00 | 1.9e-04 | 0.01 | 0.00 / 0.28 | 7.0 / 0.3 | 19 | 216.2 |
| inside/normalised/live/edge | two | 12.0 | 5.8e-04 | 7.6e-04 | 0.00 | 0.00 | 1.00 | 0.124 | 0.00 | 1.3e-04 | 0.00 | 0.00 / 0.14 | 9.2 / 0.8 | 19 | 216.2 |
| inside/normalised/live/edge | three_or_more | 10.0 | 0.002 | 0.003 | 0.00 | 0.00 | 1.00 | 0.123 | 0.00 | 2.6e-04 | 0.00 | 0.00 / 0.30 | 8.8 / 2.2 | 19 | 216.2 |
| inside/raw/inert/node | one | 25.0 | 0.005 | 0.004 | 0.00 | 1.00 | 0.00 | 4.6e-16 | 1.00 | 0.000 | 1.00 | 1.00 / 1.00 | 81.0 / 11.3 | 0 | 130.9 |
| inside/raw/inert/node | two | 12.0 | 0.006 | 0.006 | 0.00 | 0.00 | 1.00 | 0.009 | 0.00 | 3.8e-04 | 0.00 | 1.00 / 1.00 | 98.0 / 8.0 | 0 | 130.9 |
| inside/raw/inert/node | three_or_more | 10.0 | 0.007 | 0.009 | 0.00 | 0.00 | 1.00 | 0.014 | 0.00 | 2.4e-04 | 0.00 | 1.00 / 1.00 | 138.0 / 10.0 | 0 | 130.9 |
| inside/raw/live/node | one | 25.0 | 0.005 | 0.003 | 0.00 | 0.00 | 1.00 | 0.014 | 0.00 | 1.4e-04 | 0.00 | 0.00 / 0.00 | 80.0 / 11.0 | 0 | 104.1 |
| inside/raw/live/node | two | 12.0 | 0.006 | 0.006 | 0.00 | 0.00 | 1.00 | 0.036 | 0.00 | 3.9e-04 | 0.00 | 0.00 / 0.00 | 98.3 / 7.8 | 0 | 104.1 |
| inside/raw/live/node | three_or_more | 10.0 | 0.007 | 0.009 | 0.00 | 0.00 | 1.00 | 0.042 | 0.00 | 3.7e-04 | 0.00 | 0.00 / 0.00 | 139.0 / 9.8 | 0 | 104.1 |
| inside/normalised/inert/node | one | 25.0 | 0.000 | 0.000 | 1.00 | 0.00 | 0.00 | 0.000 | 1.00 | 0.000 | 1.00 | 1.00 / 1.00 | 0.0 / 0.0 | 0 | 51.0 |
| inside/normalised/inert/node | two | 12.0 | 0.000 | 0.000 | 1.00 | 0.00 | 0.00 | 0.000 | 1.00 | 0.000 | 1.00 | 1.00 / 1.00 | 0.0 / 0.0 | 0 | 51.0 |
| inside/normalised/inert/node | three_or_more | 10.0 | 0.000 | 0.000 | 1.00 | 0.00 | 0.00 | 0.000 | 1.00 | 0.000 | 1.00 | 1.00 / 1.00 | 0.0 / 0.0 | 0 | 51.0 |
| inside/normalised/live/node | one | 25.0 | 4.6e-04 | 5.8e-04 | 0.00 | 0.00 | 1.00 | 0.019 | 0.00 | 1.9e-04 | 0.00 | 0.00 / 0.00 | 20.7 / 0.3 | 20 | 112.7 |
| inside/normalised/live/node | two | 12.0 | 5.0e-04 | 8.3e-04 | 0.00 | 0.00 | 1.00 | 0.114 | 0.00 | 1.1e-04 | 0.00 | 0.00 / 0.00 | 36.0 / 0.8 | 20 | 112.7 |
| inside/normalised/live/node | three_or_more | 10.0 | 0.002 | 0.002 | 0.00 | 0.00 | 1.00 | 0.141 | 0.00 | 2.6e-04 | 0.00 | 0.00 / 0.00 | 42.7 / 2.3 | 20 | 112.7 |

Control 2, untrained head, seed c = r_p +1: readings at the tolerances 1e-07 / 0.0001 / 0.01, and the centre's standard error (means over world seeds [0, 1, 2])

| arm | group | rank <= 1 at 1e-07 / 0.0001 / 0.01 | rank <= 1 or mirror-blind at 1e-07 / 0.0001 / 0.01 | rank <= 1, mirror- or second-solution-blind at 1e-07 / 0.0001 / 0.01 | pair inside gate span (reactions and protein) at 1e-07 / 0.0001 / 0.01 | median standard error of c, pH (width fixed / width free / width and gates free / and the compartments' sensitivities free) | proteins with no mirror at this seed | second solutions inside the width bounds / of them output-blind |
|---|---|---|---|---|---|---|---|---|
| post_loop/raw/inert/own_field | one | 1.00 / 1.00 / 1.00 | 1.00 / 1.00 / 1.00 | 1.00 / 1.00 / 1.00 | 1.00 / 1.00 / 1.00 | 89.90 / 1.5e+17 / 4.6e+16 / 4.6e+16 | 0 | 0 / 0 |
| post_loop/raw/inert/own_field | two | 0.00 / 0.00 / 0.31 | 0.00 / 0.00 / 0.31 | 0.64 / 0.64 / 0.89 | 1.00 / 1.00 / 1.00 | 109.66 / 3685.84 / 7.9e+16 / 7.9e+16 | 0 | 23 / 23 |
| post_loop/raw/inert/own_field | three_or_more | 0.00 / 0.00 / 0.33 | 0.00 / 0.00 / 0.33 | 0.00 / 0.00 / 0.33 | 1.00 / 1.00 / 1.00 | 70.09 / 2508.14 / 2.8e+16 / 2.8e+16 | 0 | 0 / 0 |
| post_loop/raw/live/own_field | one | 0.00 / 0.00 / 0.32 | 0.00 / 0.00 / 0.32 | 0.00 / 0.00 / 0.32 | 0.00 / 0.00 / 0.08 | 93.89 / 4669.33 / 2.6e+04 / 3.1e+04 | 0 | 0 / 0 |
| post_loop/raw/live/own_field | two | 0.00 / 0.00 / 0.03 | 0.00 / 0.00 / 0.03 | 0.00 / 0.00 / 0.03 | 0.00 / 0.00 / 0.06 | 109.36 / 1508.12 / 1.2e+04 / 1.3e+04 | 0 | 23 / 0 |
| post_loop/raw/live/own_field | three_or_more | 0.00 / 0.00 / 0.07 | 0.00 / 0.00 / 0.07 | 0.00 / 0.00 / 0.07 | 0.00 / 0.00 / 0.03 | 68.61 / 934.09 / 4321.06 / 5181.63 | 0 | 0 / 0 |
| post_loop/normalised/inert/own_field | one | 1.00 / 1.00 / 1.00 | 1.00 / 1.00 / 1.00 | 1.00 / 1.00 / 1.00 | 1.00 / 1.00 / 1.00 | inf / inf / inf / inf | 0 | 0 / 0 |
| post_loop/normalised/inert/own_field | two | 1.00 / 1.00 / 1.00 | 1.00 / 1.00 / 1.00 | 1.00 / 1.00 / 1.00 | 1.00 / 1.00 / 1.00 | inf / inf / inf / inf | 0 | 23 / 23 |
| post_loop/normalised/inert/own_field | three_or_more | 1.00 / 1.00 / 1.00 | 1.00 / 1.00 / 1.00 | 1.00 / 1.00 / 1.00 | 1.00 / 1.00 / 1.00 | inf / inf / inf / inf | 0 | 0 / 0 |
| post_loop/normalised/live/own_field | one | 0.00 / 0.00 / 0.01 | 0.00 / 0.00 / 0.01 | 0.00 / 0.00 / 0.01 | 0.00 / 0.00 / 0.04 | 1135.67 / 1.0e+04 / 1.9e+04 / 2.3e+04 | 0 | 0 / 0 |
| post_loop/normalised/live/own_field | two | 0.00 / 0.00 / 0.00 | 0.00 / 0.00 / 0.00 | 0.00 / 0.00 / 0.00 | 0.00 / 0.00 / 0.00 | 861.35 / 3594.71 / 6141.32 / 7066.43 | 0 | 23 / 0 |
| post_loop/normalised/live/own_field | three_or_more | 0.00 / 0.00 / 0.00 | 0.00 / 0.00 / 0.00 | 0.00 / 0.00 / 0.00 | 0.00 / 0.00 / 0.00 | 466.07 / 1417.14 / 2872.62 / 3778.49 | 0 | 0 / 0 |
| inside/raw/inert/edge | one | 1.00 / 1.00 / 1.00 | 1.00 / 1.00 / 1.00 | 1.00 / 1.00 / 1.00 | 1.00 / 1.00 / 1.00 | 75.89 / 2.0e+17 / 4.1e+16 / 4.1e+16 | 0 | 0 / 0 |
| inside/raw/inert/edge | two | 0.00 / 0.42 / 0.94 | 0.00 / 0.42 / 0.94 | 0.64 / 0.94 / 1.00 | 1.00 / 1.00 / 1.00 | 96.65 / 3.7e+05 / 6.2e+16 / 6.2e+16 | 0 | 23 / 23 |
| inside/raw/inert/edge | three_or_more | 0.00 / 0.27 / 1.00 | 0.00 / 0.27 / 1.00 | 0.00 / 0.27 / 1.00 | 1.00 / 1.00 / 1.00 | 57.61 / 1.7e+05 / 5.1e+16 / 5.1e+16 | 0 | 0 / 0 |
| inside/raw/live/edge | one | 0.00 / 0.00 / 0.41 | 0.00 / 0.00 / 0.41 | 0.00 / 0.00 / 0.41 | 0.16 / 0.16 / 0.49 | 81.59 / 6501.87 / 2.4e+05 / 2.4e+05 | 0 | 0 / 0 |
| inside/raw/live/edge | two | 0.00 / 0.00 / 0.31 | 0.00 / 0.00 / 0.31 | 0.00 / 0.00 / 0.31 | 0.14 / 0.14 / 0.28 | 96.69 / 3086.09 / 4.9e+04 / 4.9e+04 | 0 | 23 / 0 |
| inside/raw/live/edge | three_or_more | 0.00 / 0.00 / 0.27 | 0.00 / 0.00 / 0.27 | 0.00 / 0.00 / 0.27 | 0.30 / 0.30 / 0.37 | 58.81 / 2219.21 / 3.9e+12 / 4.2e+11 | 0 | 0 / 0 |
| inside/normalised/inert/edge | one | 1.00 / 1.00 / 1.00 | 1.00 / 1.00 / 1.00 | 1.00 / 1.00 / 1.00 | 1.00 / 1.00 / 1.00 | inf / inf / inf / inf | 0 | 0 / 0 |
| inside/normalised/inert/edge | two | 1.00 / 1.00 / 1.00 | 1.00 / 1.00 / 1.00 | 1.00 / 1.00 / 1.00 | 1.00 / 1.00 / 1.00 | inf / inf / inf / inf | 0 | 23 / 23 |
| inside/normalised/inert/edge | three_or_more | 1.00 / 1.00 / 1.00 | 1.00 / 1.00 / 1.00 | 1.00 / 1.00 / 1.00 | 1.00 / 1.00 / 1.00 | inf / inf / inf / inf | 0 | 0 / 0 |
| inside/normalised/live/edge | one | 0.01 / 0.04 / 0.60 | 0.01 / 0.04 / 0.60 | 0.01 / 0.04 / 0.60 | 0.28 / 0.28 / 0.29 | 2398.28 / 6.6e+05 / 5.0e+07 / 5.0e+07 | 0 | 0 / 0 |
| inside/normalised/live/edge | two | 0.00 / 0.00 / 0.03 | 0.00 / 0.00 / 0.03 | 0.00 / 0.00 / 0.03 | 0.14 / 0.14 / 0.14 | 803.38 / 6413.37 / 2.5e+04 / 2.5e+04 | 0 | 23 / 0 |
| inside/normalised/live/edge | three_or_more | 0.00 / 0.00 / 0.07 | 0.00 / 0.00 / 0.07 | 0.00 / 0.00 / 0.07 | 0.30 / 0.30 / 0.33 | 586.31 / 2465.28 / 1.0e+14 / 4.3e+13 | 0 | 0 / 0 |
| inside/raw/inert/node | one | 1.00 / 1.00 / 1.00 | 1.00 / 1.00 / 1.00 | 1.00 / 1.00 / 1.00 | 1.00 / 1.00 / 1.00 | 81.86 / 6.9e+16 / 4.0e+16 / 4.0e+16 | 0 | 0 / 0 |
| inside/raw/inert/node | two | 0.00 / 0.00 / 0.50 | 0.00 / 0.00 / 0.50 | 0.64 / 0.64 / 0.94 | 1.00 / 1.00 / 1.00 | 99.10 / 4744.97 / 4.7e+16 / 4.7e+16 | 0 | 23 / 23 |
| inside/raw/inert/node | three_or_more | 0.00 / 0.00 / 0.33 | 0.00 / 0.00 / 0.33 | 0.00 / 0.00 / 0.33 | 1.00 / 1.00 / 1.00 | 59.70 / 2964.39 / 1.7e+16 / 1.7e+16 | 0 | 0 / 0 |
| inside/raw/live/node | one | 0.00 / 0.00 / 0.40 | 0.00 / 0.00 / 0.40 | 0.00 / 0.00 / 0.40 | 0.00 / 0.00 / 0.25 | 87.47 / 8934.50 / 3.1e+04 / 4.1e+04 | 0 | 0 / 0 |
| inside/raw/live/node | two | 0.00 / 0.00 / 0.17 | 0.00 / 0.00 / 0.17 | 0.00 / 0.00 / 0.17 | 0.00 / 0.00 / 0.19 | 99.13 / 1550.22 / 1.4e+04 / 1.6e+04 | 0 | 23 / 0 |
| inside/raw/live/node | three_or_more | 0.00 / 0.00 / 0.13 | 0.00 / 0.00 / 0.13 | 0.00 / 0.00 / 0.13 | 0.00 / 0.00 / 0.07 | 60.43 / 1097.89 / 4929.23 / 6669.69 | 0 | 0 / 0 |
| inside/normalised/inert/node | one | 1.00 / 1.00 / 1.00 | 1.00 / 1.00 / 1.00 | 1.00 / 1.00 / 1.00 | 1.00 / 1.00 / 1.00 | inf / inf / inf / inf | 0 | 0 / 0 |
| inside/normalised/inert/node | two | 1.00 / 1.00 / 1.00 | 1.00 / 1.00 / 1.00 | 1.00 / 1.00 / 1.00 | 1.00 / 1.00 / 1.00 | inf / inf / inf / inf | 0 | 23 / 23 |
| inside/normalised/inert/node | three_or_more | 1.00 / 1.00 / 1.00 | 1.00 / 1.00 / 1.00 | 1.00 / 1.00 / 1.00 | 1.00 / 1.00 / 1.00 | inf / inf / inf / inf | 0 | 0 / 0 |
| inside/normalised/live/node | one | 0.00 / 0.00 / 0.23 | 0.00 / 0.00 / 0.23 | 0.00 / 0.00 / 0.23 | 0.00 / 0.00 / 0.03 | 1972.51 / 8.0e+04 / 1.7e+05 / 2.1e+05 | 0 | 0 / 0 |
| inside/normalised/live/node | two | 0.00 / 0.00 / 0.00 | 0.00 / 0.00 / 0.00 | 0.00 / 0.00 / 0.00 | 0.00 / 0.00 / 0.00 | 853.83 / 6501.42 / 1.1e+04 / 1.3e+04 | 0 | 23 / 0 |
| inside/normalised/live/node | three_or_more | 0.00 / 0.00 / 0.03 | 0.00 / 0.00 / 0.03 | 0.00 / 0.00 / 0.03 | 0.00 / 0.00 / 0.00 | 588.81 / 2289.15 / 6433.32 / 8820.98 | 0 | 0 / 0 |

Control 2, untrained head, seed c = r_p -1, s = 1.5 (means over world seeds [0, 1, 2])

| arm | group | proteins | median norm dP/dc | median norm dP/ds | rank 0 | rank 1 | rank 2 | median sigma2/sigma1 | mirror-blind | median largest mirror change | rank <= 1 or mirror-blind | pair inside gate span: reactions / reactions and protein | median perturbations moved (> 1e-6 / > 1e-4) | unsettled perturbations left out (largest over seeds) | seconds |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| post_loop/raw/inert/own_field | one | 25.0 | 0.005 | 0.004 | 0.00 | 1.00 | 0.00 | 3.3e-16 | 1.00 | 0.000 | 1.00 | 1.00 / 1.00 | 96.3 / 10.0 | 0 | 81.3 |
| post_loop/raw/inert/own_field | two | 12.0 | 0.006 | 0.005 | 0.00 | 0.00 | 1.00 | 0.014 | 0.00 | 3.8e-04 | 0.00 | 1.00 / 1.00 | 124.3 / 9.0 | 0 | 81.3 |
| post_loop/raw/inert/own_field | three_or_more | 10.0 | 0.006 | 0.011 | 0.00 | 0.00 | 1.00 | 0.028 | 0.00 | 5.0e-04 | 0.00 | 1.00 / 1.00 | 154.8 / 10.2 | 0 | 81.3 |
| post_loop/raw/live/own_field | one | 25.0 | 0.005 | 0.003 | 0.00 | 0.00 | 1.00 | 0.026 | 0.00 | 1.6e-04 | 0.00 | 0.00 / 0.00 | 95.7 / 10.0 | 0 | 86.7 |
| post_loop/raw/live/own_field | two | 12.0 | 0.006 | 0.005 | 0.00 | 0.00 | 1.00 | 0.039 | 0.00 | 4.2e-04 | 0.00 | 0.00 / 0.00 | 125.0 / 8.5 | 0 | 86.7 |
| post_loop/raw/live/own_field | three_or_more | 10.0 | 0.006 | 0.011 | 0.00 | 0.00 | 1.00 | 0.044 | 0.00 | 6.0e-04 | 0.00 | 0.00 / 0.00 | 155.0 / 9.5 | 0 | 86.7 |
| post_loop/normalised/inert/own_field | one | 25.0 | 0.000 | 0.000 | 1.00 | 0.00 | 0.00 | 0.000 | 1.00 | 0.000 | 1.00 | 1.00 / 1.00 | 0.0 / 0.0 | 0 | 112.2 |
| post_loop/normalised/inert/own_field | two | 12.0 | 0.000 | 0.000 | 1.00 | 0.00 | 0.00 | 0.000 | 1.00 | 0.000 | 1.00 | 1.00 / 1.00 | 0.0 / 0.0 | 0 | 112.2 |
| post_loop/normalised/inert/own_field | three_or_more | 10.0 | 0.000 | 0.000 | 1.00 | 0.00 | 0.00 | 0.000 | 1.00 | 0.000 | 1.00 | 1.00 / 1.00 | 0.0 / 0.0 | 0 | 112.2 |
| post_loop/normalised/live/own_field | one | 25.0 | 3.6e-04 | 5.7e-04 | 0.00 | 0.00 | 1.00 | 0.047 | 0.00 | 2.4e-04 | 0.00 | 0.00 / 0.00 | 22.0 / 0.7 | 0 | 108.1 |
| post_loop/normalised/live/own_field | two | 12.0 | 5.1e-04 | 7.2e-04 | 0.00 | 0.00 | 1.00 | 0.150 | 0.00 | 1.4e-04 | 0.00 | 0.00 / 0.00 | 37.5 / 0.5 | 0 | 108.1 |
| post_loop/normalised/live/own_field | three_or_more | 10.0 | 0.002 | 0.003 | 0.00 | 0.00 | 1.00 | 0.179 | 0.00 | 3.1e-04 | 0.00 | 0.00 / 0.00 | 46.7 / 2.3 | 0 | 108.1 |
| inside/raw/inert/edge | one | 25.0 | 0.006 | 0.004 | 0.00 | 1.00 | 0.00 | 1.9e-16 | 1.00 | 0.000 | 1.00 | 0.00 / 1.00 | 9.7 / 9.0 | 0 | 82.5 |
| inside/raw/inert/edge | two | 12.0 | 0.006 | 0.006 | 0.00 | 0.00 | 1.00 | 1.6e-04 | 0.00 | 4.3e-04 | 0.00 | 0.00 / 1.00 | 10.7 / 8.7 | 0 | 82.5 |
| inside/raw/inert/edge | three_or_more | 10.0 | 0.007 | 0.013 | 0.00 | 0.00 | 1.00 | 3.7e-04 | 0.00 | 5.2e-04 | 0.00 | 0.00 / 1.00 | 11.0 / 9.0 | 0 | 82.5 |
| inside/raw/live/edge | one | 25.0 | 0.005 | 0.004 | 0.00 | 0.00 | 1.00 | 0.012 | 0.00 | 1.3e-04 | 0.00 | 0.00 / 0.16 | 9.7 / 9.3 | 0 | 183.5 |
| inside/raw/live/edge | two | 12.0 | 0.006 | 0.005 | 0.00 | 0.00 | 1.00 | 0.014 | 0.00 | 4.4e-04 | 0.00 | 0.00 / 0.14 | 10.7 / 8.8 | 0 | 183.5 |
| inside/raw/live/edge | three_or_more | 10.0 | 0.007 | 0.013 | 0.00 | 0.00 | 1.00 | 0.016 | 0.00 | 5.8e-04 | 0.00 | 0.00 / 0.30 | 11.0 / 9.0 | 0 | 183.5 |
| inside/normalised/inert/edge | one | 25.0 | 0.000 | 0.000 | 1.00 | 0.00 | 0.00 | 0.000 | 1.00 | 0.000 | 1.00 | 1.00 / 1.00 | 0.0 / 0.0 | 0 | 120.0 |
| inside/normalised/inert/edge | two | 12.0 | 0.000 | 0.000 | 1.00 | 0.00 | 0.00 | 0.000 | 1.00 | 0.000 | 1.00 | 1.00 / 1.00 | 0.0 / 0.0 | 0 | 120.0 |
| inside/normalised/inert/edge | three_or_more | 10.0 | 0.000 | 0.000 | 1.00 | 0.00 | 0.00 | 0.000 | 1.00 | 0.000 | 1.00 | 1.00 / 1.00 | 0.0 / 0.0 | 0 | 120.0 |
| inside/normalised/live/edge | one | 25.0 | 4.8e-04 | 6.7e-04 | 0.00 | 0.00 | 1.00 | 0.007 | 0.00 | 2.8e-04 | 0.00 | 0.00 / 0.16 | 8.0 / 0.3 | 1 | 229.8 |
| inside/normalised/live/edge | two | 12.0 | 5.3e-04 | 7.2e-04 | 0.00 | 0.00 | 1.00 | 0.118 | 0.00 | 1.5e-04 | 0.00 | 0.00 / 0.14 | 9.2 / 0.5 | 1 | 229.8 |
| inside/normalised/live/edge | three_or_more | 10.0 | 0.002 | 0.003 | 0.00 | 0.00 | 1.00 | 0.147 | 0.00 | 3.8e-04 | 0.00 | 0.00 / 0.30 | 9.2 / 2.7 | 1 | 229.8 |
| inside/raw/inert/node | one | 25.0 | 0.005 | 0.004 | 0.00 | 1.00 | 0.00 | 5.1e-16 | 1.00 | 0.000 | 1.00 | 1.00 / 1.00 | 73.7 / 11.3 | 0 | 117.0 |
| inside/raw/inert/node | two | 12.0 | 0.006 | 0.005 | 0.00 | 0.00 | 1.00 | 0.009 | 0.00 | 4.1e-04 | 0.00 | 1.00 / 1.00 | 105.3 / 9.0 | 0 | 117.0 |
| inside/raw/inert/node | three_or_more | 10.0 | 0.007 | 0.013 | 0.00 | 0.00 | 1.00 | 0.028 | 0.00 | 6.0e-04 | 0.00 | 1.00 / 1.00 | 144.7 / 11.0 | 0 | 117.0 |
| inside/raw/live/node | one | 25.0 | 0.005 | 0.004 | 0.00 | 0.00 | 1.00 | 0.015 | 0.00 | 9.8e-05 | 0.00 | 0.00 / 0.00 | 73.3 / 11.0 | 0 | 107.2 |
| inside/raw/live/node | two | 12.0 | 0.006 | 0.005 | 0.00 | 0.00 | 1.00 | 0.025 | 0.00 | 4.3e-04 | 0.00 | 0.00 / 0.00 | 104.5 / 9.0 | 0 | 107.2 |
| inside/raw/live/node | three_or_more | 10.0 | 0.007 | 0.013 | 0.00 | 0.00 | 1.00 | 0.037 | 0.00 | 6.5e-04 | 0.00 | 0.00 / 0.00 | 143.5 / 11.0 | 0 | 107.2 |
| inside/normalised/inert/node | one | 25.0 | 0.000 | 0.000 | 1.00 | 0.00 | 0.00 | 0.000 | 1.00 | 0.000 | 1.00 | 1.00 / 1.00 | 0.0 / 0.0 | 0 | 46.0 |
| inside/normalised/inert/node | two | 12.0 | 0.000 | 0.000 | 1.00 | 0.00 | 0.00 | 0.000 | 1.00 | 0.000 | 1.00 | 1.00 / 1.00 | 0.0 / 0.0 | 0 | 46.0 |
| inside/normalised/inert/node | three_or_more | 10.0 | 0.000 | 0.000 | 1.00 | 0.00 | 0.00 | 0.000 | 1.00 | 0.000 | 1.00 | 1.00 / 1.00 | 0.0 / 0.0 | 0 | 46.0 |
| inside/normalised/live/node | one | 25.0 | 4.0e-04 | 5.4e-04 | 0.00 | 0.00 | 1.00 | 0.034 | 0.00 | 2.4e-04 | 0.00 | 0.00 / 0.00 | 22.7 / 0.7 | 1 | 129.3 |
| inside/normalised/live/node | two | 12.0 | 5.3e-04 | 7.8e-04 | 0.00 | 0.00 | 1.00 | 0.135 | 0.00 | 1.5e-04 | 0.00 | 0.00 / 0.00 | 39.0 / 0.7 | 1 | 129.3 |
| inside/normalised/live/node | three_or_more | 10.0 | 0.002 | 0.003 | 0.00 | 0.00 | 1.00 | 0.159 | 0.00 | 3.6e-04 | 0.00 | 0.00 / 0.00 | 48.7 / 2.7 | 1 | 129.3 |

Control 2, untrained head, seed c = r_p -1: readings at the tolerances 1e-07 / 0.0001 / 0.01, and the centre's standard error (means over world seeds [0, 1, 2])

| arm | group | rank <= 1 at 1e-07 / 0.0001 / 0.01 | rank <= 1 or mirror-blind at 1e-07 / 0.0001 / 0.01 | rank <= 1, mirror- or second-solution-blind at 1e-07 / 0.0001 / 0.01 | pair inside gate span (reactions and protein) at 1e-07 / 0.0001 / 0.01 | median standard error of c, pH (width fixed / width free / width and gates free / and the compartments' sensitivities free) | proteins with no mirror at this seed | second solutions inside the width bounds / of them output-blind |
|---|---|---|---|---|---|---|---|---|
| post_loop/raw/inert/own_field | one | 1.00 / 1.00 / 1.00 | 1.00 / 1.00 / 1.00 | 1.00 / 1.00 / 1.00 | 1.00 / 1.00 / 1.00 | 89.73 / 1.8e+17 / 4.9e+16 / 4.9e+16 | 0 | 0 / 0 |
| post_loop/raw/inert/own_field | two | 0.00 / 0.00 / 0.31 | 0.00 / 0.00 / 0.31 | 0.64 / 0.64 / 0.89 | 1.00 / 1.00 / 1.00 | 100.82 / 3702.60 / 5.1e+16 / 5.1e+16 | 0 | 23 / 23 |
| post_loop/raw/inert/own_field | three_or_more | 0.00 / 0.00 / 0.27 | 0.00 / 0.00 / 0.27 | 0.00 / 0.00 / 0.27 | 1.00 / 1.00 / 1.00 | 79.98 / 1477.54 / 3.0e+16 / 3.0e+16 | 0 | 0 / 0 |
| post_loop/raw/live/own_field | one | 0.00 / 0.00 / 0.31 | 0.00 / 0.00 / 0.31 | 0.00 / 0.00 / 0.31 | 0.00 / 0.00 / 0.09 | 92.56 / 3060.02 / 8.8e+04 / 9.7e+04 | 0 | 0 / 0 |
| post_loop/raw/live/own_field | two | 0.00 / 0.00 / 0.00 | 0.00 / 0.00 / 0.00 | 0.00 / 0.00 / 0.00 | 0.00 / 0.00 / 0.03 | 100.09 / 1466.07 / 1.5e+04 / 1.7e+04 | 0 | 23 / 0 |
| post_loop/raw/live/own_field | three_or_more | 0.00 / 0.00 / 0.07 | 0.00 / 0.00 / 0.07 | 0.00 / 0.00 / 0.07 | 0.00 / 0.00 / 0.20 | 77.77 / 1019.86 / 6444.07 / 7860.81 | 0 | 0 / 0 |
| post_loop/normalised/inert/own_field | one | 1.00 / 1.00 / 1.00 | 1.00 / 1.00 / 1.00 | 1.00 / 1.00 / 1.00 | 1.00 / 1.00 / 1.00 | inf / inf / inf / inf | 0 | 0 / 0 |
| post_loop/normalised/inert/own_field | two | 1.00 / 1.00 / 1.00 | 1.00 / 1.00 / 1.00 | 1.00 / 1.00 / 1.00 | 1.00 / 1.00 / 1.00 | inf / inf / inf / inf | 0 | 23 / 23 |
| post_loop/normalised/inert/own_field | three_or_more | 1.00 / 1.00 / 1.00 | 1.00 / 1.00 / 1.00 | 1.00 / 1.00 / 1.00 | 1.00 / 1.00 / 1.00 | inf / inf / inf / inf | 0 | 0 / 0 |
| post_loop/normalised/live/own_field | one | 0.00 / 0.00 / 0.04 | 0.00 / 0.00 / 0.04 | 0.00 / 0.00 / 0.04 | 0.00 / 0.00 / 0.00 | 2048.33 / 3.1e+04 / 6.0e+04 / 6.9e+04 | 0 | 0 / 0 |
| post_loop/normalised/live/own_field | two | 0.00 / 0.00 / 0.00 | 0.00 / 0.00 / 0.00 | 0.00 / 0.00 / 0.00 | 0.00 / 0.00 / 0.00 | 1072.26 / 6257.95 / 1.0e+04 / 1.2e+04 | 0 | 23 / 0 |
| post_loop/normalised/live/own_field | three_or_more | 0.00 / 0.00 / 0.00 | 0.00 / 0.00 / 0.00 | 0.00 / 0.00 / 0.00 | 0.00 / 0.00 / 0.00 | 657.20 / 2092.81 / 3830.76 / 5110.01 | 0 | 0 / 0 |
| inside/raw/inert/edge | one | 1.00 / 1.00 / 1.00 | 1.00 / 1.00 / 1.00 | 1.00 / 1.00 / 1.00 | 1.00 / 1.00 / 1.00 | 75.73 / 1.8e+17 / 4.1e+16 / 4.1e+16 | 0 | 0 / 0 |
| inside/raw/inert/edge | two | 0.00 / 0.44 / 0.94 | 0.00 / 0.44 / 0.94 | 0.64 / 0.94 / 1.00 | 1.00 / 1.00 / 1.00 | 87.85 / 3.5e+05 / 8.0e+16 / 8.0e+16 | 0 | 23 / 23 |
| inside/raw/inert/edge | three_or_more | 0.00 / 0.17 / 1.00 | 0.00 / 0.17 / 1.00 | 0.00 / 0.17 / 1.00 | 1.00 / 1.00 / 1.00 | 64.62 / 7.5e+04 / 2.3e+16 / 2.3e+16 | 0 | 0 / 0 |
| inside/raw/live/edge | one | 0.00 / 0.00 / 0.40 | 0.00 / 0.00 / 0.40 | 0.00 / 0.00 / 0.40 | 0.16 / 0.17 / 0.47 | 78.97 / 4278.52 / 3.2e+05 / 3.2e+05 | 0 | 0 / 0 |
| inside/raw/live/edge | two | 0.00 / 0.00 / 0.42 | 0.00 / 0.00 / 0.42 | 0.00 / 0.00 / 0.42 | 0.14 / 0.14 / 0.28 | 87.53 / 2773.14 / 1.9e+04 / 1.9e+04 | 0 | 23 / 0 |
| inside/raw/live/edge | three_or_more | 0.00 / 0.00 / 0.37 | 0.00 / 0.00 / 0.37 | 0.00 / 0.00 / 0.37 | 0.30 / 0.30 / 0.47 | 63.22 / 3745.30 / 4.7e+12 / 1.2e+12 | 0 | 0 / 0 |
| inside/normalised/inert/edge | one | 1.00 / 1.00 / 1.00 | 1.00 / 1.00 / 1.00 | 1.00 / 1.00 / 1.00 | 1.00 / 1.00 / 1.00 | inf / inf / inf / inf | 0 | 0 / 0 |
| inside/normalised/inert/edge | two | 1.00 / 1.00 / 1.00 | 1.00 / 1.00 / 1.00 | 1.00 / 1.00 / 1.00 | 1.00 / 1.00 / 1.00 | inf / inf / inf / inf | 0 | 23 / 23 |
| inside/normalised/inert/edge | three_or_more | 1.00 / 1.00 / 1.00 | 1.00 / 1.00 / 1.00 | 1.00 / 1.00 / 1.00 | 1.00 / 1.00 / 1.00 | inf / inf / inf / inf | 0 | 0 / 0 |
| inside/normalised/live/edge | one | 0.00 / 0.00 / 0.47 | 0.00 / 0.00 / 0.47 | 0.00 / 0.00 / 0.47 | 0.16 / 0.16 / 0.16 | 1942.45 / 1.8e+05 / 6.5e+06 / 6.5e+06 | 0 | 0 / 0 |
| inside/normalised/live/edge | two | 0.00 / 0.00 / 0.06 | 0.00 / 0.00 / 0.06 | 0.00 / 0.00 / 0.06 | 0.14 / 0.14 / 0.14 | 921.95 / 6555.14 / 2.7e+04 / 2.7e+04 | 0 | 23 / 0 |
| inside/normalised/live/edge | three_or_more | 0.00 / 0.00 / 0.00 | 0.00 / 0.00 / 0.00 | 0.00 / 0.00 / 0.00 | 0.30 / 0.30 / 0.30 | 518.69 / 3868.91 / 1.1e+13 / 5.8e+12 | 0 | 0 / 0 |
| inside/raw/inert/node | one | 1.00 / 1.00 / 1.00 | 1.00 / 1.00 / 1.00 | 1.00 / 1.00 / 1.00 | 1.00 / 1.00 / 1.00 | 82.69 / 8.7e+16 / 4.8e+16 / 4.8e+16 | 0 | 0 / 0 |
| inside/raw/inert/node | two | 0.00 / 0.00 / 0.44 | 0.00 / 0.00 / 0.44 | 0.64 / 0.64 / 0.97 | 1.00 / 1.00 / 1.00 | 88.07 / 5521.43 / 5.0e+16 / 5.0e+16 | 0 | 23 / 23 |
| inside/raw/inert/node | three_or_more | 0.00 / 0.00 / 0.30 | 0.00 / 0.00 / 0.30 | 0.00 / 0.00 / 0.30 | 1.00 / 1.00 / 1.00 | 70.27 / 1421.69 / 2.0e+16 / 2.0e+16 | 0 | 0 / 0 |
| inside/raw/live/node | one | 0.00 / 0.00 / 0.37 | 0.00 / 0.00 / 0.37 | 0.00 / 0.00 / 0.37 | 0.00 / 0.00 / 0.33 | 83.16 / 4455.06 / 1.5e+05 / 1.7e+05 | 0 | 0 / 0 |
| inside/raw/live/node | two | 0.00 / 0.00 / 0.19 | 0.00 / 0.00 / 0.19 | 0.00 / 0.00 / 0.19 | 0.00 / 0.00 / 0.25 | 87.97 / 1891.62 / 2.4e+04 / 2.6e+04 | 0 | 23 / 0 |
| inside/raw/live/node | three_or_more | 0.00 / 0.00 / 0.13 | 0.00 / 0.00 / 0.13 | 0.00 / 0.00 / 0.13 | 0.00 / 0.00 / 0.30 | 69.18 / 1171.66 / 1.5e+04 / 2.2e+04 | 0 | 0 / 0 |
| inside/normalised/inert/node | one | 1.00 / 1.00 / 1.00 | 1.00 / 1.00 / 1.00 | 1.00 / 1.00 / 1.00 | 1.00 / 1.00 / 1.00 | inf / inf / inf / inf | 0 | 0 / 0 |
| inside/normalised/inert/node | two | 1.00 / 1.00 / 1.00 | 1.00 / 1.00 / 1.00 | 1.00 / 1.00 / 1.00 | 1.00 / 1.00 / 1.00 | inf / inf / inf / inf | 0 | 23 / 23 |
| inside/normalised/inert/node | three_or_more | 1.00 / 1.00 / 1.00 | 1.00 / 1.00 / 1.00 | 1.00 / 1.00 / 1.00 | 1.00 / 1.00 / 1.00 | inf / inf / inf / inf | 0 | 0 / 0 |
| inside/normalised/live/node | one | 0.00 / 0.00 / 0.08 | 0.00 / 0.00 / 0.08 | 0.00 / 0.00 / 0.08 | 0.00 / 0.00 / 0.00 | 1893.12 / 3.3e+04 / 8.2e+04 / 8.3e+04 | 0 | 0 / 0 |
| inside/normalised/live/node | two | 0.00 / 0.00 / 0.00 | 0.00 / 0.00 / 0.00 | 0.00 / 0.00 / 0.00 | 0.00 / 0.00 / 0.00 | 908.44 / 5117.90 / 9448.20 / 1.1e+04 | 0 | 23 / 0 |
| inside/normalised/live/node | three_or_more | 0.00 / 0.00 / 0.00 | 0.00 / 0.00 / 0.00 | 0.00 / 0.00 / 0.00 | 0.00 / 0.00 / 0.00 | 523.42 / 1747.46 / 4477.56 / 5535.05 | 0 | 0 / 0 |

Control 2, planted head, seed c = r_p +0, s = 1.5 (means over world seeds [0, 1, 2])

| arm | group | proteins | median norm dP/dc | median norm dP/ds | rank 0 | rank 1 | rank 2 | median sigma2/sigma1 | mirror-blind | median largest mirror change | rank <= 1 or mirror-blind | pair inside gate span: reactions / reactions and protein | median perturbations moved (> 1e-6 / > 1e-4) | unsettled perturbations left out (largest over seeds) | seconds |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| post_loop/raw/inert/own_field | one | 25.0 | 0.000 | 0.000 | 1.00 | 0.00 | 0.00 | 0.000 | 0.00 | - | 1.00 | 1.00 / 1.00 | 0.0 / 0.0 | 0 | 81.3 |
| post_loop/raw/inert/own_field | two | 12.0 | 0.044 | 0.018 | 0.00 | 0.00 | 1.00 | 0.409 | 0.00 | 6.0e-04 | 0.00 | 1.00 / 1.00 | 158.2 / 38.7 | 0 | 81.3 |
| post_loop/raw/inert/own_field | three_or_more | 10.0 | 0.277 | 0.211 | 0.00 | 0.00 | 1.00 | 0.146 | 0.00 | 0.007 | 0.00 | 1.00 / 1.00 | 213.3 / 111.0 | 0 | 81.3 |
| post_loop/raw/live/own_field | one | 25.0 | 7.6e-04 | 1.6e-04 | 0.00 | 0.00 | 1.00 | 0.459 | 0.00 | - | 0.00 | 0.00 / 0.00 | 33.3 / 1.3 | 0 | 95.6 |
| post_loop/raw/live/own_field | two | 12.0 | 0.046 | 0.019 | 0.00 | 0.00 | 1.00 | 0.364 | 0.00 | 0.001 | 0.00 | 0.00 / 0.00 | 158.0 / 39.0 | 0 | 95.6 |
| post_loop/raw/live/own_field | three_or_more | 10.0 | 0.281 | 0.224 | 0.00 | 0.00 | 1.00 | 0.182 | 0.00 | 0.014 | 0.00 | 0.00 / 0.00 | 213.3 / 111.7 | 0 | 95.6 |
| post_loop/normalised/inert/own_field | one | 25.0 | 0.000 | 0.000 | 1.00 | 0.00 | 0.00 | 0.000 | 0.00 | - | 1.00 | 1.00 / 1.00 | 0.0 / 0.0 | 0 | 59.6 |
| post_loop/normalised/inert/own_field | two | 12.0 | 0.000 | 0.000 | 1.00 | 0.00 | 0.00 | 0.000 | 1.00 | 0.000 | 1.00 | 1.00 / 1.00 | 0.0 / 0.0 | 0 | 59.6 |
| post_loop/normalised/inert/own_field | three_or_more | 10.0 | 0.000 | 0.000 | 1.00 | 0.00 | 0.00 | 0.000 | 1.00 | 0.000 | 1.00 | 1.00 / 1.00 | 0.0 / 0.0 | 0 | 59.6 |
| post_loop/normalised/live/own_field | one | 25.0 | 7.6e-04 | 1.6e-04 | 0.00 | 0.00 | 1.00 | 0.459 | 0.00 | - | 0.00 | 0.00 / 0.00 | 33.3 / 1.3 | 0 | 122.5 |
| post_loop/normalised/live/own_field | two | 12.0 | 0.002 | 0.002 | 0.00 | 0.00 | 1.00 | 0.281 | 0.00 | 9.3e-04 | 0.00 | 0.00 / 0.00 | 67.5 / 8.3 | 0 | 122.5 |
| post_loop/normalised/live/own_field | three_or_more | 10.0 | 0.030 | 0.041 | 0.00 | 0.00 | 1.00 | 0.255 | 0.00 | 0.004 | 0.00 | 0.00 / 0.00 | 136.8 / 33.7 | 0 | 122.5 |
| inside/raw/inert/edge | one | 25.0 | 0.000 | 0.000 | 1.00 | 0.00 | 0.00 | 0.000 | 0.00 | - | 1.00 | 1.00 / 1.00 | 0.0 / 0.0 | 0 | 94.1 |
| inside/raw/inert/edge | two | 12.0 | 0.089 | 0.050 | 0.00 | 0.00 | 1.00 | 0.268 | 0.00 | 0.008 | 0.00 | 0.00 / 1.00 | 10.7 / 10.7 | 0 | 94.1 |
| inside/raw/inert/edge | three_or_more | 10.0 | 0.306 | 0.239 | 0.00 | 0.00 | 1.00 | 0.235 | 0.00 | 0.019 | 0.00 | 0.00 / 1.00 | 11.0 / 11.0 | 0 | 94.1 |
| inside/raw/live/edge | one | 25.0 | 0.003 | 2.4e-04 | 0.00 | 0.00 | 1.00 | 0.367 | 0.00 | - | 0.00 | 0.00 / 0.00 | 9.7 / 6.7 | 0 | 180.5 |
| inside/raw/live/edge | two | 12.0 | 0.091 | 0.052 | 0.00 | 0.00 | 1.00 | 0.275 | 0.00 | 0.009 | 0.00 | 0.00 / 0.00 | 10.7 / 10.7 | 0 | 180.5 |
| inside/raw/live/edge | three_or_more | 10.0 | 0.313 | 0.251 | 0.00 | 0.00 | 1.00 | 0.259 | 0.00 | 0.021 | 0.00 | 0.00 / 0.00 | 11.0 / 11.0 | 0 | 180.5 |
| inside/normalised/inert/edge | one | 25.0 | 0.000 | 0.000 | 1.00 | 0.00 | 0.00 | 0.000 | 0.00 | - | 1.00 | 1.00 / 1.00 | 0.0 / 0.0 | 0 | 108.0 |
| inside/normalised/inert/edge | two | 12.0 | 0.000 | 0.000 | 1.00 | 0.00 | 0.00 | 0.000 | 1.00 | 0.000 | 1.00 | 1.00 / 1.00 | 0.0 / 0.0 | 0 | 108.0 |
| inside/normalised/inert/edge | three_or_more | 10.0 | 0.000 | 0.000 | 1.00 | 0.00 | 0.00 | 0.000 | 1.00 | 0.000 | 1.00 | 1.00 / 1.00 | 0.0 / 0.0 | 0 | 108.0 |
| inside/normalised/live/edge | one | 25.0 | 0.004 | 2.5e-04 | 0.00 | 0.00 | 1.00 | 0.370 | 0.00 | - | 0.00 | 0.00 / 0.00 | 9.7 / 6.3 | 5 | 151.2 |
| inside/normalised/live/edge | two | 12.0 | 0.008 | 0.007 | 0.00 | 0.00 | 1.00 | 0.158 | 0.00 | 0.005 | 0.00 | 0.00 / 0.00 | 10.7 / 7.2 | 5 | 151.2 |
| inside/normalised/live/edge | three_or_more | 10.0 | 0.029 | 0.032 | 0.00 | 0.00 | 1.00 | 0.282 | 0.00 | 0.004 | 0.00 | 0.00 / 0.00 | 10.8 / 8.8 | 5 | 151.2 |
| inside/raw/inert/node | one | 25.0 | 0.000 | 0.000 | 1.00 | 0.00 | 0.00 | 0.000 | 0.00 | - | 1.00 | 1.00 / 1.00 | 0.0 / 0.0 | 0 | 97.9 |
| inside/raw/inert/node | two | 12.0 | 0.088 | 0.049 | 0.00 | 0.00 | 1.00 | 0.248 | 0.00 | 0.005 | 0.00 | 1.00 / 1.00 | 189.7 / 72.0 | 0 | 97.9 |
| inside/raw/inert/node | three_or_more | 10.0 | 0.303 | 0.233 | 0.00 | 0.00 | 1.00 | 0.226 | 0.00 | 0.019 | 0.00 | 1.00 / 1.00 | 222.7 / 115.7 | 0 | 97.9 |
| inside/raw/live/node | one | 25.0 | 0.004 | 6.8e-04 | 0.00 | 0.00 | 1.00 | 0.513 | 0.00 | - | 0.00 | 0.00 / 0.00 | 55.0 / 8.0 | 0 | 96.4 |
| inside/raw/live/node | two | 12.0 | 0.089 | 0.052 | 0.00 | 0.00 | 1.00 | 0.275 | 0.00 | 0.010 | 0.00 | 0.00 / 0.00 | 189.2 / 72.2 | 0 | 96.4 |
| inside/raw/live/node | three_or_more | 10.0 | 0.310 | 0.248 | 0.00 | 0.00 | 1.00 | 0.240 | 0.00 | 0.019 | 0.00 | 0.00 / 0.00 | 222.2 / 114.5 | 0 | 96.4 |
| inside/normalised/inert/node | one | 25.0 | 0.000 | 0.000 | 1.00 | 0.00 | 0.00 | 0.000 | 0.00 | - | 1.00 | 1.00 / 1.00 | 0.0 / 0.0 | 0 | 31.9 |
| inside/normalised/inert/node | two | 12.0 | 0.000 | 0.000 | 1.00 | 0.00 | 0.00 | 0.000 | 1.00 | 0.000 | 1.00 | 1.00 / 1.00 | 0.0 / 0.0 | 0 | 31.9 |
| inside/normalised/inert/node | three_or_more | 10.0 | 0.000 | 0.000 | 1.00 | 0.00 | 0.00 | 0.000 | 1.00 | 0.000 | 1.00 | 1.00 / 1.00 | 0.0 / 0.0 | 0 | 31.9 |
| inside/normalised/live/node | one | 25.0 | 0.004 | 7.7e-04 | 0.00 | 0.00 | 1.00 | 0.491 | 0.00 | - | 0.00 | 0.00 / 0.00 | 58.0 / 8.7 | 5 | 68.5 |
| inside/normalised/live/node | two | 12.0 | 0.009 | 0.008 | 0.00 | 0.00 | 1.00 | 0.212 | 0.00 | 0.005 | 0.00 | 0.00 / 0.00 | 103.3 / 17.8 | 5 | 68.5 |
| inside/normalised/live/node | three_or_more | 10.0 | 0.030 | 0.035 | 0.00 | 0.00 | 1.00 | 0.387 | 0.00 | 0.004 | 0.00 | 0.00 / 0.00 | 156.8 / 39.7 | 5 | 68.5 |

Control 2, planted head, seed c = r_p +0: readings at the tolerances 1e-07 / 0.0001 / 0.01, and the centre's standard error (means over world seeds [0, 1, 2])

| arm | group | rank <= 1 at 1e-07 / 0.0001 / 0.01 | rank <= 1 or mirror-blind at 1e-07 / 0.0001 / 0.01 | rank <= 1, mirror- or second-solution-blind at 1e-07 / 0.0001 / 0.01 | pair inside gate span (reactions and protein) at 1e-07 / 0.0001 / 0.01 | median standard error of c, pH (width fixed / width free / width and gates free / and the compartments' sensitivities free) | proteins with no mirror at this seed | second solutions inside the width bounds / of them output-blind |
|---|---|---|---|---|---|---|---|---|
| post_loop/raw/inert/own_field | one | 1.00 / 1.00 / 1.00 | 1.00 / 1.00 / 1.00 | 1.00 / 1.00 / 1.00 | 1.00 / 1.00 / 1.00 | inf / inf / inf / inf | 75 | 0 / 0 |
| post_loop/raw/inert/own_field | two | 0.00 / 0.00 / 0.14 | 0.00 / 0.00 / 0.14 | 0.00 / 0.00 / 0.14 | 1.00 / 1.00 / 1.00 | 319.60 / 443.97 / 8.8e+16 / 8.8e+16 | 0 | 0 / 0 |
| post_loop/raw/inert/own_field | three_or_more | 0.00 / 0.00 / 0.07 | 0.00 / 0.00 / 0.07 | 0.00 / 0.00 / 0.07 | 1.00 / 1.00 / 1.00 | 1.62 / 33.81 / 1.6e+15 / 1.6e+15 | 0 | 0 / 0 |
| post_loop/raw/live/own_field | one | 0.00 / 0.00 / 0.00 | 0.00 / 0.00 / 0.00 | 0.00 / 0.00 / 0.00 | 0.00 / 0.00 / 0.00 | 717.69 / 1743.69 / 2640.96 / 2704.33 | 75 | 0 / 0 |
| post_loop/raw/live/own_field | two | 0.00 / 0.00 / 0.03 | 0.00 / 0.00 / 0.03 | 0.00 / 0.00 / 0.03 | 0.00 / 0.00 / 0.03 | 296.32 / 392.71 / 2113.32 / 2135.19 | 0 | 0 / 0 |
| post_loop/raw/live/own_field | three_or_more | 0.00 / 0.00 / 0.00 | 0.00 / 0.00 / 0.00 | 0.00 / 0.00 / 0.00 | 0.00 / 0.00 / 0.03 | 1.62 / 12.81 / 252.06 / 254.77 | 0 | 0 / 0 |
| post_loop/normalised/inert/own_field | one | 1.00 / 1.00 / 1.00 | 1.00 / 1.00 / 1.00 | 1.00 / 1.00 / 1.00 | 1.00 / 1.00 / 1.00 | inf / inf / inf / inf | 75 | 0 / 0 |
| post_loop/normalised/inert/own_field | two | 1.00 / 1.00 / 1.00 | 1.00 / 1.00 / 1.00 | 1.00 / 1.00 / 1.00 | 1.00 / 1.00 / 1.00 | inf / inf / inf / inf | 0 | 0 / 0 |
| post_loop/normalised/inert/own_field | three_or_more | 1.00 / 1.00 / 1.00 | 1.00 / 1.00 / 1.00 | 1.00 / 1.00 / 1.00 | 1.00 / 1.00 / 1.00 | inf / inf / inf / inf | 0 | 0 / 0 |
| post_loop/normalised/live/own_field | one | 0.00 / 0.00 / 0.00 | 0.00 / 0.00 / 0.00 | 0.00 / 0.00 / 0.00 | 0.00 / 0.00 / 0.00 | 720.65 / 1742.16 / 2675.67 / 2718.03 | 75 | 0 / 0 |
| post_loop/normalised/live/own_field | two | 0.00 / 0.00 / 0.00 | 0.00 / 0.00 / 0.00 | 0.00 / 0.00 / 0.00 | 0.00 / 0.00 / 0.00 | 632.29 / 1013.19 / 1475.35 / 1478.08 | 0 | 0 / 0 |
| post_loop/normalised/live/own_field | three_or_more | 0.00 / 0.00 / 0.00 | 0.00 / 0.00 / 0.00 | 0.00 / 0.00 / 0.00 | 0.00 / 0.00 / 0.00 | 27.39 / 70.47 / 151.16 / 154.77 | 0 | 0 / 0 |
| inside/raw/inert/edge | one | 1.00 / 1.00 / 1.00 | 1.00 / 1.00 / 1.00 | 1.00 / 1.00 / 1.00 | 1.00 / 1.00 / 1.00 | inf / inf / inf / inf | 75 | 0 / 0 |
| inside/raw/inert/edge | two | 0.00 / 0.00 / 0.00 | 0.00 / 0.00 / 0.00 | 0.00 / 0.00 / 0.00 | 1.00 / 1.00 / 1.00 | 7.11 / 17.89 / 9.8e+15 / 9.8e+15 | 0 | 0 / 0 |
| inside/raw/inert/edge | three_or_more | 0.00 / 0.00 / 0.00 | 0.00 / 0.00 / 0.00 | 0.00 / 0.00 / 0.00 | 1.00 / 1.00 / 1.00 | 1.57 / 5.42 / 1.3e+15 / 1.3e+15 | 0 | 0 / 0 |
| inside/raw/live/edge | one | 0.00 / 0.00 / 0.01 | 0.00 / 0.00 / 0.01 | 0.00 / 0.00 / 0.01 | 0.00 / 0.00 / 0.00 | 187.56 / 453.41 / 729.70 / 729.96 | 75 | 0 / 0 |
| inside/raw/live/edge | two | 0.00 / 0.00 / 0.00 | 0.00 / 0.00 / 0.00 | 0.00 / 0.00 / 0.00 | 0.00 / 0.00 / 0.17 | 7.14 / 15.30 / 570.48 / 573.70 | 0 | 0 / 0 |
| inside/raw/live/edge | three_or_more | 0.00 / 0.00 / 0.00 | 0.00 / 0.00 / 0.00 | 0.00 / 0.00 / 0.00 | 0.00 / 0.00 / 0.13 | 1.54 / 4.82 / 230.88 / 231.60 | 0 | 0 / 0 |
| inside/normalised/inert/edge | one | 1.00 / 1.00 / 1.00 | 1.00 / 1.00 / 1.00 | 1.00 / 1.00 / 1.00 | 1.00 / 1.00 / 1.00 | inf / inf / inf / inf | 75 | 0 / 0 |
| inside/normalised/inert/edge | two | 1.00 / 1.00 / 1.00 | 1.00 / 1.00 / 1.00 | 1.00 / 1.00 / 1.00 | 1.00 / 1.00 / 1.00 | inf / inf / inf / inf | 0 | 0 / 0 |
| inside/normalised/inert/edge | three_or_more | 1.00 / 1.00 / 1.00 | 1.00 / 1.00 / 1.00 | 1.00 / 1.00 / 1.00 | 1.00 / 1.00 / 1.00 | inf / inf / inf / inf | 0 | 0 / 0 |
| inside/normalised/live/edge | one | 0.00 / 0.00 / 0.03 | 0.00 / 0.00 / 0.03 | 0.00 / 0.00 / 0.03 | 0.00 / 0.00 / 0.00 | 167.14 / 466.01 / 735.62 / 735.79 | 75 | 0 / 0 |
| inside/normalised/live/edge | two | 0.00 / 0.00 / 0.00 | 0.00 / 0.00 / 0.00 | 0.00 / 0.00 / 0.00 | 0.00 / 0.00 / 0.00 | 63.52 / 346.88 / 437.32 / 437.75 | 0 | 0 / 0 |
| inside/normalised/live/edge | three_or_more | 0.00 / 0.00 / 0.00 | 0.00 / 0.00 / 0.00 | 0.00 / 0.00 / 0.00 | 0.00 / 0.00 / 0.00 | 26.15 / 64.51 / 113.24 / 113.43 | 0 | 0 / 0 |
| inside/raw/inert/node | one | 1.00 / 1.00 / 1.00 | 1.00 / 1.00 / 1.00 | 1.00 / 1.00 / 1.00 | 1.00 / 1.00 / 1.00 | inf / inf / inf / inf | 75 | 0 / 0 |
| inside/raw/inert/node | two | 0.00 / 0.00 / 0.00 | 0.00 / 0.00 / 0.00 | 0.00 / 0.00 / 0.00 | 1.00 / 1.00 / 1.00 | 7.43 / 19.43 / 6.8e+15 / 6.8e+15 | 0 | 0 / 0 |
| inside/raw/inert/node | three_or_more | 0.00 / 0.00 / 0.00 | 0.00 / 0.00 / 0.00 | 0.00 / 0.00 / 0.00 | 1.00 / 1.00 / 1.00 | 1.58 / 5.48 / 1.7e+15 / 1.7e+15 | 0 | 0 / 0 |
| inside/raw/live/node | one | 0.00 / 0.00 / 0.00 | 0.00 / 0.00 / 0.00 | 0.00 / 0.00 / 0.00 | 0.00 / 0.00 / 0.00 | 124.04 / 254.29 / 272.72 / 272.83 | 75 | 0 / 0 |
| inside/raw/live/node | two | 0.00 / 0.00 / 0.00 | 0.00 / 0.00 / 0.00 | 0.00 / 0.00 / 0.00 | 0.00 / 0.00 / 0.00 | 7.49 / 17.26 / 359.24 / 362.87 | 0 | 0 / 0 |
| inside/raw/live/node | three_or_more | 0.00 / 0.00 / 0.00 | 0.00 / 0.00 / 0.00 | 0.00 / 0.00 / 0.00 | 0.00 / 0.00 / 0.10 | 1.54 / 4.78 / 81.92 / 83.10 | 0 | 0 / 0 |
| inside/normalised/inert/node | one | 1.00 / 1.00 / 1.00 | 1.00 / 1.00 / 1.00 | 1.00 / 1.00 / 1.00 | 1.00 / 1.00 / 1.00 | inf / inf / inf / inf | 75 | 0 / 0 |
| inside/normalised/inert/node | two | 1.00 / 1.00 / 1.00 | 1.00 / 1.00 / 1.00 | 1.00 / 1.00 / 1.00 | 1.00 / 1.00 / 1.00 | inf / inf / inf / inf | 0 | 0 / 0 |
| inside/normalised/inert/node | three_or_more | 1.00 / 1.00 / 1.00 | 1.00 / 1.00 / 1.00 | 1.00 / 1.00 / 1.00 | 1.00 / 1.00 / 1.00 | inf / inf / inf / inf | 0 | 0 / 0 |
| inside/normalised/live/node | one | 0.00 / 0.00 / 0.00 | 0.00 / 0.00 / 0.00 | 0.00 / 0.00 / 0.00 | 0.00 / 0.00 / 0.00 | 112.02 / 182.13 / 206.50 / 213.84 | 75 | 0 / 0 |
| inside/normalised/live/node | two | 0.00 / 0.00 / 0.00 | 0.00 / 0.00 / 0.00 | 0.00 / 0.00 / 0.00 | 0.00 / 0.00 / 0.00 | 58.99 / 186.28 / 245.96 / 250.10 | 0 | 0 / 0 |
| inside/normalised/live/node | three_or_more | 0.00 / 0.00 / 0.00 | 0.00 / 0.00 / 0.00 | 0.00 / 0.00 / 0.00 | 0.00 / 0.00 / 0.00 | 26.12 / 50.49 / 72.95 / 74.22 | 0 | 0 / 0 |

Control 2, planted head, seed c = r_p +1, s = 1.5 (means over world seeds [0, 1, 2])

| arm | group | proteins | median norm dP/dc | median norm dP/ds | rank 0 | rank 1 | rank 2 | median sigma2/sigma1 | mirror-blind | median largest mirror change | rank <= 1 or mirror-blind | pair inside gate span: reactions / reactions and protein | median perturbations moved (> 1e-6 / > 1e-4) | unsettled perturbations left out (largest over seeds) | seconds |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| post_loop/raw/inert/own_field | one | 25.0 | 0.005 | 0.003 | 0.00 | 1.00 | 0.00 | 2.1e-16 | 1.00 | 0.000 | 1.00 | 1.00 / 1.00 | 117.0 / 14.3 | 0 | 87.3 |
| post_loop/raw/inert/own_field | two | 12.0 | 0.036 | 0.007 | 0.00 | 0.00 | 1.00 | 0.012 | 0.00 | 3.8e-04 | 0.00 | 1.00 / 1.00 | 155.7 / 36.5 | 0 | 87.3 |
| post_loop/raw/inert/own_field | three_or_more | 10.0 | 0.309 | 0.162 | 0.00 | 0.00 | 1.00 | 0.050 | 0.00 | 0.017 | 0.00 | 1.00 / 1.00 | 212.0 / 98.8 | 0 | 87.3 |
| post_loop/raw/live/own_field | one | 25.0 | 0.005 | 0.003 | 0.00 | 0.00 | 1.00 | 0.020 | 0.00 | 3.8e-04 | 0.00 | 0.00 / 0.00 | 116.0 / 13.7 | 0 | 104.6 |
| post_loop/raw/live/own_field | two | 12.0 | 0.036 | 0.007 | 0.00 | 0.00 | 1.00 | 0.051 | 0.00 | 8.3e-04 | 0.00 | 0.00 / 0.00 | 154.5 / 36.5 | 0 | 104.6 |
| post_loop/raw/live/own_field | three_or_more | 10.0 | 0.299 | 0.170 | 0.00 | 0.00 | 1.00 | 0.083 | 0.00 | 0.027 | 0.00 | 0.00 / 0.00 | 212.5 / 98.8 | 0 | 104.6 |
| post_loop/normalised/inert/own_field | one | 25.0 | 0.000 | 0.000 | 1.00 | 0.00 | 0.00 | 0.000 | 1.00 | 0.000 | 1.00 | 1.00 / 1.00 | 0.0 / 0.0 | 0 | 72.4 |
| post_loop/normalised/inert/own_field | two | 12.0 | 0.000 | 0.000 | 1.00 | 0.00 | 0.00 | 0.000 | 1.00 | 0.000 | 1.00 | 1.00 / 1.00 | 0.0 / 0.0 | 0 | 72.4 |
| post_loop/normalised/inert/own_field | three_or_more | 10.0 | 0.000 | 0.000 | 1.00 | 0.00 | 0.00 | 0.000 | 1.00 | 0.000 | 1.00 | 1.00 / 1.00 | 0.0 / 0.0 | 0 | 72.4 |
| post_loop/normalised/live/own_field | one | 25.0 | 0.001 | 0.001 | 0.00 | 0.00 | 1.00 | 0.080 | 0.00 | 5.9e-04 | 0.00 | 0.00 / 0.00 | 33.0 / 1.3 | 0 | 123.0 |
| post_loop/normalised/live/own_field | two | 12.0 | 0.004 | 0.003 | 0.00 | 0.00 | 1.00 | 0.122 | 0.00 | 0.001 | 0.00 | 0.00 / 0.00 | 66.8 / 9.7 | 0 | 123.0 |
| post_loop/normalised/live/own_field | three_or_more | 10.0 | 0.041 | 0.061 | 0.00 | 0.00 | 1.00 | 0.177 | 0.00 | 0.012 | 0.00 | 0.00 / 0.00 | 136.7 / 35.2 | 0 | 123.0 |
| inside/raw/inert/edge | one | 25.0 | 0.054 | 0.036 | 0.00 | 1.00 | 0.00 | 1.9e-16 | 1.00 | 0.000 | 1.00 | 0.00 / 1.00 | 9.7 / 9.7 | 0 | 86.6 |
| inside/raw/inert/edge | two | 12.0 | 0.062 | 0.044 | 0.00 | 0.00 | 1.00 | 0.158 | 0.00 | 0.003 | 0.00 | 0.00 / 1.00 | 10.7 / 10.7 | 0 | 86.6 |
| inside/raw/inert/edge | three_or_more | 10.0 | 0.315 | 0.205 | 0.00 | 0.00 | 1.00 | 0.185 | 0.00 | 0.034 | 0.00 | 0.00 / 1.00 | 11.0 / 11.0 | 0 | 86.6 |
| inside/raw/live/edge | one | 25.0 | 0.058 | 0.036 | 0.00 | 0.00 | 1.00 | 0.011 | 0.00 | 0.002 | 0.00 | 0.00 / 0.00 | 9.7 / 9.7 | 0 | 170.8 |
| inside/raw/live/edge | two | 12.0 | 0.062 | 0.043 | 0.00 | 0.00 | 1.00 | 0.162 | 0.00 | 0.005 | 0.00 | 0.00 / 0.00 | 10.7 / 10.7 | 0 | 170.8 |
| inside/raw/live/edge | three_or_more | 10.0 | 0.307 | 0.206 | 0.00 | 0.00 | 1.00 | 0.185 | 0.00 | 0.036 | 0.00 | 0.00 / 0.00 | 11.0 / 11.0 | 0 | 170.8 |
| inside/normalised/inert/edge | one | 25.0 | 0.000 | 0.000 | 1.00 | 0.00 | 0.00 | 0.000 | 1.00 | 0.000 | 1.00 | 1.00 / 1.00 | 0.0 / 0.0 | 0 | 128.9 |
| inside/normalised/inert/edge | two | 12.0 | 0.000 | 0.000 | 1.00 | 0.00 | 0.00 | 0.000 | 1.00 | 0.000 | 1.00 | 1.00 / 1.00 | 0.0 / 0.0 | 0 | 128.9 |
| inside/normalised/inert/edge | three_or_more | 10.0 | 0.000 | 0.000 | 1.00 | 0.00 | 0.00 | 0.000 | 1.00 | 0.000 | 1.00 | 1.00 / 1.00 | 0.0 / 0.0 | 0 | 128.9 |
| inside/normalised/live/edge | one | 25.0 | 0.002 | 0.003 | 0.00 | 0.01 | 0.99 | 0.005 | 0.00 | 0.003 | 0.01 | 0.00 / 0.01 | 9.3 / 4.3 | 19 | 160.1 |
| inside/normalised/live/edge | two | 12.0 | 0.006 | 0.010 | 0.00 | 0.00 | 1.00 | 0.142 | 0.00 | 0.002 | 0.00 | 0.00 / 0.00 | 10.2 / 6.8 | 19 | 160.1 |
| inside/normalised/live/edge | three_or_more | 10.0 | 0.024 | 0.029 | 0.00 | 0.00 | 1.00 | 0.154 | 0.00 | 0.006 | 0.00 | 0.00 / 0.00 | 10.5 / 8.8 | 19 | 160.1 |
| inside/raw/inert/node | one | 25.0 | 0.048 | 0.032 | 0.00 | 1.00 | 0.00 | 3.1e-16 | 1.00 | 0.000 | 1.00 | 1.00 / 1.00 | 137.7 / 42.3 | 0 | 103.8 |
| inside/raw/inert/node | two | 12.0 | 0.058 | 0.044 | 0.00 | 0.00 | 1.00 | 0.138 | 0.00 | 0.003 | 0.00 | 1.00 / 1.00 | 180.3 / 61.7 | 0 | 103.8 |
| inside/raw/inert/node | three_or_more | 10.0 | 0.306 | 0.194 | 0.00 | 0.00 | 1.00 | 0.174 | 0.00 | 0.033 | 0.00 | 1.00 / 1.00 | 216.8 / 105.7 | 0 | 103.8 |
| inside/raw/live/node | one | 25.0 | 0.052 | 0.033 | 0.00 | 0.00 | 1.00 | 0.012 | 0.00 | 0.003 | 0.00 | 0.00 / 0.00 | 136.7 / 42.3 | 0 | 67.5 |
| inside/raw/live/node | two | 12.0 | 0.058 | 0.044 | 0.00 | 0.00 | 1.00 | 0.150 | 0.00 | 0.005 | 0.00 | 0.00 / 0.00 | 179.5 / 62.5 | 0 | 67.5 |
| inside/raw/live/node | three_or_more | 10.0 | 0.304 | 0.199 | 0.00 | 0.00 | 1.00 | 0.177 | 0.00 | 0.035 | 0.00 | 0.00 / 0.00 | 217.2 / 105.7 | 0 | 67.5 |
| inside/normalised/inert/node | one | 25.0 | 0.000 | 0.000 | 1.00 | 0.00 | 0.00 | 0.000 | 1.00 | 0.000 | 1.00 | 1.00 / 1.00 | 0.0 / 0.0 | 0 | 27.7 |
| inside/normalised/inert/node | two | 12.0 | 0.000 | 0.000 | 1.00 | 0.00 | 0.00 | 0.000 | 1.00 | 0.000 | 1.00 | 1.00 / 1.00 | 0.0 / 0.0 | 0 | 27.7 |
| inside/normalised/inert/node | three_or_more | 10.0 | 0.000 | 0.000 | 1.00 | 0.00 | 0.00 | 0.000 | 1.00 | 0.000 | 1.00 | 1.00 / 1.00 | 0.0 / 0.0 | 0 | 27.7 |
| inside/normalised/live/node | one | 25.0 | 0.003 | 0.004 | 0.00 | 0.00 | 1.00 | 0.018 | 0.00 | 0.002 | 0.00 | 0.00 / 0.00 | 54.3 / 8.3 | 20 | 86.0 |
| inside/normalised/live/node | two | 12.0 | 0.007 | 0.010 | 0.00 | 0.00 | 1.00 | 0.134 | 0.00 | 0.002 | 0.00 | 0.00 / 0.00 | 96.7 / 17.3 | 20 | 86.0 |
| inside/normalised/live/node | three_or_more | 10.0 | 0.024 | 0.034 | 0.00 | 0.00 | 1.00 | 0.163 | 0.00 | 0.006 | 0.00 | 0.00 / 0.00 | 145.7 / 35.2 | 20 | 86.0 |

Control 2, planted head, seed c = r_p +1: readings at the tolerances 1e-07 / 0.0001 / 0.01, and the centre's standard error (means over world seeds [0, 1, 2])

| arm | group | rank <= 1 at 1e-07 / 0.0001 / 0.01 | rank <= 1 or mirror-blind at 1e-07 / 0.0001 / 0.01 | rank <= 1, mirror- or second-solution-blind at 1e-07 / 0.0001 / 0.01 | pair inside gate span (reactions and protein) at 1e-07 / 0.0001 / 0.01 | median standard error of c, pH (width fixed / width free / width and gates free / and the compartments' sensitivities free) | proteins with no mirror at this seed | second solutions inside the width bounds / of them output-blind |
|---|---|---|---|---|---|---|---|---|
| post_loop/raw/inert/own_field | one | 1.00 / 1.00 / 1.00 | 1.00 / 1.00 / 1.00 | 1.00 / 1.00 / 1.00 | 1.00 / 1.00 / 1.00 | 105.08 / 2.7e+17 / 1.2e+17 / 1.2e+17 | 0 | 0 / 0 |
| post_loop/raw/inert/own_field | two | 0.00 / 0.00 / 0.33 | 0.00 / 0.00 / 0.33 | 0.64 / 0.64 / 0.83 | 1.00 / 1.00 / 1.00 | 59.22 / 1165.41 / 8.3e+16 / 8.3e+16 | 0 | 23 / 23 |
| post_loop/raw/inert/own_field | three_or_more | 0.00 / 0.00 / 0.23 | 0.00 / 0.00 / 0.23 | 0.00 / 0.00 / 0.23 | 1.00 / 1.00 / 1.00 | 2.13 / 122.60 / 1.9e+15 / 1.9e+15 | 0 | 0 / 0 |
| post_loop/raw/live/own_field | one | 0.00 / 0.00 / 0.33 | 0.00 / 0.00 / 0.33 | 0.00 / 0.00 / 0.33 | 0.00 / 0.00 / 0.04 | 106.64 / 3005.65 / 1.1e+04 / 1.1e+04 | 0 | 0 / 0 |
| post_loop/raw/live/own_field | two | 0.00 / 0.00 / 0.06 | 0.00 / 0.00 / 0.06 | 0.00 / 0.00 / 0.06 | 0.00 / 0.00 / 0.00 | 58.97 / 763.96 / 2891.34 / 2934.98 | 0 | 23 / 0 |
| post_loop/raw/live/own_field | three_or_more | 0.00 / 0.00 / 0.03 | 0.00 / 0.00 / 0.03 | 0.00 / 0.00 / 0.03 | 0.00 / 0.00 / 0.03 | 2.09 / 12.46 / 166.74 / 170.67 | 0 | 0 / 0 |
| post_loop/normalised/inert/own_field | one | 1.00 / 1.00 / 1.00 | 1.00 / 1.00 / 1.00 | 1.00 / 1.00 / 1.00 | 1.00 / 1.00 / 1.00 | inf / inf / inf / inf | 0 | 0 / 0 |
| post_loop/normalised/inert/own_field | two | 1.00 / 1.00 / 1.00 | 1.00 / 1.00 / 1.00 | 1.00 / 1.00 / 1.00 | 1.00 / 1.00 / 1.00 | inf / inf / inf / inf | 0 | 23 / 23 |
| post_loop/normalised/inert/own_field | three_or_more | 1.00 / 1.00 / 1.00 | 1.00 / 1.00 / 1.00 | 1.00 / 1.00 / 1.00 | 1.00 / 1.00 / 1.00 | inf / inf / inf / inf | 0 | 0 / 0 |
| post_loop/normalised/live/own_field | one | 0.00 / 0.00 / 0.01 | 0.00 / 0.00 / 0.01 | 0.00 / 0.00 / 0.01 | 0.00 / 0.00 / 0.00 | 457.68 / 5602.86 / 7184.72 / 7317.78 | 0 | 0 / 0 |
| post_loop/normalised/live/own_field | two | 0.00 / 0.00 / 0.00 | 0.00 / 0.00 / 0.00 | 0.00 / 0.00 / 0.00 | 0.00 / 0.00 / 0.00 | 508.44 / 1139.08 / 1395.72 / 1405.70 | 0 | 23 / 0 |
| post_loop/normalised/live/own_field | three_or_more | 0.00 / 0.00 / 0.00 | 0.00 / 0.00 / 0.00 | 0.00 / 0.00 / 0.00 | 0.00 / 0.00 / 0.00 | 18.21 / 55.76 / 114.52 / 117.05 | 0 | 0 / 0 |
| inside/raw/inert/edge | one | 1.00 / 1.00 / 1.00 | 1.00 / 1.00 / 1.00 | 1.00 / 1.00 / 1.00 | 1.00 / 1.00 / 1.00 | 12.30 / 2.7e+16 / 1.3e+16 / 1.3e+16 | 0 | 0 / 0 |
| inside/raw/inert/edge | two | 0.00 / 0.00 / 0.08 | 0.00 / 0.00 / 0.08 | 0.64 / 0.64 / 0.72 | 1.00 / 1.00 / 1.00 | 10.25 / 37.42 / 9.5e+15 / 9.5e+15 | 0 | 23 / 23 |
| inside/raw/inert/edge | three_or_more | 0.00 / 0.00 / 0.03 | 0.00 / 0.00 / 0.03 | 0.00 / 0.00 / 0.03 | 1.00 / 1.00 / 1.00 | 1.84 / 7.49 / 2.1e+15 / 2.1e+15 | 0 | 0 / 0 |
| inside/raw/live/edge | one | 0.00 / 0.00 / 0.43 | 0.00 / 0.00 / 0.43 | 0.00 / 0.00 / 0.43 | 0.00 / 0.00 / 0.31 | 10.62 / 496.86 / 2095.29 / 2156.75 | 0 | 0 / 0 |
| inside/raw/live/edge | two | 0.00 / 0.00 / 0.03 | 0.00 / 0.00 / 0.03 | 0.00 / 0.00 / 0.03 | 0.00 / 0.00 / 0.11 | 10.29 / 33.72 / 1113.00 / 1113.69 | 0 | 23 / 0 |
| inside/raw/live/edge | three_or_more | 0.00 / 0.00 / 0.00 | 0.00 / 0.00 / 0.00 | 0.00 / 0.00 / 0.00 | 0.00 / 0.00 / 0.17 | 1.81 / 6.80 / 305.23 / 307.43 | 0 | 0 / 0 |
| inside/normalised/inert/edge | one | 1.00 / 1.00 / 1.00 | 1.00 / 1.00 / 1.00 | 1.00 / 1.00 / 1.00 | 1.00 / 1.00 / 1.00 | inf / inf / inf / inf | 0 | 0 / 0 |
| inside/normalised/inert/edge | two | 1.00 / 1.00 / 1.00 | 1.00 / 1.00 / 1.00 | 1.00 / 1.00 / 1.00 | 1.00 / 1.00 / 1.00 | inf / inf / inf / inf | 0 | 23 / 23 |
| inside/normalised/inert/edge | three_or_more | 1.00 / 1.00 / 1.00 | 1.00 / 1.00 / 1.00 | 1.00 / 1.00 / 1.00 | 1.00 / 1.00 / 1.00 | inf / inf / inf / inf | 0 | 0 / 0 |
| inside/normalised/live/edge | one | 0.01 / 0.04 / 0.61 | 0.01 / 0.04 / 0.61 | 0.01 / 0.04 / 0.61 | 0.01 / 0.03 / 0.04 | 247.58 / 4.4e+04 / 5.9e+04 / 5.9e+04 | 0 | 0 / 0 |
| inside/normalised/live/edge | two | 0.00 / 0.00 / 0.06 | 0.00 / 0.00 / 0.06 | 0.00 / 0.00 / 0.06 | 0.00 / 0.00 / 0.00 | 92.85 / 487.13 / 749.06 / 751.02 | 0 | 23 / 0 |
| inside/normalised/live/edge | three_or_more | 0.00 / 0.00 / 0.00 | 0.00 / 0.00 / 0.00 | 0.00 / 0.00 / 0.00 | 0.00 / 0.00 / 0.00 | 27.77 / 87.70 / 154.01 / 155.31 | 0 | 0 / 0 |
| inside/raw/inert/node | one | 1.00 / 1.00 / 1.00 | 1.00 / 1.00 / 1.00 | 1.00 / 1.00 / 1.00 | 1.00 / 1.00 / 1.00 | 14.33 / 2.3e+16 / 1.1e+16 / 1.1e+16 | 0 | 0 / 0 |
| inside/raw/inert/node | two | 0.00 / 0.00 / 0.08 | 0.00 / 0.00 / 0.08 | 0.64 / 0.64 / 0.72 | 1.00 / 1.00 / 1.00 | 11.51 / 45.04 / 6.0e+15 / 6.0e+15 | 0 | 23 / 23 |
| inside/raw/inert/node | three_or_more | 0.00 / 0.00 / 0.03 | 0.00 / 0.00 / 0.03 | 0.00 / 0.00 / 0.03 | 1.00 / 1.00 / 1.00 | 1.93 / 7.91 / 2.0e+15 / 2.0e+15 | 0 | 0 / 0 |
| inside/raw/live/node | one | 0.00 / 0.00 / 0.40 | 0.00 / 0.00 / 0.40 | 0.00 / 0.00 / 0.40 | 0.00 / 0.00 / 0.17 | 11.90 / 374.82 / 1091.70 / 1101.51 | 0 | 0 / 0 |
| inside/raw/live/node | two | 0.00 / 0.00 / 0.03 | 0.00 / 0.00 / 0.03 | 0.00 / 0.00 / 0.03 | 0.00 / 0.00 / 0.03 | 11.61 / 32.59 / 713.25 / 726.77 | 0 | 23 / 0 |
| inside/raw/live/node | three_or_more | 0.00 / 0.00 / 0.00 | 0.00 / 0.00 / 0.00 | 0.00 / 0.00 / 0.00 | 0.00 / 0.00 / 0.03 | 1.91 / 7.29 / 206.10 / 214.30 | 0 | 0 / 0 |
| inside/normalised/inert/node | one | 1.00 / 1.00 / 1.00 | 1.00 / 1.00 / 1.00 | 1.00 / 1.00 / 1.00 | 1.00 / 1.00 / 1.00 | inf / inf / inf / inf | 0 | 0 / 0 |
| inside/normalised/inert/node | two | 1.00 / 1.00 / 1.00 | 1.00 / 1.00 / 1.00 | 1.00 / 1.00 / 1.00 | 1.00 / 1.00 / 1.00 | inf / inf / inf / inf | 0 | 23 / 23 |
| inside/normalised/inert/node | three_or_more | 1.00 / 1.00 / 1.00 | 1.00 / 1.00 / 1.00 | 1.00 / 1.00 / 1.00 | 1.00 / 1.00 / 1.00 | inf / inf / inf / inf | 0 | 0 / 0 |
| inside/normalised/live/node | one | 0.00 / 0.00 / 0.19 | 0.00 / 0.00 / 0.19 | 0.00 / 0.00 / 0.19 | 0.00 / 0.00 / 0.00 | 169.40 / 5793.13 / 7286.57 / 7430.94 | 0 | 0 / 0 |
| inside/normalised/live/node | two | 0.00 / 0.00 / 0.03 | 0.00 / 0.00 / 0.03 | 0.00 / 0.00 / 0.03 | 0.00 / 0.00 / 0.00 | 83.45 / 519.50 / 622.68 / 633.79 | 0 | 23 / 0 |
| inside/normalised/live/node | three_or_more | 0.00 / 0.00 / 0.00 | 0.00 / 0.00 / 0.00 | 0.00 / 0.00 / 0.00 | 0.00 / 0.00 / 0.00 | 28.06 / 74.93 / 120.32 / 122.16 | 0 | 0 / 0 |

Control 2, planted head, seed c = r_p -1, s = 1.5 (means over world seeds [0, 1, 2])

| arm | group | proteins | median norm dP/dc | median norm dP/ds | rank 0 | rank 1 | rank 2 | median sigma2/sigma1 | mirror-blind | median largest mirror change | rank <= 1 or mirror-blind | pair inside gate span: reactions / reactions and protein | median perturbations moved (> 1e-6 / > 1e-4) | unsettled perturbations left out (largest over seeds) | seconds |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| post_loop/raw/inert/own_field | one | 25.0 | 0.005 | 0.003 | 0.00 | 1.00 | 0.00 | 2.0e-16 | 1.00 | 0.000 | 1.00 | 1.00 / 1.00 | 116.3 / 14.3 | 0 | 91.7 |
| post_loop/raw/inert/own_field | two | 12.0 | 0.069 | 0.086 | 0.00 | 0.00 | 1.00 | 0.015 | 0.00 | 5.1e-04 | 0.00 | 1.00 / 1.00 | 160.3 / 40.2 | 0 | 91.7 |
| post_loop/raw/inert/own_field | three_or_more | 10.0 | 0.335 | 0.334 | 0.00 | 0.00 | 1.00 | 0.097 | 0.00 | 0.023 | 0.00 | 1.00 / 1.00 | 214.8 / 118.3 | 0 | 91.7 |
| post_loop/raw/live/own_field | one | 25.0 | 0.005 | 0.003 | 0.00 | 0.00 | 1.00 | 0.024 | 0.00 | 3.8e-04 | 0.00 | 0.00 / 0.00 | 116.3 / 14.3 | 0 | 93.5 |
| post_loop/raw/live/own_field | two | 12.0 | 0.069 | 0.086 | 0.00 | 0.00 | 1.00 | 0.033 | 0.00 | 8.8e-04 | 0.00 | 0.00 / 0.00 | 160.8 / 40.0 | 0 | 93.5 |
| post_loop/raw/live/own_field | three_or_more | 10.0 | 0.349 | 0.339 | 0.00 | 0.00 | 1.00 | 0.102 | 0.00 | 0.032 | 0.00 | 0.00 / 0.00 | 214.3 / 118.2 | 0 | 93.5 |
| post_loop/normalised/inert/own_field | one | 25.0 | 0.000 | 0.000 | 1.00 | 0.00 | 0.00 | 0.000 | 1.00 | 0.000 | 1.00 | 1.00 / 1.00 | 0.0 / 0.0 | 0 | 80.6 |
| post_loop/normalised/inert/own_field | two | 12.0 | 0.000 | 0.000 | 1.00 | 0.00 | 0.00 | 0.000 | 1.00 | 0.000 | 1.00 | 1.00 / 1.00 | 0.0 / 0.0 | 0 | 80.6 |
| post_loop/normalised/inert/own_field | three_or_more | 10.0 | 0.000 | 0.000 | 1.00 | 0.00 | 0.00 | 0.000 | 1.00 | 0.000 | 1.00 | 1.00 / 1.00 | 0.0 / 0.0 | 0 | 80.6 |
| post_loop/normalised/live/own_field | one | 25.0 | 5.7e-04 | 8.4e-04 | 0.00 | 0.00 | 1.00 | 0.054 | 0.00 | 5.9e-04 | 0.00 | 0.00 / 0.00 | 33.0 / 1.3 | 0 | 108.1 |
| post_loop/normalised/live/own_field | two | 12.0 | 0.002 | 0.003 | 0.00 | 0.00 | 1.00 | 0.096 | 0.00 | 4.8e-04 | 0.00 | 0.00 / 0.00 | 66.7 / 8.3 | 0 | 108.1 |
| post_loop/normalised/live/own_field | three_or_more | 10.0 | 0.022 | 0.047 | 0.00 | 0.00 | 1.00 | 0.129 | 0.00 | 0.012 | 0.00 | 0.00 / 0.00 | 136.3 / 32.8 | 0 | 108.1 |
| inside/raw/inert/edge | one | 25.0 | 0.053 | 0.035 | 0.00 | 1.00 | 0.00 | 2.0e-16 | 1.00 | 0.000 | 1.00 | 0.00 / 1.00 | 9.7 / 9.7 | 0 | 105.7 |
| inside/raw/inert/edge | two | 12.0 | 0.106 | 0.118 | 0.00 | 0.00 | 1.00 | 0.126 | 0.00 | 0.004 | 0.00 | 0.00 / 1.00 | 10.7 / 10.7 | 0 | 105.7 |
| inside/raw/inert/edge | three_or_more | 10.0 | 0.370 | 0.360 | 0.00 | 0.00 | 1.00 | 0.138 | 0.00 | 0.043 | 0.00 | 0.00 / 1.00 | 11.0 / 11.0 | 0 | 105.7 |
| inside/raw/live/edge | one | 25.0 | 0.057 | 0.038 | 0.00 | 0.00 | 1.00 | 0.012 | 0.00 | 0.001 | 0.00 | 0.00 / 0.00 | 9.7 / 9.7 | 0 | 185.2 |
| inside/raw/live/edge | two | 12.0 | 0.105 | 0.117 | 0.00 | 0.00 | 1.00 | 0.126 | 0.00 | 0.004 | 0.00 | 0.00 / 0.00 | 10.7 / 10.7 | 0 | 185.2 |
| inside/raw/live/edge | three_or_more | 10.0 | 0.370 | 0.360 | 0.00 | 0.00 | 1.00 | 0.141 | 0.00 | 0.049 | 0.00 | 0.00 / 0.00 | 11.0 / 11.0 | 0 | 185.2 |
| inside/normalised/inert/edge | one | 25.0 | 0.000 | 0.000 | 1.00 | 0.00 | 0.00 | 0.000 | 1.00 | 0.000 | 1.00 | 1.00 / 1.00 | 0.0 / 0.0 | 0 | 96.3 |
| inside/normalised/inert/edge | two | 12.0 | 0.000 | 0.000 | 1.00 | 0.00 | 0.00 | 0.000 | 1.00 | 0.000 | 1.00 | 1.00 / 1.00 | 0.0 / 0.0 | 0 | 96.3 |
| inside/normalised/inert/edge | three_or_more | 10.0 | 0.000 | 0.000 | 1.00 | 0.00 | 0.00 | 0.000 | 1.00 | 0.000 | 1.00 | 1.00 / 1.00 | 0.0 / 0.0 | 0 | 96.3 |
| inside/normalised/live/edge | one | 25.0 | 0.004 | 0.005 | 0.00 | 0.00 | 1.00 | 0.008 | 0.00 | 0.003 | 0.00 | 0.00 / 0.00 | 9.7 / 6.3 | 1 | 183.1 |
| inside/normalised/live/edge | two | 12.0 | 0.007 | 0.007 | 0.00 | 0.00 | 1.00 | 0.080 | 0.00 | 0.003 | 0.00 | 0.00 / 0.00 | 10.7 / 7.3 | 1 | 183.1 |
| inside/normalised/live/edge | three_or_more | 10.0 | 0.028 | 0.054 | 0.00 | 0.00 | 1.00 | 0.129 | 0.00 | 0.015 | 0.00 | 0.00 / 0.00 | 11.0 / 9.0 | 1 | 183.1 |
| inside/raw/inert/node | one | 25.0 | 0.047 | 0.031 | 0.00 | 1.00 | 0.00 | 3.1e-16 | 1.00 | 0.000 | 1.00 | 1.00 / 1.00 | 131.7 / 41.3 | 0 | 88.0 |
| inside/raw/inert/node | two | 12.0 | 0.088 | 0.102 | 0.00 | 0.00 | 1.00 | 0.128 | 0.00 | 0.004 | 0.00 | 1.00 / 1.00 | 180.2 / 59.0 | 0 | 88.0 |
| inside/raw/inert/node | three_or_more | 10.0 | 0.366 | 0.360 | 0.00 | 0.00 | 1.00 | 0.178 | 0.00 | 0.042 | 0.00 | 1.00 / 1.00 | 217.0 / 116.7 | 0 | 88.0 |
| inside/raw/live/node | one | 25.0 | 0.052 | 0.035 | 0.00 | 0.00 | 1.00 | 0.014 | 0.00 | 0.001 | 0.00 | 0.00 / 0.00 | 132.0 / 41.0 | 0 | 77.5 |
| inside/raw/live/node | two | 12.0 | 0.087 | 0.102 | 0.00 | 0.00 | 1.00 | 0.129 | 0.00 | 0.005 | 0.00 | 0.00 / 0.00 | 179.2 / 58.7 | 0 | 77.5 |
| inside/raw/live/node | three_or_more | 10.0 | 0.380 | 0.361 | 0.00 | 0.00 | 1.00 | 0.178 | 0.00 | 0.048 | 0.00 | 0.00 / 0.00 | 216.5 / 118.0 | 0 | 77.5 |
| inside/normalised/inert/node | one | 25.0 | 0.000 | 0.000 | 1.00 | 0.00 | 0.00 | 0.000 | 1.00 | 0.000 | 1.00 | 1.00 / 1.00 | 0.0 / 0.0 | 0 | 23.2 |
| inside/normalised/inert/node | two | 12.0 | 0.000 | 0.000 | 1.00 | 0.00 | 0.00 | 0.000 | 1.00 | 0.000 | 1.00 | 1.00 / 1.00 | 0.0 / 0.0 | 0 | 23.2 |
| inside/normalised/inert/node | three_or_more | 10.0 | 0.000 | 0.000 | 1.00 | 0.00 | 0.00 | 0.000 | 1.00 | 0.000 | 1.00 | 1.00 / 1.00 | 0.0 / 0.0 | 0 | 23.2 |
| inside/normalised/live/node | one | 25.0 | 0.004 | 0.005 | 0.00 | 0.00 | 1.00 | 0.034 | 0.00 | 0.004 | 0.00 | 0.00 / 0.00 | 61.3 / 9.0 | 1 | 112.6 |
| inside/normalised/live/node | two | 12.0 | 0.008 | 0.012 | 0.00 | 0.00 | 1.00 | 0.099 | 0.00 | 0.003 | 0.00 | 0.00 / 0.00 | 105.5 / 19.3 | 1 | 112.6 |
| inside/normalised/live/node | three_or_more | 10.0 | 0.030 | 0.056 | 0.00 | 0.00 | 1.00 | 0.162 | 0.00 | 0.017 | 0.00 | 0.00 / 0.00 | 158.3 / 41.5 | 1 | 112.6 |

Control 2, planted head, seed c = r_p -1: readings at the tolerances 1e-07 / 0.0001 / 0.01, and the centre's standard error (means over world seeds [0, 1, 2])

| arm | group | rank <= 1 at 1e-07 / 0.0001 / 0.01 | rank <= 1 or mirror-blind at 1e-07 / 0.0001 / 0.01 | rank <= 1, mirror- or second-solution-blind at 1e-07 / 0.0001 / 0.01 | pair inside gate span (reactions and protein) at 1e-07 / 0.0001 / 0.01 | median standard error of c, pH (width fixed / width free / width and gates free / and the compartments' sensitivities free) | proteins with no mirror at this seed | second solutions inside the width bounds / of them output-blind |
|---|---|---|---|---|---|---|---|---|
| post_loop/raw/inert/own_field | one | 1.00 / 1.00 / 1.00 | 1.00 / 1.00 / 1.00 | 1.00 / 1.00 / 1.00 | 1.00 / 1.00 / 1.00 | 105.24 / 2.2e+17 / 1.3e+17 / 1.3e+17 | 0 | 0 / 0 |
| post_loop/raw/inert/own_field | two | 0.00 / 0.00 / 0.39 | 0.00 / 0.00 / 0.39 | 0.64 / 0.64 / 0.86 | 1.00 / 1.00 / 1.00 | 53.99 / 1107.86 / 7.3e+16 / 7.3e+16 | 0 | 23 / 23 |
| post_loop/raw/inert/own_field | three_or_more | 0.00 / 0.00 / 0.20 | 0.00 / 0.00 / 0.20 | 0.00 / 0.00 / 0.20 | 1.00 / 1.00 / 1.00 | 1.44 / 62.56 / 1.5e+15 / 1.5e+15 | 0 | 0 / 0 |
| post_loop/raw/live/own_field | one | 0.00 / 0.00 / 0.31 | 0.00 / 0.00 / 0.31 | 0.00 / 0.00 / 0.31 | 0.00 / 0.00 / 0.04 | 107.86 / 1386.30 / 3.8e+04 / 3.9e+04 | 0 | 0 / 0 |
| post_loop/raw/live/own_field | two | 0.00 / 0.00 / 0.17 | 0.00 / 0.00 / 0.17 | 0.00 / 0.00 / 0.17 | 0.00 / 0.00 / 0.08 | 53.92 / 725.78 / 4436.71 / 4443.99 | 0 | 23 / 0 |
| post_loop/raw/live/own_field | three_or_more | 0.00 / 0.00 / 0.07 | 0.00 / 0.00 / 0.07 | 0.00 / 0.00 / 0.07 | 0.00 / 0.00 / 0.10 | 1.37 / 29.66 / 494.49 / 496.62 | 0 | 0 / 0 |
| post_loop/normalised/inert/own_field | one | 1.00 / 1.00 / 1.00 | 1.00 / 1.00 / 1.00 | 1.00 / 1.00 / 1.00 | 1.00 / 1.00 / 1.00 | inf / inf / inf / inf | 0 | 0 / 0 |
| post_loop/normalised/inert/own_field | two | 1.00 / 1.00 / 1.00 | 1.00 / 1.00 / 1.00 | 1.00 / 1.00 / 1.00 | 1.00 / 1.00 / 1.00 | inf / inf / inf / inf | 0 | 23 / 23 |
| post_loop/normalised/inert/own_field | three_or_more | 1.00 / 1.00 / 1.00 | 1.00 / 1.00 / 1.00 | 1.00 / 1.00 / 1.00 | 1.00 / 1.00 / 1.00 | inf / inf / inf / inf | 0 | 0 / 0 |
| post_loop/normalised/live/own_field | one | 0.00 / 0.00 / 0.01 | 0.00 / 0.00 / 0.01 | 0.00 / 0.00 / 0.01 | 0.00 / 0.00 / 0.00 | 961.80 / 1.4e+04 / 2.5e+04 / 2.6e+04 | 0 | 0 / 0 |
| post_loop/normalised/live/own_field | two | 0.00 / 0.00 / 0.00 | 0.00 / 0.00 / 0.00 | 0.00 / 0.00 / 0.00 | 0.00 / 0.00 / 0.00 | 703.66 / 1756.59 / 2186.22 / 2191.42 | 0 | 23 / 0 |
| post_loop/normalised/live/own_field | three_or_more | 0.00 / 0.00 / 0.00 | 0.00 / 0.00 / 0.00 | 0.00 / 0.00 / 0.00 | 0.00 / 0.00 / 0.00 | 34.55 / 187.16 / 275.68 / 286.04 | 0 | 0 / 0 |
| inside/raw/inert/edge | one | 1.00 / 1.00 / 1.00 | 1.00 / 1.00 / 1.00 | 1.00 / 1.00 / 1.00 | 1.00 / 1.00 / 1.00 | 12.37 / 3.0e+16 / 1.3e+16 / 1.3e+16 | 0 | 0 / 0 |
| inside/raw/inert/edge | two | 0.00 / 0.00 / 0.06 | 0.00 / 0.00 / 0.06 | 0.64 / 0.64 / 0.67 | 1.00 / 1.00 / 1.00 | 11.74 / 36.66 / 9.7e+15 / 9.7e+15 | 0 | 23 / 23 |
| inside/raw/inert/edge | three_or_more | 0.00 / 0.00 / 0.03 | 0.00 / 0.00 / 0.03 | 0.00 / 0.00 / 0.03 | 1.00 / 1.00 / 1.00 | 1.32 / 4.78 / 1.1e+15 / 1.1e+15 | 0 | 0 / 0 |
| inside/raw/live/edge | one | 0.00 / 0.00 / 0.39 | 0.00 / 0.00 / 0.39 | 0.00 / 0.00 / 0.39 | 0.00 / 0.00 / 0.32 | 10.84 / 545.21 / 2273.26 / 2277.96 | 0 | 0 / 0 |
| inside/raw/live/edge | two | 0.00 / 0.00 / 0.03 | 0.00 / 0.00 / 0.03 | 0.00 / 0.00 / 0.03 | 0.00 / 0.00 / 0.19 | 11.81 / 29.50 / 1279.41 / 1284.21 | 0 | 23 / 0 |
| inside/raw/live/edge | three_or_more | 0.00 / 0.00 / 0.00 | 0.00 / 0.00 / 0.00 | 0.00 / 0.00 / 0.00 | 0.00 / 0.00 / 0.30 | 1.32 / 5.04 / 370.83 / 376.35 | 0 | 0 / 0 |
| inside/normalised/inert/edge | one | 1.00 / 1.00 / 1.00 | 1.00 / 1.00 / 1.00 | 1.00 / 1.00 / 1.00 | 1.00 / 1.00 / 1.00 | inf / inf / inf / inf | 0 | 0 / 0 |
| inside/normalised/inert/edge | two | 1.00 / 1.00 / 1.00 | 1.00 / 1.00 / 1.00 | 1.00 / 1.00 / 1.00 | 1.00 / 1.00 / 1.00 | inf / inf / inf / inf | 0 | 23 / 23 |
| inside/normalised/inert/edge | three_or_more | 1.00 / 1.00 / 1.00 | 1.00 / 1.00 / 1.00 | 1.00 / 1.00 / 1.00 | 1.00 / 1.00 / 1.00 | inf / inf / inf / inf | 0 | 0 / 0 |
| inside/normalised/live/edge | one | 0.00 / 0.00 / 0.51 | 0.00 / 0.00 / 0.51 | 0.00 / 0.00 / 0.51 | 0.00 / 0.00 / 0.00 | 133.93 / 1.3e+04 / 1.7e+04 / 1.7e+04 | 0 | 0 / 0 |
| inside/normalised/live/edge | two | 0.00 / 0.00 / 0.03 | 0.00 / 0.00 / 0.03 | 0.00 / 0.00 / 0.03 | 0.00 / 0.00 / 0.00 | 71.12 / 686.30 / 903.69 / 904.70 | 0 | 23 / 0 |
| inside/normalised/live/edge | three_or_more | 0.00 / 0.00 / 0.03 | 0.00 / 0.00 / 0.03 | 0.00 / 0.00 / 0.03 | 0.00 / 0.00 / 0.00 | 24.38 / 123.65 / 209.11 / 209.61 | 0 | 0 / 0 |
| inside/raw/inert/node | one | 1.00 / 1.00 / 1.00 | 1.00 / 1.00 / 1.00 | 1.00 / 1.00 / 1.00 | 1.00 / 1.00 / 1.00 | 14.37 / 2.3e+16 / 1.1e+16 / 1.1e+16 | 0 | 0 / 0 |
| inside/raw/inert/node | two | 0.00 / 0.00 / 0.06 | 0.00 / 0.00 / 0.06 | 0.64 / 0.64 / 0.67 | 1.00 / 1.00 / 1.00 | 14.74 / 39.31 / 8.2e+15 / 8.2e+15 | 0 | 23 / 23 |
| inside/raw/inert/node | three_or_more | 0.00 / 0.00 / 0.03 | 0.00 / 0.00 / 0.03 | 0.00 / 0.00 / 0.03 | 1.00 / 1.00 / 1.00 | 1.31 / 4.85 / 1.2e+15 / 1.2e+15 | 0 | 0 / 0 |
| inside/raw/live/node | one | 0.00 / 0.00 / 0.37 | 0.00 / 0.00 / 0.37 | 0.00 / 0.00 / 0.37 | 0.00 / 0.00 / 0.23 | 11.64 / 351.64 / 2966.04 / 3072.70 | 0 | 0 / 0 |
| inside/raw/live/node | two | 0.00 / 0.00 / 0.03 | 0.00 / 0.00 / 0.03 | 0.00 / 0.00 / 0.03 | 0.00 / 0.00 / 0.19 | 14.84 / 30.11 / 1226.58 / 1241.83 | 0 | 23 / 0 |
| inside/raw/live/node | three_or_more | 0.00 / 0.00 / 0.00 | 0.00 / 0.00 / 0.00 | 0.00 / 0.00 / 0.00 | 0.00 / 0.00 / 0.27 | 1.28 / 4.95 / 348.49 / 357.14 | 0 | 0 / 0 |
| inside/normalised/inert/node | one | 1.00 / 1.00 / 1.00 | 1.00 / 1.00 / 1.00 | 1.00 / 1.00 / 1.00 | 1.00 / 1.00 / 1.00 | inf / inf / inf / inf | 0 | 0 / 0 |
| inside/normalised/inert/node | two | 1.00 / 1.00 / 1.00 | 1.00 / 1.00 / 1.00 | 1.00 / 1.00 / 1.00 | 1.00 / 1.00 / 1.00 | inf / inf / inf / inf | 0 | 23 / 23 |
| inside/normalised/inert/node | three_or_more | 1.00 / 1.00 / 1.00 | 1.00 / 1.00 / 1.00 | 1.00 / 1.00 / 1.00 | 1.00 / 1.00 / 1.00 | inf / inf / inf / inf | 0 | 0 / 0 |
| inside/normalised/live/node | one | 0.00 / 0.00 / 0.07 | 0.00 / 0.00 / 0.07 | 0.00 / 0.00 / 0.07 | 0.00 / 0.00 / 0.00 | 126.29 / 2198.87 / 2660.69 / 2731.36 | 0 | 0 / 0 |
| inside/normalised/live/node | two | 0.00 / 0.00 / 0.00 | 0.00 / 0.00 / 0.00 | 0.00 / 0.00 / 0.00 | 0.00 / 0.00 / 0.00 | 61.64 / 401.66 / 501.17 / 515.43 | 0 | 23 / 0 |
| inside/normalised/live/node | three_or_more | 0.00 / 0.00 / 0.03 | 0.00 / 0.00 / 0.03 | 0.00 / 0.00 / 0.03 | 0.00 / 0.00 / 0.00 | 23.00 / 95.71 / 121.54 / 123.76 | 0 | 0 / 0 |
