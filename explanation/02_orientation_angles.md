# 2. Orientation angles (Q1.6 to Q1.9)

## The idea

A rotation matrix has 9 numbers, but only 3 are really free. Humans prefer 3 angles. Two popular recipes:

| Recipe | Formula | Typical use |
|---|---|---|
| **RPY** (roll φ, pitch θ, yaw ψ) | Rz(ψ) · Ry(θ) · Rx(φ) | planes, boats, tools |
| **ZYZ** (α, β, γ) | Rz(α) · Ry(β) · Rz(γ) | robot wrists |

Angles → matrix is easy: multiply. Matrix → angles is the interesting direction.

## First, what is atan2?

`atan(y/x)` cannot tell (1, 1) from (−1, −1): both give 1. It also fails when x = 0.
`atan2(y, x)` looks at both signs and gives the right angle all around the circle.

> The **y comes first**: `atan2(y, x)`.

## Q1.6: where the RPY formulas come from

Multiply the three matrices. These five entries are all we need:

```math
R=\begin{pmatrix}c_\psi c_\theta&\cdot&\cdot\\s_\psi c_\theta&\cdot&\cdot\\-s_\theta&c_\theta s_\phi&c_\theta c_\phi\end{pmatrix}
```

**Pitch θ.** The bottom left entry is −sin θ, so sin θ = −R31. That explains the minus sign.
For the cosine, use R32² + R33² = cos²θ (sin²φ + cos²φ) = cos²θ. So the square root is |cos θ|.

```math
\theta=\mathrm{atan2}\left(-R_{31},\ \sqrt{R_{32}^2+R_{33}^2}\right)
```

**Roll φ.** R32 / R33 = sin φ / cos φ, because cos θ cancels: φ = atan2(R32, R33).

**Yaw ψ.** Same trick: ψ = atan2(R21, R11).

**Two consequences:**

- The root is never negative, so θ always comes out between −90° and 90°.
- We cancelled cos θ. That is forbidden when cos θ = 0. Remember this for Q1.9.

## Q1.7 and Q1.8: the round trip

The test: angles → matrix → angles. Do we get the same ones back?

| Recipe | Start | Found |
|---|---|---|
| RPY | (20°, −40°, 110°) | (20°, −40°, 110°) |
| ZYZ | (30°, 60°, −45°) | (30°, 60°, −45°) |

Yes, up to about 10⁻¹⁵.

What if you start with θ = 120°? You get *different* angles that give the *same* matrix. This is why Q1.8 rebuilds a matrix R2 and compares matrices: that test is always valid.

## Q1.9: the singularity

Take R = Ry(90°). Pitch is 90°, so cos θ = 0, and R11, R21, R32 and R33 are all zero. The formulas become atan2(0, 0): no information.

**See it.** Point your arm forward, like a plane. Roll turns it around its length. Yaw turns it left or right. Now pitch the arm to vertical. Roll and yaw now turn around **the same vertical line**. Two controls, one effect.

**Prove it.** With θ = 90° the matrix becomes:

```math
R=\begin{pmatrix}0&\sin(\phi-\psi)&\cos(\phi-\psi)\\0&\cos(\phi-\psi)&-\sin(\phi-\psi)\\-1&0&0\end{pmatrix}
```

Only the difference φ − ψ appears. So (30°, 30°), (60°, 60°) and (0°, 0°) all give the same matrix. There are infinitely many answers.

**A trap:** MATLAB does not complain. `atan2(0,0)` returns 0, so you get (0°, 90°, 0°). It looks normal, but it is only one answer among infinitely many. If a value is 10⁻¹⁷ instead of 0, you may even get a random-looking angle.

**Why it is dangerous:** near a singularity, a tiny change of tool orientation can require a huge, fast joint motion. Next to a patient, that is unacceptable. Robots avoid these zones or use other representations, such as quaternions.

**Is ZYZ better?** For this matrix, yes: it gives (0, 90°, 0) without trouble. But ZYZ has its own singularity, at β = 0° or 180°. Every 3-angle recipe has one somewhere.

## Check yourself

Is the identity matrix (no rotation) singular for RPY? For ZYZ?

<details><summary>Answer</summary>

RPY: no, θ = 0 and cos θ = 1. ZYZ: yes, β = 0, so α and γ turn around the same axis.

</details>

Previous: [Rotations](01_rotations.md) · [Contents](README.md) · Next: [Homogeneous transformations](03_homogeneous_transforms.md)
