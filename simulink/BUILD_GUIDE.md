# Building the two Simulink models

The lab asks for both models to be built graphically, without a script.
Save them in `TP1_Robotique/`. Menu labels can differ slightly between MATLAB versions.

Nothing installed yet? See [`INSTALL.md`](../INSTALL.md). Check your installation first: type `ver` in MATLAB and look for **Simulink**, **Simscape** and **Simscape Multibody**.

## Model 1: `robot_RRR.slx`

```mermaid
flowchart LR
  W[World Frame] --> J1[Revolute J1] --> B1[RT_1b 0.40 m] --> J2[Revolute J2] --> B2[RT_2b 0.30 m] --> J3[Revolute J3] --> B3[RT_3b 0.20 m] --> E((Sphere E))
  MC[Mechanism Configuration] --- W
  SC[Solver Configuration] --- W
  J1 --> A1[RT_1a 0.20 m] --> K1[Brick_1]
  J2 --> A2[RT_2a 0.15 m] --> K2[Brick_2]
  J3 --> A3[RT_3a 0.10 m] --> K3[Brick_3]
  W -->|port B| TS[Transform Sensor]
  B3 -->|port F| TS
```

1. **Base.** Connect World Frame, Mechanism Configuration (gravity `[0 0 -9.81]`) and Solver Configuration on one line.
2. **Joints J1, J2, J3** (Revolute Joint). In *Z Revolute Primitive*: Actuation → Motion = **Provided by Input**, and Sensing → **Position** ticked. If the block also has a Torque setting, use **Automatically Computed**.
3. **Links.** All Rigid Transforms use Translation = Standard Axis, **+X**, and Rotation = None.

   | Link | RT_ia offset | Brick dimensions (m) | RT_ib offset | Colour |
   |---|---|---|---|---|
   | 1 | 0.20 m | `[0.4 0.04 0.04]` | 0.40 m | navy |
   | 2 | 0.15 m | `[0.3 0.04 0.04]` | 0.30 m | green |
   | 3 | 0.10 m | `[0.2 0.04 0.04]` | 0.20 m | grey |

   Both `RT_ia` and `RT_ib` start from port **F of the joint**. Do not chain them one after the other.
4. **Chain.** F of RT_1b → B of J2, and F of RT_2b → B of J3.
5. **Tip.** Spherical Solid (*Sphere Solid* in the lab sheet, radius 0.015 m) on port F of RT_3b.
6. **Inputs.** Three Constant blocks (`30`, `45`, `-30`), each through a Simulink-PS Converter with unit **deg**, into q of J1, J2, J3. If the simulation complains about missing input derivatives, set *Filtering and derivatives* to **Zero derivatives (piecewise constant)**: the angles are constant here.
7. **Measurement.** Transform Sensor: B to the World Frame line, F to port F of RT_3b. Tick Translation (X, Y, Z or Position) and Rotation matrix, measured in **World**. Then PS-Simulink Converter → Display (format long). If x, y and z are separate ports, use one converter each.
8. **Solver.** Stop time `1`, Variable-step, `ode23t`, Max step size `0.01`. Run with Ctrl+T.

**Expected:** x = 0.5655 m, y = 0.6312 m, z = 0, R11 = R21 = 0.7071.

Then change the three constants for the other configurations and note the results:

| Constants | x | y |
|---|---|---|
| 0, 0, 0 | 0.9000 | 0 |
| 90, −45, 30 | 0.2639 | 0.8053 |
| −60, 90, −45 | 0.6530 | −0.2482 |

## Model 2: `robot_RRR_traj.slx`

Use *Save As* on model 1, then delete the three Constant blocks.

```mermaid
flowchart LR
  C[Clock] --> G[Gain 0.25] --> S[Saturation 0..1] --> P["s(u): [-2 3 0 0]"] --> K["Gain [-90 45 -15] element-wise"] --> A((Sum))
  Q["Constant [30 45 -30]"] --> A --> D[Demux 3] --> X["Simulink-PS (deg) x3"] --> J[J1, J2, J3]
  S --> DP["ds/du: [-6 6 0]"]
```

1. Build the chain above. Set the vector Gain to **Element-wise (K.\*u)**.
2. In each Simulink-PS Converter, *Input Handling*: **Filter input, derivatives calculated**, **Second-order**, time constant `0.01` s.
3. Tick Sensing → Position and Velocity on the three joints.
4. Add the scopes:

   | Scope | Signals | Unit |
   |---|---|---|
   | Time law | u, s, ds/du | none |
   | Positions | q of J1, J2, J3 through a Mux | deg |
   | Vitesses | w of J1, J2, J3 through a Mux | deg/s |
   | XY Graph | x and y of the tip, axes x 0.4..0.9, y −0.4..0.8 | m |
   | Vitesse pointe | velocity → Dot Product with itself → Sqrt | m/s |

5. Stop time `5`, same solver. Run.

**Expected**

| Time | u | s | ds/du | tip (x, y) |
|---|---|---|---|---|
| 0 s | 0 | 0 | 0 | (0.5655, 0.6312) |
| 2 s | 0.5 | 0.5 | 1.5 | (0.7622, 0.1862) |
| 4 s | 1 | 1 | 0 | (0.6530, −0.2482) |

Tip speed: about 0.358 m/s at 2 s, maximum about 0.360 m/s at 1.88 s.

> **A gap of about 7 mm at t = 2 s is normal.** The 0.01 s second-order filter delays the command by about 0.02 s.
> At 33.75 °/s, joint 1 is then about 0.7° late. The gap nearly vanishes at the end, when the robot stops.
> This is an estimate from a simple model of the filter. Report what you actually measure.

**Two more runs**

- Q2.14: Gain `1/7.2`, Stop time `9`. The maximum tip speed should be just under 0.20 m/s.
- Q2.15: Gain back to `0.25`, polynomials `[6 -15 10 0 0 0]` and `[30 -60 30 0 0]`.

## Screenshots for the report

Save them in `report/captures/`:

- [ ] full model 1
- [ ] Mechanics Explorer, 3D view and top view, reference configuration
- [ ] scopes Positions, Vitesses, Vitesse pointe
- [ ] XY Graph

## If it does not work

| Symptom | Likely cause |
|---|---|
| Error about a missing Solver Configuration | The block is absent or not connected to the network |
| Error about missing input derivatives | Step 2 of model 2 was not done in all three converters |
| The robot is in a strange pose | A converter is in rad instead of deg |
| Links are detached or too long | RT_ia and RT_ib are chained instead of both starting from F of the joint |
| Tip position is wrong, robot looks right | Transform Sensor ports B and F are swapped, or it is not measured in World |
| The Gain output has the wrong size | The vector Gain is not set to element-wise |
