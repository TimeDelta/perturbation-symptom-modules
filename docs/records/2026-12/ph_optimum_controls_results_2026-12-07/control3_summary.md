<!-- /tmp/claude-0/-home-user-perturbation-symptom-modules/bb4ac276-3385-5b5c-bac0-09d70d6ba1f5/scratchpad/ph_controls_1207/control3.json: code 81543e45, run 2026-12-07 16:11:43 UTC -->

Control 3, world A, bernoulli labels, head gate fixed (means over world seeds [0, 1, 2])

| arm | group | side-of-rest accuracy | median abs offset planted | median abs offset fitted | centre offset correlation | median abs width error | median abs slope error | slope correlation | median abs discount error | held-out loss: fitted | planted | centres set to rest (M4) | largest unconverged | non-finite fits | seconds |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| post_loop/raw/inert/own_field | one | 0.56 | 0.865 | 1.010 | 0.11 | 0.501 | 2.206 | 0.01 | 0.335 | 0.6318 | 0.6298 | 0.6305 | 0 | 0 of 3 | 4.7 |
| post_loop/raw/inert/own_field | two | 0.68 | 1.034 | 1.212 | -0.05 | 0.685 | 2.292 | 0.10 | 0.428 | 0.6318 | 0.6298 | 0.6305 | 0 | 0 of 3 | 4.7 |
| post_loop/raw/inert/own_field | three_or_more | 0.79 | 1.054 | 1.134 | 0.29 | 0.430 | 1.460 | 0.50 | 0.220 | 0.6318 | 0.6298 | 0.6305 | 0 | 0 of 3 | 4.7 |
| post_loop/raw/live/own_field | one | 0.49 | 0.865 | 1.116 | 0.08 | 0.886 | 2.704 | -0.03 | 0.355 | 0.6318 | 0.6314 | 0.6327 | 0 | 0 of 3 | 7.2 |
| post_loop/raw/live/own_field | two | 0.72 | 1.034 | 1.233 | 0.15 | 0.659 | 2.619 | 0.25 | 0.359 | 0.6318 | 0.6314 | 0.6327 | 0 | 0 of 3 | 7.2 |
| post_loop/raw/live/own_field | three_or_more | 0.77 | 1.054 | 1.105 | 0.28 | 0.527 | 1.609 | 0.47 | 0.236 | 0.6318 | 0.6314 | 0.6327 | 0 | 0 of 3 | 7.2 |
| post_loop/normalised/inert/own_field | one | 0.45 | 0.865 | 0.050 | -0.05 | 0.519 | 0.603 | -0.10 | 0.230 | 0.6172 | 0.6174 | 0.6172 | 0 | 0 of 3 | 6.9 |
| post_loop/normalised/inert/own_field | two | 0.71 | 1.034 | 0.717 | 0.24 | 0.363 | 0.889 | 0.60 | 0.335 | 0.6172 | 0.6174 | 0.6172 | 0 | 0 of 3 | 6.9 |
| post_loop/normalised/inert/own_field | three_or_more | 0.76 | 1.054 | 0.719 | 0.32 | 0.297 | 0.771 | 0.65 | 0.327 | 0.6172 | 0.6174 | 0.6172 | 0 | 0 of 3 | 6.9 |
| post_loop/normalised/live/own_field | one | 0.55 | 0.865 | 2.671 | 0.15 | 0.992 | 9.398 | 0.07 | 0.689 | 0.6399 | 0.6181 | 0.6211 | 0 | 0 of 3 | 8.0 |
| post_loop/normalised/live/own_field | two | 0.53 | 1.034 | 3.823 | -0.04 | 0.738 | 9.493 | 0.13 | 0.528 | 0.6399 | 0.6181 | 0.6211 | 0 | 0 of 3 | 8.0 |
| post_loop/normalised/live/own_field | three_or_more | 0.52 | 1.054 | 2.559 | -0.15 | 0.713 | 5.822 | 0.09 | 0.510 | 0.6399 | 0.6181 | 0.6211 | 0 | 0 of 3 | 8.0 |
| inside/raw/inert/edge | one | 0.49 | 0.865 | 0.730 | -0.03 | 0.661 | 1.644 | -0.07 | 0.388 | 0.6318 | 0.6314 | 0.6331 | 0 | 0 of 3 | 10.1 |
| inside/raw/inert/edge | two | 0.64 | 1.034 | 0.977 | 0.03 | 0.766 | 1.494 | 0.24 | 0.350 | 0.6318 | 0.6314 | 0.6331 | 0 | 0 of 3 | 10.1 |
| inside/raw/inert/edge | three_or_more | 0.72 | 1.054 | 1.033 | 0.29 | 0.486 | 1.899 | 0.47 | 0.270 | 0.6318 | 0.6314 | 0.6331 | 0 | 0 of 3 | 10.1 |
| inside/raw/live/edge | one | 0.48 | 0.865 | 0.772 | -0.02 | 0.953 | 1.959 | 0.04 | 0.383 | 0.6324 | 0.6321 | 0.6335 | 8 | 0 of 3 | 375.8 |
| inside/raw/live/edge | two | 0.74 | 1.034 | 0.954 | 0.08 | 0.783 | 1.785 | 0.25 | 0.354 | 0.6324 | 0.6321 | 0.6335 | 8 | 0 of 3 | 375.8 |
| inside/raw/live/edge | three_or_more | 0.73 | 1.054 | 1.068 | 0.34 | 0.574 | 1.878 | 0.47 | 0.244 | 0.6324 | 0.6321 | 0.6335 | 8 | 0 of 3 | 375.8 |
| inside/normalised/inert/edge | one | 0.45 | 0.865 | 0.050 | -0.05 | 0.519 | 0.603 | -0.10 | 0.230 | 0.6172 | 0.6174 | 0.6172 | 0 | 0 of 3 | 11.9 |
| inside/normalised/inert/edge | two | 0.71 | 1.034 | 0.717 | 0.24 | 0.363 | 0.889 | 0.60 | 0.335 | 0.6172 | 0.6174 | 0.6172 | 0 | 0 of 3 | 11.9 |
| inside/normalised/inert/edge | three_or_more | 0.76 | 1.054 | 0.719 | 0.32 | 0.297 | 0.771 | 0.65 | 0.327 | 0.6172 | 0.6174 | 0.6172 | 0 | 0 of 3 | 11.9 |
| inside/normalised/live/edge | one | 0.49 | 0.865 | 2.781 | -0.04 | 0.993 | 7.565 | -0.09 | 0.629 | 0.6424 | 0.6177 | 0.6198 | 44 | 0 of 3 | 581.3 |
| inside/normalised/live/edge | two | 0.56 | 1.034 | 3.657 | -0.04 | 0.756 | 9.275 | 0.01 | 0.540 | 0.6424 | 0.6177 | 0.6198 | 44 | 0 of 3 | 581.3 |
| inside/normalised/live/edge | three_or_more | 0.54 | 1.054 | 3.448 | 0.02 | 0.743 | 9.286 | 0.05 | 0.520 | 0.6424 | 0.6177 | 0.6198 | 44 | 0 of 3 | 581.3 |
| inside/raw/inert/node | one | 0.52 | 0.865 | 0.997 | -0.09 | 0.737 | 2.885 | -0.10 | 0.445 | 0.6322 | 0.6315 | 0.6328 | 0 | 0 of 3 | 8.0 |
| inside/raw/inert/node | two | 0.65 | 1.034 | 0.931 | 0.22 | 0.712 | 1.437 | 0.40 | 0.407 | 0.6322 | 0.6315 | 0.6328 | 0 | 0 of 3 | 8.0 |
| inside/raw/inert/node | three_or_more | 0.72 | 1.054 | 1.128 | 0.33 | 0.481 | 1.956 | 0.46 | 0.244 | 0.6322 | 0.6315 | 0.6328 | 0 | 0 of 3 | 8.0 |
| inside/raw/live/node | one | 0.47 | 0.865 | 0.859 | 0.06 | 0.900 | 2.473 | 0.12 | 0.440 | 0.6334 | 0.6322 | 0.6327 | 5 | 0 of 3 | 381.5 |
| inside/raw/live/node | two | 0.74 | 1.034 | 0.889 | 0.22 | 0.683 | 1.635 | 0.41 | 0.362 | 0.6334 | 0.6322 | 0.6327 | 5 | 0 of 3 | 381.5 |
| inside/raw/live/node | three_or_more | 0.72 | 1.054 | 1.095 | 0.34 | 0.544 | 1.859 | 0.46 | 0.249 | 0.6334 | 0.6322 | 0.6327 | 5 | 0 of 3 | 381.5 |
| inside/normalised/inert/node | one | 0.45 | 0.865 | 0.050 | -0.05 | 0.519 | 0.603 | -0.10 | 0.230 | 0.6172 | 0.6174 | 0.6172 | 0 | 0 of 3 | 6.2 |
| inside/normalised/inert/node | two | 0.71 | 1.034 | 0.717 | 0.24 | 0.363 | 0.889 | 0.60 | 0.335 | 0.6172 | 0.6174 | 0.6172 | 0 | 0 of 3 | 6.2 |
| inside/normalised/inert/node | three_or_more | 0.76 | 1.054 | 0.719 | 0.32 | 0.297 | 0.771 | 0.65 | 0.327 | 0.6172 | 0.6174 | 0.6172 | 0 | 0 of 3 | 6.2 |
| inside/normalised/live/node | one | - | 0.865 | nan | nan | nan | nan | nan | nan | nan | 0.6194 | nan | 176 | 3 of 3 | 757.1 |
| inside/normalised/live/node | two | - | 1.034 | nan | nan | nan | nan | nan | nan | nan | 0.6194 | nan | 176 | 3 of 3 | 757.1 |
| inside/normalised/live/node | three_or_more | - | 1.054 | nan | nan | nan | nan | nan | nan | nan | 0.6194 | nan | 176 | 3 of 3 | 757.1 |

Control 3, world A, bernoulli labels, head gate free (means over world seeds [0, 1, 2])

| arm | group | side-of-rest accuracy | median abs offset planted | median abs offset fitted | centre offset correlation | median abs width error | median abs slope error | slope correlation | median abs discount error | held-out loss: fitted | planted | centres set to rest (M4) | largest unconverged | non-finite fits | seconds |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| post_loop/raw/inert/own_field | one | 0.57 | 0.865 | 0.580 | 0.05 | 0.575 | 1.833 | -0.05 | 0.334 | 0.7019 | 0.6298 | 0.6979 | 0 | 0 of 3 | 5.5 |
| post_loop/raw/inert/own_field | two | 0.62 | 1.034 | 0.736 | 0.05 | 0.679 | 1.100 | 0.21 | 0.390 | 0.7019 | 0.6298 | 0.6979 | 0 | 0 of 3 | 5.5 |
| post_loop/raw/inert/own_field | three_or_more | 0.79 | 1.054 | 0.963 | 0.41 | 0.494 | 1.000 | 0.59 | 0.264 | 0.7019 | 0.6298 | 0.6979 | 0 | 0 of 3 | 5.5 |
| post_loop/raw/live/own_field | one | 0.52 | 0.865 | 1.053 | -0.06 | 0.923 | 2.914 | -0.03 | 0.475 | 0.7015 | 0.6314 | 0.7096 | 0 | 0 of 3 | 7.7 |
| post_loop/raw/live/own_field | two | 0.65 | 1.034 | 0.947 | 0.28 | 0.522 | 1.340 | 0.38 | 0.337 | 0.7015 | 0.6314 | 0.7096 | 0 | 0 of 3 | 7.7 |
| post_loop/raw/live/own_field | three_or_more | 0.79 | 1.054 | 0.930 | 0.42 | 0.628 | 1.208 | 0.51 | 0.213 | 0.7015 | 0.6314 | 0.7096 | 0 | 0 of 3 | 7.7 |
| post_loop/normalised/inert/own_field | one | 0.45 | 0.865 | 0.050 | -0.05 | 0.519 | 0.603 | -0.10 | 0.230 | 0.7148 | 0.6174 | 0.7148 | 0 | 0 of 3 | 7.8 |
| post_loop/normalised/inert/own_field | two | 0.71 | 1.034 | 0.717 | 0.24 | 0.363 | 0.889 | 0.60 | 0.335 | 0.7148 | 0.6174 | 0.7148 | 0 | 0 of 3 | 7.8 |
| post_loop/normalised/inert/own_field | three_or_more | 0.76 | 1.054 | 0.719 | 0.32 | 0.297 | 0.771 | 0.65 | 0.327 | 0.7148 | 0.6174 | 0.7148 | 0 | 0 of 3 | 7.8 |
| post_loop/normalised/live/own_field | one | 0.55 | 0.865 | 2.618 | 0.05 | 0.965 | 8.131 | 0.06 | 0.720 | 0.7638 | 0.6181 | 0.7303 | 0 | 0 of 3 | 7.3 |
| post_loop/normalised/live/own_field | two | 0.50 | 1.034 | 3.438 | -0.14 | 0.795 | 8.838 | 0.03 | 0.646 | 0.7638 | 0.6181 | 0.7303 | 0 | 0 of 3 | 7.3 |
| post_loop/normalised/live/own_field | three_or_more | 0.53 | 1.054 | 2.521 | -0.04 | 0.734 | 5.923 | 0.20 | 0.527 | 0.7638 | 0.6181 | 0.7303 | 0 | 0 of 3 | 7.3 |
| inside/raw/inert/edge | one | 0.51 | 0.865 | 5.5e-05 | 0.13 | 0.458 | 0.770 | 0.05 | 0.292 | 0.7036 | 0.6314 | 0.7137 | 0 | 0 of 3 | 9.6 |
| inside/raw/inert/edge | two | 0.62 | 1.034 | 0.612 | -0.09 | 0.541 | 1.302 | 0.21 | 0.406 | 0.7036 | 0.6314 | 0.7137 | 0 | 0 of 3 | 9.6 |
| inside/raw/inert/edge | three_or_more | 0.74 | 1.054 | 0.977 | 0.16 | 0.656 | 1.359 | 0.38 | 0.378 | 0.7036 | 0.6314 | 0.7137 | 0 | 0 of 3 | 9.6 |
| inside/raw/live/edge | one | 0.44 | 0.865 | 0.435 | 0.12 | 0.778 | 1.548 | 0.22 | 0.284 | 0.7071 | 0.6321 | 0.7221 | 4 | 0 of 3 | 268.4 |
| inside/raw/live/edge | two | 0.67 | 1.034 | 0.800 | 0.17 | 0.567 | 1.349 | 0.33 | 0.309 | 0.7071 | 0.6321 | 0.7221 | 4 | 0 of 3 | 268.4 |
| inside/raw/live/edge | three_or_more | 0.74 | 1.054 | 1.070 | 0.24 | 0.688 | 1.458 | 0.43 | 0.302 | 0.7071 | 0.6321 | 0.7221 | 4 | 0 of 3 | 268.4 |
| inside/normalised/inert/edge | one | 0.45 | 0.865 | 0.050 | -0.05 | 0.519 | 0.603 | -0.10 | 0.230 | 0.7148 | 0.6174 | 0.7148 | 0 | 0 of 3 | 12.5 |
| inside/normalised/inert/edge | two | 0.71 | 1.034 | 0.717 | 0.24 | 0.363 | 0.889 | 0.60 | 0.335 | 0.7148 | 0.6174 | 0.7148 | 0 | 0 of 3 | 12.5 |
| inside/normalised/inert/edge | three_or_more | 0.76 | 1.054 | 0.719 | 0.32 | 0.297 | 0.771 | 0.65 | 0.327 | 0.7148 | 0.6174 | 0.7148 | 0 | 0 of 3 | 12.5 |
| inside/normalised/live/edge | one | 0.45 | 0.865 | 2.698 | -0.06 | 0.967 | 8.470 | -7.6e-04 | 0.738 | 0.7862 | 0.6177 | 0.7447 | 49 | 0 of 3 | 619.0 |
| inside/normalised/live/edge | two | 0.50 | 1.034 | 5.211 | -0.16 | 0.768 | 20.055 | -0.06 | 0.576 | 0.7862 | 0.6177 | 0.7447 | 49 | 0 of 3 | 619.0 |
| inside/normalised/live/edge | three_or_more | 0.62 | 1.054 | 2.751 | 0.23 | 0.679 | 6.901 | 0.15 | 0.462 | 0.7862 | 0.6177 | 0.7447 | 49 | 0 of 3 | 619.0 |
| inside/raw/inert/node | one | 0.53 | 0.865 | 0.006 | 0.28 | 0.454 | 0.996 | 0.27 | 0.390 | 0.7046 | 0.6315 | 0.7045 | 0 | 0 of 3 | 8.7 |
| inside/raw/inert/node | two | 0.68 | 1.034 | 0.606 | 0.15 | 0.613 | 1.152 | 0.26 | 0.370 | 0.7046 | 0.6315 | 0.7045 | 0 | 0 of 3 | 8.7 |
| inside/raw/inert/node | three_or_more | 0.75 | 1.054 | 0.954 | 0.29 | 0.613 | 1.286 | 0.36 | 0.360 | 0.7046 | 0.6315 | 0.7045 | 0 | 0 of 3 | 8.7 |
| inside/raw/live/node | one | 0.41 | 0.865 | 0.348 | -0.10 | 0.790 | 1.576 | -0.02 | 0.324 | 0.7082 | 0.6322 | 0.7123 | 4 | 0 of 3 | 261.5 |
| inside/raw/live/node | two | 0.68 | 1.034 | 0.563 | 0.28 | 0.576 | 1.484 | 0.43 | 0.314 | 0.7082 | 0.6322 | 0.7123 | 4 | 0 of 3 | 261.5 |
| inside/raw/live/node | three_or_more | 0.73 | 1.054 | 1.071 | 0.30 | 0.635 | 1.376 | 0.42 | 0.331 | 0.7082 | 0.6322 | 0.7123 | 4 | 0 of 3 | 261.5 |
| inside/normalised/inert/node | one | 0.45 | 0.865 | 0.050 | -0.05 | 0.519 | 0.603 | -0.10 | 0.230 | 0.7148 | 0.6174 | 0.7148 | 0 | 0 of 3 | 5.9 |
| inside/normalised/inert/node | two | 0.71 | 1.034 | 0.717 | 0.24 | 0.363 | 0.889 | 0.60 | 0.335 | 0.7148 | 0.6174 | 0.7148 | 0 | 0 of 3 | 5.9 |
| inside/normalised/inert/node | three_or_more | 0.76 | 1.054 | 0.719 | 0.32 | 0.297 | 0.771 | 0.65 | 0.327 | 0.7148 | 0.6174 | 0.7148 | 0 | 0 of 3 | 5.9 |
| inside/normalised/live/node | one | - | 0.865 | nan | nan | nan | nan | nan | nan | nan | 0.6194 | nan | 176 | 3 of 3 | 672.5 |
| inside/normalised/live/node | two | - | 1.034 | nan | nan | nan | nan | nan | nan | nan | 0.6194 | nan | 176 | 3 of 3 | 672.5 |
| inside/normalised/live/node | three_or_more | - | 1.054 | nan | nan | nan | nan | nan | nan | nan | 0.6194 | nan | 176 | 3 of 3 | 672.5 |

Control 3, world A, expected labels, head gate fixed (means over world seeds [0, 1, 2])

| arm | group | side-of-rest accuracy | median abs offset planted | median abs offset fitted | centre offset correlation | median abs width error | median abs slope error | slope correlation | median abs discount error | held-out loss: fitted | planted | centres set to rest (M4) | largest unconverged | non-finite fits | seconds |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| post_loop/raw/inert/own_field | one | 0.49 | 0.865 | 0.536 | -0.09 | 0.491 | 0.556 | -0.11 | 0.100 | 0.6322 | 0.6322 | 0.6339 | 0 | 0 of 3 | 5.6 |
| post_loop/raw/inert/own_field | two | 0.72 | 1.034 | 0.838 | 0.39 | 0.431 | 0.633 | 0.52 | 0.174 | 0.6322 | 0.6322 | 0.6339 | 0 | 0 of 3 | 5.6 |
| post_loop/raw/inert/own_field | three_or_more | 0.86 | 1.054 | 0.957 | 0.63 | 0.215 | 0.287 | 0.87 | 0.045 | 0.6322 | 0.6322 | 0.6339 | 0 | 0 of 3 | 5.6 |
| post_loop/raw/live/own_field | one | 0.53 | 0.865 | 0.649 | 0.07 | 0.433 | 0.721 | 0.19 | 0.146 | 0.6329 | 0.6329 | 0.6347 | 0 | 0 of 3 | 8.0 |
| post_loop/raw/live/own_field | two | 0.79 | 1.034 | 0.898 | 0.42 | 0.488 | 0.760 | 0.57 | 0.174 | 0.6329 | 0.6329 | 0.6347 | 0 | 0 of 3 | 8.0 |
| post_loop/raw/live/own_field | three_or_more | 0.88 | 1.054 | 0.979 | 0.54 | 0.239 | 0.310 | 0.72 | 0.071 | 0.6329 | 0.6329 | 0.6347 | 0 | 0 of 3 | 8.0 |
| post_loop/normalised/inert/own_field | one | 0.45 | 0.865 | 0.050 | -0.05 | 0.519 | 0.603 | -0.10 | 0.230 | 0.6216 | 0.6216 | 0.6216 | 0 | 0 of 3 | 7.1 |
| post_loop/normalised/inert/own_field | two | 0.71 | 1.034 | 0.717 | 0.24 | 0.363 | 0.889 | 0.60 | 0.335 | 0.6216 | 0.6216 | 0.6216 | 0 | 0 of 3 | 7.1 |
| post_loop/normalised/inert/own_field | three_or_more | 0.76 | 1.054 | 0.719 | 0.32 | 0.297 | 0.771 | 0.65 | 0.327 | 0.6216 | 0.6216 | 0.6216 | 0 | 0 of 3 | 7.1 |
| post_loop/normalised/live/own_field | one | 0.75 | 0.865 | 0.442 | 0.58 | 0.436 | 0.436 | 0.48 | 0.163 | 0.6219 | 0.6219 | 0.6221 | 0 | 0 of 3 | 7.9 |
| post_loop/normalised/live/own_field | two | 0.88 | 1.034 | 1.087 | 0.43 | 0.280 | 0.384 | 0.65 | 0.162 | 0.6219 | 0.6219 | 0.6221 | 0 | 0 of 3 | 7.9 |
| post_loop/normalised/live/own_field | three_or_more | 0.91 | 1.054 | 1.106 | 0.87 | 0.209 | 0.239 | 0.89 | 0.079 | 0.6219 | 0.6219 | 0.6221 | 0 | 0 of 3 | 7.9 |
| inside/raw/inert/edge | one | 0.47 | 0.865 | 0.646 | -0.08 | 0.409 | 0.587 | -0.27 | 0.030 | 0.6328 | 0.6328 | 0.6347 | 0 | 0 of 3 | 10.0 |
| inside/raw/inert/edge | two | 0.82 | 1.034 | 0.894 | 0.75 | 0.383 | 0.281 | 0.74 | 0.045 | 0.6328 | 0.6328 | 0.6347 | 0 | 0 of 3 | 10.0 |
| inside/raw/inert/edge | three_or_more | 0.91 | 1.054 | 0.993 | 0.75 | 0.155 | 0.182 | 0.91 | 0.034 | 0.6328 | 0.6328 | 0.6347 | 0 | 0 of 3 | 10.0 |
| inside/raw/live/edge | one | 0.57 | 0.865 | 0.620 | 0.25 | 0.434 | 0.335 | 0.14 | 0.040 | 0.6329 | 0.6329 | 0.6349 | 0 | 0 of 3 | 184.7 |
| inside/raw/live/edge | two | 0.81 | 1.034 | 0.919 | 0.69 | 0.362 | 0.331 | 0.69 | 0.050 | 0.6329 | 0.6329 | 0.6349 | 0 | 0 of 3 | 184.7 |
| inside/raw/live/edge | three_or_more | 0.91 | 1.054 | 0.985 | 0.76 | 0.162 | 0.174 | 0.91 | 0.034 | 0.6329 | 0.6329 | 0.6349 | 0 | 0 of 3 | 184.7 |
| inside/normalised/inert/edge | one | 0.45 | 0.865 | 0.050 | -0.05 | 0.519 | 0.603 | -0.10 | 0.230 | 0.6216 | 0.6216 | 0.6216 | 0 | 0 of 3 | 12.5 |
| inside/normalised/inert/edge | two | 0.71 | 1.034 | 0.717 | 0.24 | 0.363 | 0.889 | 0.60 | 0.335 | 0.6216 | 0.6216 | 0.6216 | 0 | 0 of 3 | 12.5 |
| inside/normalised/inert/edge | three_or_more | 0.76 | 1.054 | 0.719 | 0.32 | 0.297 | 0.771 | 0.65 | 0.327 | 0.6216 | 0.6216 | 0.6216 | 0 | 0 of 3 | 12.5 |
| inside/normalised/live/edge | one | 0.87 | 0.865 | 0.580 | 0.70 | 0.414 | 0.221 | 0.76 | 0.118 | 0.6216 | 0.6216 | 0.6224 | 4 | 0 of 3 | 249.5 |
| inside/normalised/live/edge | two | 0.93 | 1.034 | 1.048 | 0.86 | 0.234 | 0.231 | 0.93 | 0.079 | 0.6216 | 0.6216 | 0.6224 | 4 | 0 of 3 | 249.5 |
| inside/normalised/live/edge | three_or_more | 0.93 | 1.054 | 1.027 | 0.92 | 0.108 | 0.094 | 0.98 | 0.023 | 0.6216 | 0.6216 | 0.6224 | 4 | 0 of 3 | 249.5 |
| inside/raw/inert/node | one | 0.45 | 0.865 | 0.659 | -0.03 | 0.372 | 0.583 | -0.27 | 0.050 | 0.6328 | 0.6328 | 0.6346 | 0 | 0 of 3 | 8.4 |
| inside/raw/inert/node | two | 0.79 | 1.034 | 0.934 | 0.70 | 0.358 | 0.366 | 0.71 | 0.066 | 0.6328 | 0.6328 | 0.6346 | 0 | 0 of 3 | 8.4 |
| inside/raw/inert/node | three_or_more | 0.91 | 1.054 | 0.985 | 0.75 | 0.197 | 0.204 | 0.90 | 0.042 | 0.6328 | 0.6328 | 0.6346 | 0 | 0 of 3 | 8.4 |
| inside/raw/live/node | one | 0.55 | 0.865 | 0.578 | 0.20 | 0.424 | 0.467 | 0.07 | 0.061 | 0.6329 | 0.6329 | 0.6348 | 0 | 0 of 3 | 102.5 |
| inside/raw/live/node | two | 0.79 | 1.034 | 0.913 | 0.67 | 0.399 | 0.351 | 0.70 | 0.063 | 0.6329 | 0.6329 | 0.6348 | 0 | 0 of 3 | 102.5 |
| inside/raw/live/node | three_or_more | 0.91 | 1.054 | 0.983 | 0.75 | 0.189 | 0.210 | 0.90 | 0.043 | 0.6329 | 0.6329 | 0.6348 | 0 | 0 of 3 | 102.5 |
| inside/normalised/inert/node | one | 0.45 | 0.865 | 0.050 | -0.05 | 0.519 | 0.603 | -0.10 | 0.230 | 0.6216 | 0.6216 | 0.6216 | 0 | 0 of 3 | 4.9 |
| inside/normalised/inert/node | two | 0.71 | 1.034 | 0.717 | 0.24 | 0.363 | 0.889 | 0.60 | 0.335 | 0.6216 | 0.6216 | 0.6216 | 0 | 0 of 3 | 4.9 |
| inside/normalised/inert/node | three_or_more | 0.76 | 1.054 | 0.719 | 0.32 | 0.297 | 0.771 | 0.65 | 0.327 | 0.6216 | 0.6216 | 0.6216 | 0 | 0 of 3 | 4.9 |
| inside/normalised/live/node | one | 0.79 | 0.865 | 0.577 | 0.65 | 0.495 | 0.218 | 0.70 | 0.094 | 0.6222 | 0.6219 | 0.6221 | 3 | 0 of 3 | 178.1 |
| inside/normalised/live/node | two | 0.93 | 1.034 | 1.055 | 0.81 | 0.218 | 0.134 | 0.89 | 0.061 | 0.6222 | 0.6219 | 0.6221 | 3 | 0 of 3 | 178.1 |
| inside/normalised/live/node | three_or_more | 0.93 | 1.054 | 1.086 | 0.94 | 0.105 | 0.100 | 0.98 | 0.038 | 0.6222 | 0.6219 | 0.6221 | 3 | 0 of 3 | 178.1 |

Control 3, world B (null): median |fitted centre - compartment rest| over (protein, compartment) slots (means over world seeds [0, 1, 2]); world A's fitted and planted offsets (head gate fixed, Bernoulli labels) beside them

| arm | group | B, edge gates off | B, edge gates on | B clean | A fitted | A planted | B non-finite fits (off / on / clean) | B seconds (off / on / clean) |
|---|---|---|---|---|---|---|---|---|
| post_loop/raw/inert/own_field | one | 1.002 | 1.764 | 0.979 | 1.010 | 0.865 | 0 of 3 / 0 of 3 / 0 of 3 | 5.1 / 5.0 / 5.5 |
| post_loop/raw/inert/own_field | two | 1.230 | 1.125 | 1.175 | 1.212 | 1.034 | 0 of 3 / 0 of 3 / 0 of 3 | 5.1 / 5.0 / 5.5 |
| post_loop/raw/inert/own_field | three_or_more | 0.983 | 1.121 | 1.005 | 1.134 | 1.054 | 0 of 3 / 0 of 3 / 0 of 3 | 5.1 / 5.0 / 5.5 |
| post_loop/raw/live/own_field | one | 1.019 | 1.849 | 0.933 | 1.116 | 0.865 | 0 of 3 / 0 of 3 / 0 of 3 | 8.3 / 9.3 / 8.6 |
| post_loop/raw/live/own_field | two | 1.296 | 1.439 | 1.085 | 1.233 | 1.034 | 0 of 3 / 0 of 3 / 0 of 3 | 8.3 / 9.3 / 8.6 |
| post_loop/raw/live/own_field | three_or_more | 1.007 | 1.069 | 1.020 | 1.105 | 1.054 | 0 of 3 / 0 of 3 / 0 of 3 | 8.3 / 9.3 / 8.6 |
| post_loop/normalised/inert/own_field | one | 0.050 | 0.050 | 0.050 | 0.050 | 0.865 | 0 of 3 / 0 of 3 / 0 of 3 | 8.1 / 7.5 / 7.0 |
| post_loop/normalised/inert/own_field | two | 0.717 | 0.717 | 0.717 | 0.717 | 1.034 | 0 of 3 / 0 of 3 / 0 of 3 | 8.1 / 7.5 / 7.0 |
| post_loop/normalised/inert/own_field | three_or_more | 0.719 | 0.719 | 0.719 | 0.719 | 1.054 | 0 of 3 / 0 of 3 / 0 of 3 | 8.1 / 7.5 / 7.0 |
| post_loop/normalised/live/own_field | one | 4.921 | 2.623 | 2.723 | 2.671 | 0.865 | 0 of 3 / 0 of 3 / 0 of 3 | 8.6 / 8.9 / 9.1 |
| post_loop/normalised/live/own_field | two | 4.870 | 2.698 | 3.797 | 3.823 | 1.034 | 0 of 3 / 0 of 3 / 0 of 3 | 8.6 / 8.9 / 9.1 |
| post_loop/normalised/live/own_field | three_or_more | 2.864 | 2.235 | 2.673 | 2.559 | 1.054 | 0 of 3 / 0 of 3 / 0 of 3 | 8.6 / 8.9 / 9.1 |
| inside/raw/inert/edge | one | 1.057 | 0.299 | 0.390 | 0.730 | 0.865 | 0 of 3 / 0 of 3 / 0 of 3 | 9.7 / 9.7 / 9.4 |
| inside/raw/inert/edge | two | 0.987 | 0.605 | 0.860 | 0.977 | 1.034 | 0 of 3 / 0 of 3 / 0 of 3 | 9.7 / 9.7 / 9.4 |
| inside/raw/inert/edge | three_or_more | 1.135 | 0.864 | 0.943 | 1.033 | 1.054 | 0 of 3 / 0 of 3 / 0 of 3 | 9.7 / 9.7 / 9.4 |
| inside/raw/live/edge | one | 1.095 | 0.840 | 0.717 | 0.772 | 0.865 | 0 of 3 / 0 of 3 / 0 of 3 | 302.5 / 504.4 / 388.3 |
| inside/raw/live/edge | two | 1.015 | 0.610 | 0.860 | 0.954 | 1.034 | 0 of 3 / 0 of 3 / 0 of 3 | 302.5 / 504.4 / 388.3 |
| inside/raw/live/edge | three_or_more | 1.174 | 0.918 | 0.907 | 1.068 | 1.054 | 0 of 3 / 0 of 3 / 0 of 3 | 302.5 / 504.4 / 388.3 |
| inside/normalised/inert/edge | one | 0.050 | 0.050 | 0.050 | 0.050 | 0.865 | 0 of 3 / 0 of 3 / 0 of 3 | 12.2 / 13.1 / 10.8 |
| inside/normalised/inert/edge | two | 0.717 | 0.717 | 0.717 | 0.717 | 1.034 | 0 of 3 / 0 of 3 / 0 of 3 | 12.2 / 13.1 / 10.8 |
| inside/normalised/inert/edge | three_or_more | 0.719 | 0.719 | 0.719 | 0.719 | 1.054 | 0 of 3 / 0 of 3 / 0 of 3 | 12.2 / 13.1 / 10.8 |
| inside/normalised/live/edge | one | 3.351 | 2.648 | 3.462 | 2.781 | 0.865 | 0 of 3 / 0 of 3 / 0 of 3 | 543.9 / 835.0 / 760.5 |
| inside/normalised/live/edge | two | 4.234 | 2.809 | 3.974 | 3.657 | 1.034 | 0 of 3 / 0 of 3 / 0 of 3 | 543.9 / 835.0 / 760.5 |
| inside/normalised/live/edge | three_or_more | 3.094 | 2.517 | 3.935 | 3.448 | 1.054 | 0 of 3 / 0 of 3 / 0 of 3 | 543.9 / 835.0 / 760.5 |
| inside/raw/inert/node | one | 1.425 | 0.136 | 0.798 | 0.997 | 0.865 | 0 of 3 / 0 of 3 / 0 of 3 | 8.1 / 8.2 / 6.9 |
| inside/raw/inert/node | two | 0.964 | 0.418 | 0.850 | 0.931 | 1.034 | 0 of 3 / 0 of 3 / 0 of 3 | 8.1 / 8.2 / 6.9 |
| inside/raw/inert/node | three_or_more | 1.154 | 0.846 | 1.038 | 1.128 | 1.054 | 0 of 3 / 0 of 3 / 0 of 3 | 8.1 / 8.2 / 6.9 |
| inside/raw/live/node | one | 1.554 | 0.434 | 0.854 | 0.859 | 0.865 | 0 of 3 / 0 of 3 / 0 of 3 | 123.0 / 342.5 / 289.3 |
| inside/raw/live/node | two | 0.973 | 0.601 | 0.835 | 0.889 | 1.034 | 0 of 3 / 0 of 3 / 0 of 3 | 123.0 / 342.5 / 289.3 |
| inside/raw/live/node | three_or_more | 1.107 | 0.846 | 0.981 | 1.095 | 1.054 | 0 of 3 / 0 of 3 / 0 of 3 | 123.0 / 342.5 / 289.3 |
| inside/normalised/inert/node | one | 0.050 | 0.050 | 0.050 | 0.050 | 0.865 | 0 of 3 / 0 of 3 / 0 of 3 | 4.5 / 4.8 / 4.9 |
| inside/normalised/inert/node | two | 0.717 | 0.717 | 0.717 | 0.717 | 1.034 | 0 of 3 / 0 of 3 / 0 of 3 | 4.5 / 4.8 / 4.9 |
| inside/normalised/inert/node | three_or_more | 0.719 | 0.719 | 0.719 | 0.719 | 1.054 | 0 of 3 / 0 of 3 / 0 of 3 | 4.5 / 4.8 / 4.9 |
| inside/normalised/live/node | one | nan | nan | nan | nan | 0.865 | 3 of 3 / 2 of 3 / 3 of 3 | 676.8 / 733.2 / 972.1 |
| inside/normalised/live/node | two | nan | nan | nan | nan | 1.034 | 3 of 3 / 2 of 3 / 3 of 3 | 676.8 / 733.2 / 972.1 |
| inside/normalised/live/node | three_or_more | nan | nan | nan | nan | 1.054 | 3 of 3 / 2 of 3 / 3 of 3 | 676.8 / 733.2 / 972.1 |
