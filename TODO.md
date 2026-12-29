# What each member still has to do

The calculations, the script, the MuJoCo simulation and a first version of the report are done.
**The Simscape part is not done**, because it needs MATLAB. Follow these steps in order.

> The lab sheet says the work is individual (or in pairs if the teacher allows it), and that copied code, models and analyses are penalised.
> Use this repository to understand and to check your results. Build your own models and write your own text.

## 1. Understand the project

- [ ] Read the [explanation pages](https://github.com/70rn4d0/robotics_tp/blob/explanation/explanation/README.md). Short on time? Read pages 1, 3, 4 and 6.

## 2. Install MATLAB

- [ ] Follow [`INSTALL.md`](INSTALL.md). You need MATLAB, Simulink, Simscape and Simscape Multibody.
- [ ] Use a university licence or computer, or the 30-day trial. The free MATLAB Online does not include Simscape Multibody.

## 3. Run Part 1

- [ ] Open `TP1_Robotique/` in MATLAB and type `tp1_pose`. It must finish without an error.
- [ ] Compare the results with Q1.2 to Q1.14 in the report. They came from GNU Octave, so tiny values such as 10⁻¹⁷ can differ.

## 4. Build the two Simulink models by hand

- [ ] Build `robot_RRR.slx` with [`simulink/BUILD_GUIDE.md`](simulink/BUILD_GUIDE.md) (Q2.7 to Q2.10).
- [ ] Build `robot_RRR_traj.slx` with the same guide (Q2.11 to Q2.15).
- [ ] Save both in `TP1_Robotique/`.

Optional: `tools/build_models.m` builds reference models to compare with yours. It has never been run in real MATLAB, so it may stop with an error. The sheet asks for models built by hand, so do not hand these in.

## 5. Write down the Simscape values

| Question | What to record | Expected |
|---|---|---|
| Q2.8 | x and y of the tip, for the 4 configurations | (0.5655, 0.6312), (0.9, 0), (0.2639, 0.8053), (0.6530, −0.2482) |
| Q2.9 | R11 and R21, configuration 1 | 0.7071 and 0.7071 |
| Q2.10 | The exact message without Mechanism Configuration, then without Solver Configuration | Probably no error for the first, an error for the second |
| Q2.11 | u, s, ds/du at 0, 2 and 4 s | (0, 0, 0), (0.5, 0.5, 1.5), (1, 1, 0) |
| Q2.12 | Maximum joint speeds | 33.75, 16.88, 5.63 °/s (absolute values) |
| Q2.13 | x and y of the tip at 0, 2 and 4 s | At 2 s: about (0.762, 0.193) with the filter |
| Q2.14 | Tip speed at 2 s, its maximum, and the maximum with Tf = 7.2 s | About 0.359, 0.360 and 0.200 m/s |
| Q2.15 | Maximum speed of joint 1 with degree 5 | About 42.2 °/s |

Write what you really read, even if it is different. Then explain the difference.

## 6. Take the screenshots

Save them in `report/captures/`:

- [ ] The complete Simulink model
- [ ] Mechanics Explorer, 3D view, configuration (30, 45, −30)
- [ ] Mechanics Explorer, top view, same configuration
- [ ] Scope: positions
- [ ] Scope: joint speeds (degree 3, then degree 5)
- [ ] Scope: tip speed
- [ ] XY Graph

## 7. Finish the report

Edit [`report/compte_rendu.md`](report/compte_rendu.md):

- [ ] Replace the MuJoCo values and figures with your Simscape ones, or keep both with clear labels. **Never present a MuJoCo value as a Simscape value.**
- [ ] Update the "Outils réellement utilisés" note at the top, and Annex B (what is missing).
- [ ] Rewrite the analyses and the conclusion in your own words, with the difficulties you really had.

## 8. Export the PDF

You need Node.js and Chrome or Edge.

```bash
cd tools/pdf
npm install
node build_pdf.mjs --nom "First Last" --groupe "G1" --date "12/01/2027"
```

The result is `report/compte_rendu_personnel.pdf`. Git ignores it, so your name stays off the public repository.

- [ ] Check that the report has 10 pages or fewer, without the annexes.

## 9. Hand it in

The deadline is one week after the Part 2 session.

- [ ] The report PDF
- [ ] `tp1_pose.m`
- [ ] `robot_RRR.slx` and `robot_RRR_traj.slx`
