"""Simulates the RRR arm in MuJoCo, a free multibody engine.

This is a second, independent route to compare with the analytical model on a
computer without MATLAB. It is NOT Simscape: report these values as MuJoCo values.

The arm uses the link sizes and offsets of the lab sheet. As in the Simulink
model, the joint motion is imposed: the reference goes through the second-order
0.01 s filter of step 16, here modelled as 1/(0.01 s + 1)^2.

Usage:  pip install -r requirements.txt  &&  python simulate_mujoco.py
Writes: ../report/mesures_mujoco.md and ../figures/mujoco_*.png
"""
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import mujoco
import numpy as np

ROOT = Path(__file__).resolve().parent.parent
L = np.array([0.40, 0.30, 0.20])
QA, QB = np.array([30.0, 45.0, -30.0]), np.array([-60.0, 90.0, -45.0])
CONFIGS = [(30, 45, -30), (0, 0, 0), (90, -45, 30), (-60, 90, -45)]
S3, S5 = np.poly1d([-2, 3, 0, 0]), np.poly1d([6, -15, 10, 0, 0, 0])
TAU, H, SUB = 0.01, 1e-3, 10
COL = ["#0b245b", "#008655", "#8a94ad"]

XML = """
<mujoco>
  <option gravity="0 0 -9.81"/>
  <visual><global offwidth="1200" offheight="900"/><headlight ambient=".35 .35 .35" diffuse=".35 .35 .35" specular="0 0 0"/></visual>
  <asset>
    <texture name="sky" type="skybox" builtin="flat" rgb1="1 1 1" rgb2="1 1 1" width="64" height="64"/>
    <texture name="g" type="2d" builtin="checker" rgb1=".93 .94 .96" rgb2=".86 .88 .92" width="256" height="256"/>
    <material name="g" texture="g" texrepeat="10 10" texuniform="true"/>
  </asset>
  <worldbody>
    <light directional="true" castshadow="false" pos="0 0 3" dir=".3 .3 -1" diffuse=".35 .35 .35" specular="0 0 0"/>
    <geom type="plane" size="1.5 1.5 .01" pos="0 0 -.06" material="g" contype="0" conaffinity="0"/>
    <body><joint name="J1" axis="0 0 1"/>
      <geom type="box" pos=".20 0 0" size=".20 .02 .02" rgba=".04 .14 .36 1" contype="0" conaffinity="0"/>
      <body pos=".40 0 0"><joint name="J2" axis="0 0 1"/>
        <geom type="box" pos=".15 0 0" size=".15 .02 .02" rgba="0 .53 .33 1" contype="0" conaffinity="0"/>
        <body pos=".30 0 0"><joint name="J3" axis="0 0 1"/>
          <geom type="box" pos=".10 0 0" size=".10 .02 .02" rgba=".54 .58 .68 1" contype="0" conaffinity="0"/>
          <geom type="sphere" pos=".20 0 0" size=".03" rgba=".1 .75 .45 1" contype="0" conaffinity="0"/>
          <site name="E" pos=".20 0 0"/>
        </body>
      </body>
    </body>
  </worldbody>
  <sensor><framepos objtype="site" objname="E"/><framelinvel objtype="site" objname="E"/></sensor>
</mujoco>"""
model = mujoco.MjModel.from_xml_string(XML)
data = mujoco.MjData(model)


def pose(q_deg, qd_deg=(0, 0, 0)):
    """Imposes the joint state; returns tip position, tip velocity, rotation matrix."""
    data.qpos[:], data.qvel[:] = np.radians(q_deg), np.radians(qd_deg)
    mujoco.mj_forward(model, data)
    return data.sensordata[:3].copy(), data.sensordata[3:6].copy(), data.site("E").xmat.reshape(3, 3).copy()


def fk(q_deg):
    s = np.cumsum(np.radians(q_deg), -1)
    return np.stack([(L * np.cos(s)).sum(-1), (L * np.sin(s)).sum(-1)], -1)


def run(s, tf, stop):
    n = round(stop / H) + 1
    h = H / SUB
    y1, y2 = QA.copy(), QA.copy()
    t, q, qd, p, v = np.arange(n) * H, *(np.empty((n, 3)) for _ in range(4))
    for k in range(n):
        q[k], qd[k] = y2, (y1 - y2) / TAU
        p[k], v[k], _ = pose(q[k], qd[k])
        for j in range(SUB):
            ref = QA + s(min((t[k] + j * h) / tf, 1.0)) * (QB - QA)
            y1, y2 = y1 + h / TAU * (ref - y1), y2 + h / TAU * (y1 - y2)
    return t, q, qd, p, np.linalg.norm(v, axis=1)


def fr(x, d=4):
    return f"{x:.{d}f}".replace(".", ",").replace("-", "−")


out = ["# Mesures MuJoCo", "",
       f"Écrit par `verification/simulate_mujoco.py` (MuJoCo {mujoco.__version__}). "
       "**Ce ne sont pas des mesures Simscape.**", "",
       "## Q2.8 Configurations", "",
       "| N° | (θ1, θ2, θ3) | x MGD | y MGD | x MuJoCo | y MuJoCo | Erreur (mm) |", "|---|---|---|---|---|---|---|"]
for n, c in enumerate(CONFIGS, 1):
    a, (p, _, R) = fk(np.array(c, float)), pose(c)
    e = 1000 * np.linalg.norm(p[:2] - a)
    assert e < 1e-6, "MuJoCo and the analytical model disagree"
    out.append(f"| {n} | {c} | {fr(a[0])} | {fr(a[1])} | {fr(p[0])} | {fr(p[1])} | {e:.1e} |")
R = pose(CONFIGS[0])[2]
out += ["", f"Q2.9, configuration 1 : R11 = {fr(R[0, 0])}, R21 = {fr(R[1, 0])}, "
        f"φ = {fr(np.degrees(np.arctan2(R[1, 0], R[0, 0])), 2)}°", ""]

runs = {"Degré 3, Tf = 4 s": run(S3, 4, 5), "Degré 3, Tf = 7,2 s": run(S3, 7.2, 8.2), "Degré 5, Tf = 4 s": run(S5, 4, 5)}
PA, PB = fk(QA), fk(QB)
w = (PB - PA) / np.linalg.norm(PB - PA)
for name, (t, q, qd, p, v) in runs.items():
    out += [f"## {name}", "", "| t (s) | q1, q2, q3 (°) | x (m) | y (m) | v (m/s) |", "|---|---|---|---|---|"]
    tf = 7.2 if "7,2" in name else 4
    for tt in (0, tf / 2, tf, t[-1]):
        k = round(tt / H)
        out.append(f"| {fr(tt, 1)} | {' ; '.join(fr(x, 2) for x in q[k])} | {fr(p[k, 0])} | {fr(p[k, 1])} | {fr(v[k])} |")
    i, m = v.argmax(), round(tf / 2 / H)
    d = p[m, :2] - PA
    ideal = fk((QA + QB) / 2)
    out += ["", f"- Vitesse maximale de la pointe : {fr(v[i])} m/s à t = {fr(t[i], 2)} s",
            f"- Vitesses articulaires maximales (°/s) : {' ; '.join(fr(x, 2) for x in np.abs(qd).max(0))}",
            f"- À mi-parcours : écart au MGD sans filtre {fr(1000 * np.linalg.norm(p[m, :2] - ideal), 1)} mm, "
            f"distance à la droite {fr(abs(d[0] * w[1] - d[1] * w[0]))} m", ""]
(ROOT / "report" / "mesures_mujoco.md").write_text("\n".join(out), encoding="utf-8")
print("\n".join(out))

# ---------------------------------------------------------------- figures
plt.rcParams.update({"figure.dpi": 150, "font.size": 9, "axes.grid": True, "grid.alpha": .3,
                     "axes.spines.top": False, "axes.spines.right": False})
pose(QA)
fig, axs = plt.subplots(1, 2, figsize=(9, 3.9), layout="constrained")
with mujoco.Renderer(model, 900, 1200) as ren:
    for ax, title, az, el, dist in ((axs[0], "Vue 3D", 60, -35, 1.45), (axs[1], "Vue de dessus (x vers la droite)", 90, -90, 1.25)):
        cam = mujoco.MjvCamera()
        cam.lookat[:] = (.3, .3, 0)
        cam.azimuth, cam.elevation, cam.distance = az, el, dist
        ren.update_scene(data, cam)
        ax.imshow(ren.render()); ax.set_title(title); ax.axis("off")
fig.savefig(ROOT / "figures" / "mujoco_views.png"); plt.close(fig)

fig, axs = plt.subplots(2, 3, figsize=(10, 4.9), sharex=True, sharey="col")
for r, name in enumerate(("Degré 3, Tf = 4 s", "Degré 5, Tf = 4 s")):
    t, q, qd, p, v = runs[name]
    for i in range(3):
        axs[r, 0].plot(t, q[:, i], color=COL[i], label=f"q{i + 1}")
        axs[r, 1].plot(t, qd[:, i], color=COL[i], label=f"q{i + 1}")
    axs[r, 2].plot(t, v, color="#c2410c")
    axs[r, 2].axhline(.2, color="k", ls="--", lw=1)
    axs[r, 0].set_ylabel(name)
for a, ti in zip(axs[0], ("Positions (°)", "Vitesses articulaires (°/s)", "Vitesse de la pointe (m/s)")):
    a.set_title(ti)
for a in axs[1]:
    a.set_xlabel("t (s)")
axs[0, 1].legend(fontsize=7, loc="lower right")
axs[0, 2].text(2, .17, "limite 0,20 m/s", fontsize=7, ha="center")
fig.tight_layout(); fig.savefig(ROOT / "figures" / "mujoco_profiles.png"); plt.close(fig)

_, _, _, p, _ = runs["Degré 3, Tf = 4 s"]
fig, ax = plt.subplots(figsize=(4, 4.2))
ax.plot(p[:, 0], p[:, 1], color="#c2410c", lw=2, label="pointe E")
ax.plot(*np.c_[PA, PB], "k--", lw=1, label="droite AB")
for lab, k in (("A (0 s)", 0), ("2 s", 2000), ("B (4 s)", 4000)):
    ax.plot(*p[k, :2], "o", color="#008655"); ax.annotate(lab, p[k, :2], xytext=(7, 2), textcoords="offset points")
ax.set(xlim=(.4, .9), ylim=(-.4, .8), xlabel="x (m)", ylabel="y (m)")
ax.legend(fontsize=7, loc="upper right"); fig.tight_layout(); fig.savefig(ROOT / "figures" / "mujoco_xy.png"); plt.close(fig)
