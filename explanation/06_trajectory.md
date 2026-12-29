# 6. The trajectory (Q2.11 to Q2.15)

## The idea

Go from pose A (30°, 45°, −30°) to pose B (−60°, 90°, −45°) in 4 seconds.
If we simply ramp the angles, the speed jumps from zero to full instantly. That is a shock. We want to start gently and stop gently, like a good lift.

## Three small steps

**1. Normalise time.** u = t / 4. It goes from 0 to 1. "u = 0.5" means "halfway in time".

**2. Shape the progress.** s(u) also goes from 0 to 1, but smoothly:

```math
s(u)=3u^2-2u^3
```

**3. Apply it to the angles.** q = qA + s · (qB − qA). At s = 0 we are at A, at s = 1 we are at B.

All three joints share the same s, so they start and stop together.

## Where does 3u² − 2u³ come from?

We ask for four things: start at 0, end at 1, zero speed at the start, zero speed at the end.
Four conditions need four coefficients, so a polynomial of degree 3: s = a + bu + cu² + du³.

- s(0) = 0 gives a = 0.
- s′(0) = 0 gives b = 0.
- s(1) = 1 gives c + d = 1.
- s′(1) = 0 gives 2c + 3d = 0.

So c = 3 and d = −2. MATLAB writes polynomials from the highest power down: `[-2 3 0 0]`.

## The Simulink chain

| Block | Computes |
|---|---|
| Clock | t |
| Gain 0.25 | u = t / 4 |
| Saturation [0, 1] | stops u at 1, so the robot stays at B after 4 s |
| Polynomial `[-2 3 0 0]` | s(u) |
| Gain `[-90 45 -15]` | s · Δq, three signals at once |
| Sum with `[30 45 -30]` | the three commanded angles |

Without the Saturation, u would go past 1 and the robot would keep moving.

## Q2.11: the speed shape

ds/du = 6u − 6u². It is zero at both ends and largest at u = 0.5, where it equals **1.5**.
So the peak speed is 1.5 times the average speed.

## Q2.12: joint speeds

![Computed profiles](../figures/profiles.png)

Peak = 1.5 · Δq / 4 = **(−33.75, 16.88, −5.63) °/s**, at t = 2 s. The minus sign only means the joint turns the other way.

**Why zero speed at the ends for a surgical robot?** A sudden start or stop shakes the instrument and can injure tissue.

## Q2.13: why is the path curved?

![Computed tip path](../figures/tip_path.png)

The angles go "straight" from A to B, but the tip does not. When a hinge turns, the tip follows an arc, not a line. Halfway, the tip is **15.2 cm** away from the straight line.

For an instrument inside a patient, that detour could be dangerous. To follow a straight line:

1. choose the points (x, y, φ) along the line,
2. for each one, find the angles. This is the **inverse model (MGI)**, not covered by this lab.

**The distance formula.** d = |(P − PA) × u|, where u is the unit vector along the line. In 2D the cross product is one number: d = |dx · uy − dy · ux|.

**About the filter.** Each joint needs a speed and an acceleration, so the converter smooths the signal with a 0.01 s filter. This delays the command by about 0.02 s. At t = 2 s, expect the simulated tip to be about 7 mm behind the formula. This is normal, and it is a good point for the report.

## Q2.14: respecting the speed limit

The tip peaks at **0.360 m/s**, but the limit is 0.20 m/s. The path does not depend on the duration, so taking twice the time means half the speed:

```math
T_f^{min}=4\times\frac{0.360}{0.20}\approx 7.2\ \text{s}
```

Set the Gain to 1/7.2 and Stop time to about 9 s.

**Detail:** the maximum is at t ≈ 1.88 s, not exactly 2 s, where it is 0.358 m/s. The joints are fastest at 2 s, but the shape of the arm also counts. Use the true maximum for safety.

## Q2.15: degree 5

Degree 3 has zero *speed* at the ends, but its *acceleration* jumps at once. Degree 5 adds two conditions, zero acceleration at both ends:

```math
s(u)=10u^3-15u^4+6u^5
```

| | Degree 3 | Degree 5 |
|---|---|---|
| Speed at the ends | 0 | 0 |
| Acceleration of joint 1 at the start | −33.75 °/s² | 0 |
| Peak speed of joint 1 | 33.75 °/s | 42.19 °/s |
| Peak tip speed | 0.360 m/s | 0.449 m/s |

**The trade-off:** gentler at the ends, but faster in the middle. To stay under 0.20 m/s, degree 5 needs about 9 s instead of 7.2 s.

In the plot, compare the start of the speed curves: a corner for degree 3, a flat start for degree 5.

Previous: [The Simscape model](05_simscape_model.md) · [Contents](README.md) · Next: [Reach and speed](07_reach_and_speed.md)
