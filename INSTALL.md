# Installing MATLAB and running the project

From nothing to a moving robot. MathWorks pages were checked in December 2026; details may change.

## 1. Which option do you need?

| What you want to run | Products needed |
|---|---|
| Part 1, `tp1_pose.m` | MATLAB only |
| Part 2, the robot | MATLAB + **Simulink** + **Simscape** + **Simscape Multibody** |

| Option | Cost | Part 1 | Part 2 |
|---|---|---|---|
| **University licence** | free if your school has one | yes | yes, if the licence includes the four products |
| **[30-day trial](https://www.mathworks.com/campaigns/products/trials.html)** | free | yes | yes |
| **[MATLAB Online basic](https://www.mathworks.com/products/matlab-online/matlab-online-versions.html)** | free, 20 h per month | yes | **no**, Simscape Multibody is not included |
| **[GNU Octave](https://octave.org/download)** | free | yes | **no**, there is no Simulink |

**Advice:** try the university licence first. If your school has none, use the trial. Start it only when you are ready to work, because it lasts 30 days.

## 2. Check for a university licence

1. Create a [MathWorks account](https://www.mathworks.com/mwaccount/register) with your **university email address**.
2. Open the [Campus-Wide Access page](https://www.mathworks.com/academia/tah-support-program/eligibility.html) and click **Get MATLAB**.
3. If your school has access, you can download MATLAB directly. If not, ask your teacher or IT department, or take the trial.

## 3. Check your computer (Windows)

| | Minimum | Recommended |
|---|---|---|
| System | Windows 10 (22H2) or Windows 11 (24H2 or later) | Windows 11 |
| RAM | 8 GB | 16 GB |
| Free disk | 5 to 8 GB for a typical installation | SSD |

This is for release R2026b. See the [full requirements](https://www.mathworks.com/support/requirements/matlab-system-requirements.html), also for macOS and Linux. The lab needs R2019b or later.

## 4. Install

1. Sign in at [mathworks.com/downloads](https://www.mathworks.com/downloads) and download the installer.
2. Double-click it and follow the prompts. Sign in with the same account.
3. If you are asked which products to install, tick **MATLAB, Simulink, Simscape, Simscape Multibody**.
4. Wait for the end, then start MATLAB.

**A product is missing?** In MATLAB: **Home → Add-Ons → Get Add-Ons**, search for its name, and install it.

## 5. Check the installation

Type this in the MATLAB *Command Window*:

```matlab
ver
```

The list must contain Simulink, Simscape and Simscape Multibody. Then type:

```matlab
sm_lib
```

A library window with the robot blocks should open. If it does, you are ready.

## 6. Get the project

With Git:

```bash
git clone https://github.com/70rn4d0/robotics_tp.git
```

Without Git: on the GitHub page, click **Code → Download ZIP**, then extract it.

## 7. Run Part 1

1. In MATLAB, use the folder bar at the top to open `robotics_tp/TP1_Robotique`.
2. Type `tp1_pose` and press Enter.

You should see `det(R) = 1`, `angle(a,b) = 22.06 deg` and, at the end, `profondeur = 0.3000 m`.

To run one part only, open the file, click inside a section and press **Ctrl+Enter**. Run the first section before the others.

**With Octave:** open a terminal in `TP1_Robotique` and type `octave tp1_pose.m`.

## 8. Run Part 2

### By hand (what the lab asks)

Follow [`simulink/BUILD_GUIDE.md`](simulink/BUILD_GUIDE.md). The lab sheet plans about 1 h for the robot and 45 min for the trajectory.

### With the script (to compare with your model)

In MATLAB, open the `robotics_tp/tools` folder and type:

```matlab
build_models
```

It is designed to:

- create `robot_RRR.slx` and `robot_RRR_traj.slx` in `TP1_Robotique/`,
- write the Simscape measurements to `report/mesures_simscape.md`,
- save the diagrams and curves to `report/captures/`.

It never overwrites an existing model: move or rename yours first.

> **Status: not yet run in MATLAB.** The logic was tested with simulated Simulink functions only.
> MathWorks does not document the internal names of some block settings. If one is wrong for your version, the script stops and lists the available names.

### Open and run a model

1. Double-click the `.slx` file in MATLAB.
2. Click **Run** (or press Ctrl+T).
3. The **Mechanics Explorer** window (*Multibody Explorer* in recent versions) shows the robot in 3D. Use the view buttons for the top view.

## 9. Problems

| Message or symptom | Solution |
|---|---|
| `Unrecognized function or variable 'tp1_pose'` | MATLAB is in the wrong folder, see step 7 |
| `Unrecognized function or variable 'Rz'` | Run the first section of the script |
| `Unrecognized function or variable 'sm_lib'` | Simscape Multibody is missing, see step 4 |
| A licence error when opening a block | Your licence does not include that product |
| The `.slx` was created in a newer version | Use the same or a newer version, or ask for a copy made with *Export to Previous Version* |
| The 3D window does not open | In *Model Settings → Simscape Multibody → Explorer*, tick the option that opens it on simulation |
