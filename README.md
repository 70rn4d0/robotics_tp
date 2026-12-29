# Medical Robotics TP1: pose, transformations and a planar RRR robot

A flat robot arm with three rotating joints (RRR) holds a surgical instrument.
This project answers two questions:

1. How do we describe where the tool is and which way it points? (Part 1, MATLAB)
2. Given the three joint angles, where does the tool end up, and how do we move it smoothly? (Part 2, paper and Simulink)

![The four test configurations](figures/configurations.png)

## Two branches

| Branch | Content |
|---|---|
| `main` | The project: script, report, build guide, checks |
| [`explanation`](https://github.com/70rn4d0/robotics_tp/tree/explanation) | The same project plus a detailed, beginner-friendly explanation of every part |

**New to robotics? Start with the [`explanation`](https://github.com/70rn4d0/robotics_tp/blob/explanation/explanation/README.md) branch.**

## Files

| Path | What it is |
|---|---|
| `TP1_Robotique/tp1_pose.m` | Part 1, the single MATLAB script (Q1.2 to Q1.14) |
| `simulink/BUILD_GUIDE.md` | How to build `robot_RRR.slx` and `robot_RRR_traj.slx` by hand |
| `report/compte_rendu.md` | Report draft in French, Q1.1 to Q2.21 |
| `report/captures/` | Put your Simulink screenshots here |
| `verification/verify.py` | Independent check of the Part 2 numbers, also draws the figures |
| `figures/` | Computed figures (not Simscape captures) |

## Status

- [x] Part 1 script, run without error in GNU Octave 9.2
- [x] Part 2 analytical results, checked against the control values of the lab sheet
- [ ] `robot_RRR.slx` and `robot_RRR_traj.slx`, to be built in Simulink with the guide
- [ ] Simscape measurements and screenshots, marked `À COMPLÉTER` in the report

## Run it

**Part 1.** Open MATLAB in `TP1_Robotique/` and run:

```matlab
tp1_pose
```

**Part 2 models.** You need Simulink and Simscape Multibody. Follow [`simulink/BUILD_GUIDE.md`](simulink/BUILD_GUIDE.md).

**Checks (optional, no MATLAB needed).**

```bash
cd verification
pip install -r requirements.txt
python verify.py
```

## Main results

| Config (θ1, θ2, θ3) | x (m) | y (m) | φ | reach r (m) |
|---|---|---|---|---|
| (30°, 45°, −30°) | 0.5655 | 0.6312 | 45° | 0.8475 |
| (0°, 0°, 0°) | 0.9000 | 0 | 0° | 0.9000 |
| (90°, −45°, 30°) | 0.2639 | 0.8053 | 75° | 0.8475 |
| (−60°, 90°, −45°) | 0.6530 | −0.2482 | −15° | 0.6986 |

For the 4 s move, the tip peaks at 0.360 m/s. Staying under the 0.20 m/s safety limit takes about 7.2 s.
