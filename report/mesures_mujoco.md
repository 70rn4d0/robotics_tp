# Mesures MuJoCo

Écrit par `verification/simulate_mujoco.py` (MuJoCo 4.2.0). **Ce ne sont pas des mesures Simscape.**

## Q2.8 Configurations

| N° | (θ1, θ2, θ3) | x MGD | y MGD | x MuJoCo | y MuJoCo | Erreur (mm) |
|---|---|---|---|---|---|---|
| 1 | (30, 45, -30) | 0,5655 | 0,6312 | 0,5655 | 0,6312 | 1.6e-13 |
| 2 | (0, 0, 0) | 0,9000 | 0,0000 | 0,9000 | 0,0000 | 0.0e+00 |
| 3 | (90, -45, 30) | 0,2639 | 0,8053 | 0,2639 | 0,8053 | 1.6e-13 |
| 4 | (-60, 90, -45) | 0,6530 | −0,2482 | 0,6530 | −0,2482 | 1.4e-13 |

Q2.9, configuration 1 : R11 = 0,7071, R21 = 0,7071, φ = 45,00°

## Degré 3, Tf = 4 s

| t (s) | q1, q2, q3 (°) | x (m) | y (m) | v (m/s) |
|---|---|---|---|---|
| 0,0 | 30,00 ; 45,00 ; −30,00 | 0,5655 | 0,6312 | 0,0000 |
| 2,0 | −14,33 ; 67,16 ; −37,39 | 0,7616 | 0,1934 | 0,3588 |
| 4,0 | −59,99 ; 89,99 ; −45,00 | 0,6530 | −0,2481 | 0,0064 |
| 5,0 | −60,00 ; 90,00 ; −45,00 | 0,6530 | −0,2482 | 0,0000 |

- Vitesse maximale de la pointe : 0,3597 m/s à t = 1,90 s
- Vitesses articulaires maximales (°/s) : 33,75 ; 16,87 ; 5,62
- À mi-parcours : écart au MGD sans filtre 7,2 mm, distance à la droite 0,1518 m

## Degré 3, Tf = 7,2 s

| t (s) | q1, q2, q3 (°) | x (m) | y (m) | v (m/s) |
|---|---|---|---|---|
| 0,0 | 30,00 ; 45,00 ; −30,00 | 0,5655 | 0,6312 | 0,0000 |
| 3,6 | −14,63 ; 67,31 ; −37,44 | 0,7618 | 0,1902 | 0,1993 |
| 7,2 | −60,00 ; 90,00 ; −45,00 | 0,6530 | −0,2481 | 0,0020 |
| 8,2 | −60,00 ; 90,00 ; −45,00 | 0,6530 | −0,2482 | 0,0000 |

- Vitesse maximale de la pointe : 0,1999 m/s à t = 3,41 s
- Vitesses articulaires maximales (°/s) : 18,75 ; 9,37 ; 3,12
- À mi-parcours : écart au MGD sans filtre 4,0 mm, distance à la droite 0,1517 m

## Degré 5, Tf = 4 s

| t (s) | q1, q2, q3 (°) | x (m) | y (m) | v (m/s) |
|---|---|---|---|---|
| 0,0 | 30,00 ; 45,00 ; −30,00 | 0,5655 | 0,6312 | 0,0000 |
| 2,0 | −14,16 ; 67,08 ; −37,36 | 0,7614 | 0,1952 | 0,4486 |
| 4,0 | −60,00 ; 90,00 ; −45,00 | 0,6530 | −0,2482 | 0,0002 |
| 5,0 | −60,00 ; 90,00 ; −45,00 | 0,6530 | −0,2482 | 0,0000 |

- Vitesse maximale de la pointe : 0,4493 m/s à t = 1,95 s
- Vitesses articulaires maximales (°/s) : 42,18 ; 21,09 ; 7,03
- À mi-parcours : écart au MGD sans filtre 9,0 mm, distance à la droite 0,1518 m
