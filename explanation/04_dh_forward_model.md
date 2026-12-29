# 4. Denavit-Hartenberg and the forward model (Q2.1 to Q2.6)

## The robot

Three bars (0.40, 0.30 and 0.20 m) and three hinges, all flat on a table. Think of your shoulder, elbow and wrist, with your arm sliding on the table.

**The question:** I know the three angles. Where is the tip E?

![The four configurations](../figures/configurations.png)

## The shortcut: follow the bars

Each angle is measured **from the previous bar**. So the direction of each bar is the sum of all the angles before it:

| Bar | Direction in the room | Horizontal part | Vertical part |
|---|---|---|---|
| 1 | θ1 | L1 cos θ1 | L1 sin θ1 |
| 2 | θ1 + θ2 | L2 cos(θ1+θ2) | L2 sin(θ1+θ2) |
| 3 | θ1 + θ2 + θ3 | L3 cos(θ1+θ2+θ3) | L3 sin(θ1+θ2+θ3) |

Add them up and you already have the answer. The DH method below finds the same thing, and it also works for complex 3D robots where intuition fails.

## The DH method

Put a frame at the end of each bar. To go from one frame to the next, only 4 numbers are needed:

| Number | Question it answers | Here |
|---|---|---|
| θ | How much does the joint turn? | the variable |
| d | Is there an offset along the joint axis? | 0 |
| a | How long is the link? | L1, L2, L3 |
| α | Is the next joint axis tilted? | 0 |

### Q2.1: why α = 0 and d = 0

- α = 0: all hinge axes point straight up, out of the table. They are parallel, so there is no tilt.
- d = 0: all bars lie in the same plane, so there is no step up or down.

| i | a | α | d | θ |
|---|---|---|---|---|
| 1 | 0.40 | 0 | 0 | θ1 |
| 2 | 0.30 | 0 | 0 | θ2 |
| 3 | 0.20 | 0 | 0 | θ3 |

### Q2.2: one matrix per joint

With α = 0 and d = 0, the general DH matrix becomes simple: turn by θ, then advance by L along the new direction.

```math
{}^{i-1}T_i=\begin{pmatrix}c_i&-s_i&0&L_ic_i\\s_i&c_i&0&L_is_i\\0&0&1&0\\0&0&0&1\end{pmatrix}
```

### Q2.3 and Q2.4: chain them

⁰T₃ = ⁰T₁ · ¹T₂ · ²T₃. The formulas cos(a+b) = cos a cos b − sin a sin b, and the one for sine, merge the angles:

```math
\begin{aligned}
x_E&=L_1c_1+L_2c_{12}+L_3c_{123}\\
y_E&=L_1s_1+L_2s_{12}+L_3s_{123}\\
\varphi_E&=\theta_1+\theta_2+\theta_3
\end{aligned}
```

This is the **MGD**. It is the same as our shortcut, so the two methods confirm each other. φ is the direction in which the instrument points.

## Q2.5: a full example by hand

θ = (30°, 45°, −30°). First the running sums: **30°, 75°, 45°**.

| Bar | Length | cos | sin | x part | y part |
|---|---|---|---|---|---|
| 1 | 0.40 | 0.8660 | 0.5000 | 0.3464 | 0.2000 |
| 2 | 0.30 | 0.2588 | 0.9659 | 0.0776 | 0.2898 |
| 3 | 0.20 | 0.7071 | 0.7071 | 0.1414 | 0.1414 |
| **Sum** | | | | **0.5655** | **0.6312** |

(Sums use unrounded values.) Result: E = (0.5655, 0.6312) m, pointing at 45°.

> Classic mistake: using cos θ2 instead of cos(θ1 + θ2). The bar's direction depends on **all** the joints before it.

## Q2.6: sanity checks without a calculator

- (0, 0, 0): straight along x. E = (0.9, 0).
- (90°, 0, 0): the same straight arm, turned up. E = (0, 0.9).
- (0, 90°, 0): the first bar along x, the other two up. E = (0.4, 0.5).

Test your formulas on easy cases like these first. If they fail here, they are wrong everywhere.

## Check yourself

Where is E for (0, 180°, 0)?

<details><summary>Answer</summary>

Bars 2 and 3 fold back: x = 0.4 − 0.3 − 0.2 = −0.1, y = 0.

</details>

Previous: [Homogeneous transformations](03_homogeneous_transforms.md) · [Contents](README.md) · Next: [The Simscape model](05_simscape_model.md)
