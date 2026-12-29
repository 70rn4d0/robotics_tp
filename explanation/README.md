# TP1 explained, from zero

These pages explain every part of the project: the idea first, then the maths, then the code.
You need basic sine and cosine, and to know how to multiply two matrices. Nothing else.

## The whole project in one picture

```mermaid
flowchart LR
  A["Joint angles<br/>θ1, θ2, θ3"] -->|"forward model (MGD)"| B["Tool pose<br/>x, y, φ"]
  B -->|"checked by"| C["Simulated robot<br/>(Simscape)"]
  D["Smooth time law s(u)"] -->|"drives"| A
```

- **Part 1** builds the language: how to write "where is it, and which way does it point?" with matrices.
- **Part 2** uses it on a real mechanism: a flat arm with three rotating joints.

## Reading order

| # | Page | Questions | You will learn |
|---|---|---|---|
| 1 | [Rotations](01_rotations.md) | Q1.1 to Q1.5 | What a rotation matrix is, and why order matters |
| 2 | [Orientation angles](02_orientation_angles.md) | Q1.6 to Q1.9 | RPY, ZYZ, and the singularity |
| 3 | [Homogeneous transformations](03_homogeneous_transforms.md) | Q1.10 to Q1.14 | Position and rotation in one matrix |
| 4 | [DH and the forward model](04_dh_forward_model.md) | Q2.1 to Q2.6 | From angles to tool position |
| 5 | [The Simscape model](05_simscape_model.md) | Q2.7 to Q2.10 | What each block does and why |
| 6 | [The trajectory](06_trajectory.md) | Q2.11 to Q2.15 | Moving smoothly and safely |
| 7 | [Reach and speed](07_reach_and_speed.md) | Q2.16 to Q2.21 | Workspace, speeds, what comes next |
| 8 | [The MATLAB script, step by step](08_matlab_script.md) | all of Part 1 | How `tp1_pose.m` works |

Short on time? Read 1, 3, 4 and 6.

## Small dictionary

| French (lab sheet) | English | Meaning |
|---|---|---|
| Pose | Pose | Position **and** orientation |
| Repère | Frame | An origin with x, y, z axes |
| Articulation rotoïde (R) | Revolute joint | A hinge |
| Segment | Link | A rigid bar between two joints |
| Effecteur, outil | End effector, tool | The tip of the robot |
| MGD | Forward kinematics | Angles → tool pose |
| MGI | Inverse kinematics | Tool pose → angles |
| DDL | Degrees of freedom | Number of independent motions |
| Espace articulaire | Joint space | The world of angles (θ1, θ2, θ3) |
| Espace cartésien | Cartesian space | The world of positions (x, y) |

## Notation

- c1 = cos θ1, s1 = sin θ1.
- c12 = cos(θ1 + θ2), c123 = cos(θ1 + θ2 + θ3). Same for s.
- ᵇTₑ reads "pose of frame **e** seen from frame **b**" (e = tool, b = base).
