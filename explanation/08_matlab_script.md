# 8. The MATLAB script, step by step

The file is [`tp1_pose.m`](../TP1_Robotique/tp1_pose.m). Run it all with **Run**, or one section at a time with **Ctrl+Enter**. Run the first section before any other: it creates Rx, Ry and Rz.

## The syntax you need

| Code | Meaning |
|---|---|
| `%%` | Starts a new section |
| `[1 2; 3 4]` | Matrix: spaces between columns, `;` between rows |
| `R'` | Transpose |
| `A*B` | Matrix product |
| `T(1:3,4)` | Rows 1 to 3 of column 4: the position |
| `T(1:3,1:3)` | The top-left 3×3 block: the rotation |
| `norm(A)` | The size of A. Near 0 means "A is zero" |
| `norm(A,'fro')` | Square root of the sum of all squared entries |
| `deg2rad`, `rad2deg` | Unit conversion. MATLAB's `sin` and `cos` want radians |

## The header

```matlab
Rz = @(t) [cos(t) -sin(t) 0; sin(t) cos(t) 0; 0 0 1];
```

`@(t)` creates a mini-function in one line. Then `Rz(pi/4)` returns the matrix. This is why no separate function file is needed.

## Section by section

| Section | What it does | What you should see |
|---|---|---|
| Q1.2 | Tests the three properties of a rotation | about 10⁻¹⁷, and det = 1 |
| Q1.4 | Multiplies in both orders | 0.7259, so they differ |
| Q1.5 | Sends one vector through both orders | 22.06° |
| Q1.7 | RPY → matrix → RPY | 20, −40, 110 |
| Q1.8 | ZYZ → matrix → ZYZ → matrix | 30, 60, −45 |
| Q1.9 | Two sets of angles, one matrix | about 10⁻¹⁷ twice |
| Q1.10 | Inverse by formula and by `inv` | about 0 |
| Q1.11 | Reads position and angles from a pose | 90° yaw |
| Q1.12 | Rotates around the base, then the tool | moved / not moved |
| Q1.13 | Converts points between frames | (0.25, 0.20, 0.50) and (0, −0.05, 0) |
| Q1.14 | Camera pose and target | (0, 0, 0.30) |

Tiny values such as 6e-17 can change slightly from one computer or version to another. Only their size matters.

## The key lines

**Extracting RPY angles**, used in four sections:

```matlab
theta = atan2(-R(3,1), sqrt(R(3,2)^2 + R(3,3)^2));
phi   = atan2(R(3,2), R(3,3));
psi   = atan2(R(2,1), R(1,1));
```

See [page 2](02_orientation_angles.md) for the proof.

**Building a pose:**

```matlab
Tbe = [Rz(pi/2) [0.25; 0.15; 0.40]; 0 0 0 1];
```

A 3×3 rotation, next to a 3×1 position, on top of the row `0 0 0 1`.

**Turning a rotation into a 4×4 matrix:**

```matlab
Trot = blkdiag(Ry(pi/6), 1);
```

`blkdiag` puts the rotation and the 1 on the diagonal, and zeros elsewhere. It is a rotation with no translation.

**Changing frame:**

```matlab
Pb = Tbe*[P; 1];
```

Do not forget the `1`. Without it, the sizes do not match (4×4 times 3×1).

## Common errors

| Message or symptom | Cause |
|---|---|
| `Unrecognized function or variable 'Rz'` | The header section was not run |
| `Incorrect dimensions for matrix multiplication` | You wrote `Tbe*P` instead of `Tbe*[P;1]` |
| Strange angles | Degrees were given to `sin` or `cos` |
| Wrong angle sign or quadrant | `atan2(x,y)` instead of `atan2(y,x)` |

## And the Python file?

[`verify.py`](../verification/verify.py) is an extra, not required by the lab. It recomputes Part 2 in two independent ways, compares with the control values and draws the figures. It cannot replace the Simscape measurements.

Previous: [Reach and speed](07_reach_and_speed.md) · [Contents](README.md)
