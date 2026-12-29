# 1. Rotations (Q1.1 to Q1.5)

## The idea

Attach three arrows to a tool: its own x, y and z axes. To say how the tool is turned, say where each arrow points.

**A rotation matrix is exactly that: three columns, one per arrow.**

```math
R_z(\theta)=\begin{pmatrix}\cos\theta&-\sin\theta&0\\\sin\theta&\cos\theta&0\\0&0&1\end{pmatrix}
```

- Column 1: the x arrow now points to (cos θ, sin θ, 0).
- Column 2: the y arrow now points to (−sin θ, cos θ, 0).
- Column 3: the z arrow did not move, because we turned around it.

**Try it.** For θ = 90°, column 1 is (0, 1, 0): the x arrow now points along the old y. That is a quarter turn counter-clockwise.

The other two follow the same logic. The axis you turn around keeps its 1:

```math
R_x(\theta)=\begin{pmatrix}1&0&0\\0&c&-s\\0&s&c\end{pmatrix}\qquad
R_y(\theta)=\begin{pmatrix}c&0&s\\0&1&0\\-s&0&c\end{pmatrix}
```

> The minus sign in Ry is at the bottom left. This surprises everyone. It comes from the order of the axes: turning around y sends **z towards x**.

## Q1.1: three properties, three physical meanings

| Property | Meaning |
|---|---|
| RᵀR = I | The arrows keep length 1 and stay perpendicular. The object is not stretched or bent. |
| det R = +1 | A right hand stays a right hand. −1 would mean a mirror image. |
| R(−θ) = Rᵀ | Turning back undoes the rotation. So the inverse is just the transpose. |

The third one is very practical: no costly matrix inversion is needed.

## Q1.2: why 10⁻¹⁷ and not 0?

A computer keeps about 16 significant digits. π has infinitely many, so `pi` is slightly wrong and `cos(pi/2)` gives 6·10⁻¹⁷ instead of 0.

**Rule:** near 10⁻¹⁶, read "zero". Never test `a == b` with decimals. Test `norm(a - b) < 1e-12`.

## Q1.3 and Q1.4: which side do I multiply on?

You do two rotations in a row: 60° around z, then 30° around y. But *which* y?

| The second axis is... | Example | Rule | Result |
|---|---|---|---|
| the **moving** one (attached to the object) | a pilot tilting the plane from inside | multiply on the **right** | R = Rz · Ry |
| the **fixed** one (attached to the room) | someone turning a model plane from outside | multiply on the **left** | R′ = Ry · Rz |

Memory aid: **mobile → right, fixed → left.**

The two results differ: ‖R − R′‖ = 0.7259.

## Q1.5: order matters

**Try it with a book.** Lay it flat. Turn it 90° around the vertical axis, then flip it 90° towards you. Start again and swap the two moves. The book ends up differently.

With numbers, the vector [1; 0; 0] is sent to:

- [0.8660; 0.3536; −0.3536] with RA = Rx · Ry
- [0.8660; 0; −0.5] with RB = Ry · Rx

The two arrows are **22.06° apart**. For a surgical tool, that is a serious error.

**For a robot:** multiply the matrices in the order of the joints, from base to tool.

## Check yourself

1. What is Rz(30°) · Rz(20°)?
2. Does the order matter when both rotations are around the same axis?

<details><summary>Answers</summary>

1. Rz(50°). Around the same axis, angles add up.
2. No. This is why the flat robot of Part 2 is so simple: all its joints turn around parallel axes.

</details>

[Contents](README.md) · Next: [Orientation angles](02_orientation_angles.md)
