# 7. Reach and speed (Q2.16 to Q2.21)

## Q2.16: how far is the tip from the base?

Square and add x and y. The products combine with cos a cos b + sin a sin b = cos(a − b), so only *differences* of angles remain:

```math
r^2=L_1^2+L_2^2+L_3^2+2L_1L_2\cos\theta_2+2L_1L_3\cos(\theta_2+\theta_3)+2L_2L_3\cos\theta_3
```

θ1 is gone. That makes sense: turning the shoulder swings the whole arm but does not stretch it.

| Config | (30, 45, −30) | (0, 0, 0) | (90, −45, 30) | (−60, 90, −45) |
|---|---|---|---|---|
| r (m) | 0.8475 | 0.9000 | 0.8475 | 0.6986 |

**Configurations 1 and 3 have the same r.** Their θ2 and θ3 are opposite (45, −30 and −45, 30), and cos(−a) = cos(a). The two arms are mirror images.

## Q2.17: where can the tip go?

![Workspace](../figures/workspace.png)

- **Farthest:** arm straight, 0.4 + 0.3 + 0.2 = 0.9 m.
- **Nearest:** there is a hole in the middle only if the longest bar is longer than the others together. Here 0.4 < 0.3 + 0.2, so there is no hole and r_min = 0.

The workspace is a full disc, with area π · 0.9² = **2.54 m²**. A real robot reaches less, because of joint stops and collisions.

## Q2.18: can the tip touch its own base?

Yes. The bars 0.4, 0.3 and 0.2 can form a closed **triangle**. The law of cosines gives:

```math
\cos\theta_2=\frac{0.04-0.16-0.09}{0.24}=-0.875\ \Rightarrow\ \theta_2\approx\pm151.0°,\quad\theta_3\approx\pm75.5°
```

Both have the same sign, because the arm keeps folding the same way.

**And θ1? Any value.** The tip is on the shoulder axis, so turning the shoulder does not move it. Infinitely many answers for one position: this is a singularity again, like in Q1.9.

## Q2.19: the trajectory in numbers

- Straight distance from A to B: **0.884 m**.
- Mean speed along that line: 0.884 / 4 = **0.221 m/s**. The real path is longer, so the real mean speed is higher.
- At t = 2 s, s = 0.5, so the angles are exactly the averages: (−15°, 67.5°, −37.5°). The tip is at (0.7622, 0.1862).

## Q2.20: tip speed by hand

Differentiate the MGD. Call σ the running sums of angles and σ̇ the running sums of speeds:

```math
\dot x=-\sum L_k\sin(\sigma_k)\,\dot\sigma_k\qquad\dot y=\sum L_k\cos(\sigma_k)\,\dot\sigma_k
```

At t = 2 s:

| Bar | L (m) | σ | σ̇ (°/s) | σ̇ (rad/s) |
|---|---|---|---|---|
| 1 | 0.40 | −15° | −33.75 | −0.5890 |
| 2 | 0.30 | 52.5° | −16.875 | −0.2945 |
| 3 | 0.20 | 15° | −22.5 | −0.3927 |

ẋ = 0.0294 and ẏ = −0.3572 m/s, so v = **0.358 m/s**, almost straight down.

> Classic mistake: leaving σ̇ in degrees per second. The result is then 57 times too big. Convert to **rad/s**.

**Accelerations.** At t = 0, 6 Δq / T² = (−33.75, 16.88, −5.63) °/s². The same numbers as the speeds is a coincidence of T = 4 (6/16 = 1.5/4).

## Q2.21: the big picture

**How many ways to reach one pose (x, y, φ)?** In general **two**: elbow up and elbow down, like in the mirror remark of Q2.16. At the edge of the reach there is only one, and beyond it none.

**What is missing?**

```mermaid
flowchart LR
  Q["Angles"] -->|"MGD: this lab"| X["Pose"]
  X -->|"MGI: not in this lab"| Q
```

With the inverse model, we could choose the tip path (a straight line) and compute the angles.

**If joint 2 became a slider:** its length d2 becomes the variable and θ2 becomes a constant. For the slide to happen in the plane, its axis must lie in the plane, so the twist angles α become ±90° instead of 0.

Previous: [The trajectory](06_trajectory.md) · [Contents](README.md) · Next: [The MATLAB script](08_matlab_script.md)
