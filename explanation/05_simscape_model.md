# 5. The Simscape model (Q2.7 to Q2.10)

For the click-by-click steps, see the [build guide](../simulink/BUILD_GUIDE.md). This page explains **why** each block is there.

## The idea

We have formulas. Are they right? Build a virtual robot from physical parts, set the angles, and measure where the tip goes. The virtual robot does not know our formulas. If both agree, we can trust them.

## Simulink and Simscape are two worlds

| | Simulink | Simscape |
|---|---|---|
| A line carries | a number | a physical connection, like a bolted joint |
| Direction | input → output | none, both sides act on each other |
| Units | none | yes (m, deg, ...) |

To pass from one to the other you need a translator:

- **Simulink-PS Converter**: number → physical signal. You tell it the unit: *deg*.
- **PS-Simulink Converter**: physical signal → number, to display it.

> Forgetting the *deg* unit is the most common mistake. 30 would then be read as 30 radians, about 1719°.

## From the DH table to blocks

| In the maths | In the model | Role |
|---|---|---|
| Frame R0 | World Frame | The fixed base |
| θi | Revolute Joint | The hinge, turning around z |
| ai = Li | Rigid Transform `RT_ib` | Jump to the end of the bar |
| nothing | Rigid Transform `RT_ia` + Brick Solid | The visible bar |
| ⁰T₃ | Transform Sensor | Measures the tip from the base |

**Why two Rigid Transforms per bar?** A Brick is placed by its **centre**. So `RT_ia` moves by half the length to place the visible brick, and `RT_ib` moves by the full length to reach the next joint. Both start from the joint.

```mermaid
flowchart LR
  J[Joint i, port F] -->|"half length"| A[RT_ia] --> K[Brick, what you see]
  J -->|"full length"| B[RT_ib] --> N[Next joint, what you compute]
```

If you removed all the bricks, the tip position would not change. They are only for the eyes.

**Ports B and F.** B (base) is the side of the previous part, F (follower) the side that moves.

## Q2.8: comparing

```math
\text{error (mm)}=1000\sqrt{(x_{sim}-x)^2+(y_{sim}-y)^2}
```

| Config | Expected x | Expected y |
|---|---|---|
| (30, 45, −30) | 0.5655 | 0.6312 |
| (0, 0, 0) | 0.9000 | 0 |
| (90, −45, 30) | 0.2639 | 0.8053 |
| (−60, 90, −45) | 0.6530 | −0.2482 |

**How to judge the error:**

- Below 0.1 mm: rounding. You kept 4 decimals, so up to about 0.07 mm is normal.
- Several mm or more: a real mistake. Check the offsets, the units and the sensor ports.

## Q2.9: reading the orientation

The sensor gives a 3×3 matrix. Since it is Rz(φ), its first column is (cos φ, sin φ, 0). So φ = atan2(R21, R11).
For configuration 1 both are 0.7071, which gives 45° = 30 + 45 − 30.

## Q2.10: the two configuration blocks

| Block | Role | If you delete it |
|---|---|---|
| Solver Configuration | Tells MATLAB how to solve the physical network | Error: each network needs one |
| Mechanism Configuration | Sets gravity | Gravity becomes zero |

The lab sheet asks for "the error message" in both cases. According to the block's documentation, Mechanism Configuration is optional, so you should expect **no error** for it. The positions do not change either, because we impose the angles directly. Try it and report what you really see.

**Why does gravity not matter here?** The joints are *driven in position*: Simscape applies whatever torque is needed to follow the command. Gravity would change that torque, not the position. Also, the arm moves in a horizontal plane.

Previous: [DH and the forward model](04_dh_forward_model.md) · [Contents](README.md) · Next: [The trajectory](06_trajectory.md)
