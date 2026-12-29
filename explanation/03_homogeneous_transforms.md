# 3. Homogeneous transformations (Q1.10 to Q1.14)

## The idea

A pose is a rotation R **and** a position t. To move a point from tool coordinates to base coordinates:

```math
p_{base}=R\,p_{tool}+t
```

One product and one sum. With several frames in a row, this becomes messy. The trick is to pack everything in a 4×4 matrix and add a 1 under each point:

```math
\begin{pmatrix}p_{base}\\1\end{pmatrix}=\underbrace{\begin{pmatrix}R&t\\0&1\end{pmatrix}}_{T}\begin{pmatrix}p_{tool}\\1\end{pmatrix}
```

Now everything is a product, and frames chain like dominoes: ᵇT_c = ᵇT_e · ᵉT_c. The neighbouring letters (e, e) must match.

## The pose used in the lab

```math
{}^bT_e=\begin{pmatrix}0&-1&0&0.25\\1&0&0&0.15\\0&0&1&0.40\\0&0&0&1\end{pmatrix}
```

Read it column by column: the tool x axis points along base y, the tool y axis along base −x, z is unchanged, and the tool sits at (0.25, 0.15, 0.40) m. So it is a 90° turn around z, which is the answer to Q1.11.

## Q1.10: going backwards

Undo p_base = R p_tool + t. First remove t, then turn back:

```math
p_{tool}=R^T(p_{base}-t)=R^Tp_{base}-R^Tt
\quad\Rightarrow\quad
T^{-1}=\begin{pmatrix}R^T&-R^Tt\\0&1\end{pmatrix}
```

> Classic mistake: writing −t instead of −Rᵀt. The shift must be expressed in the tool's own axes.

**Why not just use `inv`?** The formula is cheaper, does not divide, and keeps the last row exactly [0 0 0 1].

## Q1.12: turning around the base or around the tool

Rotate by 30° around y.

| Around | Product | New position |
|---|---|---|
| the **base** y axis | T_rot · T | (0.4165, 0.15, 0.2214): it moved |
| the **tool** y axis | T · T_rot | (0.25, 0.15, 0.40): it did not move |

**Picture it.** Turning around the base is like riding a merry-go-round: you travel along an arc. Turning around yourself is like spinning on the spot: you stay in place, only your direction changes.

It is the same rule as before: fixed → left, mobile → right.

## Q1.13: the same point in two languages

- P = (0.05, 0, 0.10) in the tool. 5 cm along tool x means 5 cm along base **y**. So P in the base = (0.25, 0.15 + 0.05, 0.40 + 0.10) = **(0.25, 0.20, 0.50)**.
- Q = (0.30, 0.15, 0.40) in the base. It is 5 cm from the tool along base x, which is tool −y. So Q in the tool = **(0, −0.05, 0)**.

Always do this quick mental check. It catches most mistakes.

## Q1.14: a camera on the tool

The endoscope camera sits 12 cm along the tool z axis, then is turned 90° around x. It looks along its own z axis.

```mermaid
flowchart LR
  B[Base] -->|"bTe"| E[Tool] -->|"eTc"| C[Camera] -->|"z axis"| M((Target M))
```

**Step 1. Chain the frames:**

```math
{}^bT_c={}^bT_e\,{}^eT_c=\begin{pmatrix}0&0&1&0.25\\1&0&0&0.15\\0&1&0&0.52\\0&0&0&1\end{pmatrix}
```

Third column = (1, 0, 0): **the camera looks along base x**. Its position is (0.25, 0.15, 0.52), 12 cm above the tool.

**Step 2. Where is the target seen from the camera?** M = (0.55, 0.15, 0.52) in the base. Apply the inverse and get **(0, 0, 0.30)**.

- x = 0 and y = 0: the target is in the exact centre of the image.
- z = 0.30: it is 30 cm away.

**Step 3. Is there a singularity?** RPY = (90°, 0°, 90°), so cos θ = 1. No.

**Link with Part 2.** The flat robot only turns around z. So roll and pitch are always 0 and yaw is the total angle. The RPY singularity can never happen for it.

## Check yourself

You know ᵇT_e and ᵇT_m (the pose of a target). How do you get the target seen from the tool?

<details><summary>Answer</summary>

ᵉT_m = (ᵇT_e)⁻¹ · ᵇT_m. Dominoes: e→b, then b→m.

</details>

Previous: [Orientation angles](02_orientation_angles.md) · [Contents](README.md) · Next: [DH and the forward model](04_dh_forward_model.md)
