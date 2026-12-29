"""Independent check of the Part 2 results, without MATLAB.

Computes the forward kinematics two ways (DH matrix product and closed form),
checks the trajectory by numerical differentiation, compares with the control
values of the lab sheet (annexe D), and writes the figures to ../figures.

These are analytical results. They do not replace the Simscape measurements.

Usage:  pip install -r requirements.txt  &&  python verify.py
"""
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np

L = np.array([0.40, 0.30, 0.20])
QA = np.array([30.0, 45.0, -30.0])
QB = np.array([-60.0, 90.0, -45.0])
TF = 4.0
CONFIGS = [(30, 45, -30), (0, 0, 0), (90, -45, 30), (-60, 90, -45)]
FIG = Path(__file__).resolve().parent.parent / "figures"
failures = 0


def dh(theta, a, d=0.0, alpha=0.0):
    c, s, ca, sa = np.cos(theta), np.sin(theta), np.cos(alpha), np.sin(alpha)
    return np.array([[c, -s * ca, s * sa, a * c],
                     [s, c * ca, -c * sa, a * s],
                     [0, sa, ca, d],
                     [0, 0, 0, 1]])


def fk_dh(q_deg):
    T = np.eye(4)
    for q, a in zip(np.radians(q_deg), L):
        T = T @ dh(q, a)
    return T


def fk(q_deg):
    """Closed form; accepts (..., 3) and returns (..., 2)."""
    sig = np.cumsum(np.radians(q_deg), axis=-1)
    return np.stack([(L * np.cos(sig)).sum(-1), (L * np.sin(sig)).sum(-1)], -1)


def check(name, value, expected, tol):
    global failures
    ok = np.allclose(value, expected, atol=tol, rtol=0)
    failures += not ok
    print(f"  [{'OK' if ok else 'FAIL'}] {name}: {np.round(value, 4)}  (sheet: {expected})")


def tip_speed(q_deg, qd_deg):
    sig, sd = np.cumsum(np.radians(q_deg), -1), np.cumsum(np.radians(qd_deg), -1)
    return np.hypot((L * np.sin(sig) * sd).sum(-1), (L * np.cos(sig) * sd).sum(-1))


S3 = np.poly1d([-2, 3, 0, 0])
S5 = np.poly1d([6, -15, 10, 0, 0, 0])


def traj(s, tf, n=40001):
    t = np.linspace(0, tf, n)
    u = t / tf
    dq = QB - QA
    return t, QA + s(u)[:, None] * dq, s.deriv()(u)[:, None] * dq / tf


print("Q2.5 / Q2.8 / Q2.16 - forward kinematics")
sheet = [(0.5655, 0.6312, 0.8475), (0.9, 0, 0.9), (0.2639, 0.8053, 0.8475), (0.6530, -0.2482, 0.6986)]
for q, ref in zip(CONFIGS, sheet):
    T, p = fk_dh(q), fk(np.array(q, float))
    assert np.allclose(T[:2, 3], p)                       # two independent routes
    assert np.isclose(np.degrees(np.arctan2(T[1, 0], T[0, 0])), sum(q))
    _, t2, t3 = np.radians(q)
    r = np.sqrt((L**2).sum() + 2 * L[0] * L[1] * np.cos(t2)
                + 2 * L[0] * L[2] * np.cos(t2 + t3) + 2 * L[1] * L[2] * np.cos(t3))
    assert np.isclose(r, np.hypot(*p))
    check(f"{q} x, y, r", np.array([*p, r]), ref, 1e-4)

print("Q2.6 - geometric cases")
for q, ref in [((0, 0, 0), (0.9, 0)), ((90, 0, 0), (0, 0.9)), ((0, 90, 0), (0.4, 0.5))]:
    check(str(q), fk(np.array(q, float)), ref, 1e-9)

print("Q2.17 - workspace")
rmax, rmin = L.sum(), max(0, 2 * L.max() - L.sum())
print(f"  rmax = {rmax:.2f} m, rmin = {rmin:.2f} m, area = {np.pi * (rmax**2 - rmin**2):.4f} m^2")

print("Q2.18 - tip on the first axis")
c2 = (L[2]**2 - L[0]**2 - L[1]**2) / (2 * L[0] * L[1])
t2 = np.degrees(np.arccos(c2))
p2 = L[0] * np.exp(1j * 0) + L[1] * np.exp(1j * np.radians(t2))   # O2 for theta1 = 0
t3 = (np.degrees(np.angle(-p2)) - t2 + 180) % 360 - 180           # link 3 points back to O0
check("theta2, theta3", np.array([t2, t3]), (151.0, 75.5), 0.1)
check("tip", fk(np.array([0, t2, t3])), (0, 0), 1e-12)

print("Q2.19 - trajectory, positions")
PA, PB = fk(QA), fk(QB)
chord = np.linalg.norm(PB - PA)
check("chord length", chord, 0.884, 1e-3)
print(f"  mean chord speed = {chord / TF:.4f} m/s")
qm = (QA + QB) / 2
pm = fk(qm)
check("q(2 s)", qm, (-15, 67.5, -37.5), 1e-9)
check("tip(2 s)", pm, (0.7622, 0.1862), 1e-4)
w = (PB - PA) / chord


def dist(p):
    d = p - PA
    return np.abs(d[..., 0] * w[1] - d[..., 1] * w[0])


check("distance to chord at 2 s", dist(pm), 0.15, 5e-3)

print("Q2.20 / Q2.14 / Q2.15 - trajectory, speeds")
for name, s in (("degree 3", S3), ("degree 5", S5)):
    t, q, qd = traj(s, TF)
    v = tip_speed(q, qd)
    p = fk(q)
    vnum = np.hypot(*np.gradient(p, t, axis=0).T)          # numerical derivative
    assert np.max(np.abs(v - vnum)) < 1e-4
    i = v.argmax()
    qdd0 = s.deriv(2)(0) * (QB - QA) / TF**2
    print(f"  {name}: max joint speeds {np.round(np.abs(qd).max(0), 3)} deg/s, "
          f"start accel {np.round(qdd0, 3)} deg/s^2, "
          f"peak accel {np.round(np.abs(s.deriv(2)(np.linspace(0, 1, 100001))).max() * np.abs(QB - QA) / TF**2, 2)}")
    print(f"     tip speed at 2 s = {v[len(t) // 2]:.4f}, max = {v[i]:.4f} m/s at t = {t[i]:.3f} s, "
          f"Tf_min = {TF * v[i] / 0.20:.3f} s")
    tf = TF * v[i] / 0.20
    _, q2, qd2 = traj(s, tf)
    print(f"     with Tf = Tf_min, max tip speed = {tip_speed(q2, qd2).max():.4f} m/s")
    if s is S3:
        check("tip speed at 2 s", v[len(t) // 2], 0.358, 1e-3)
        check("max joint speeds", np.abs(qd).max(0), (33.75, 16.88, 5.63), 1e-2)
        print(f"     x range {p[:, 0].min():.3f}..{p[:, 0].max():.3f}, y range {p[:, 1].min():.3f}..{p[:, 1].max():.3f}, "
              f"max distance to chord {dist(p).max():.4f} m")
    else:
        check("max speed of q1", np.abs(qd).max(0)[0], 42.2, 0.05)

print("Step 16 - effect of the converter filter, modelled as 1/(0.01 s + 1)^2")
h, tau = 1e-4, 0.01
t = np.arange(0, 5 + h, h)
ref = QA + S3(np.clip(t / TF, 0, 1))[:, None] * (QB - QA)
y1, y2, out = QA.copy(), QA.copy(), np.empty_like(ref)
for k in range(len(t)):
    out[k] = y2
    y1, y2 = y1 + h / tau * (ref[k] - y1), y2 + h / tau * (y1 - y2)
k = round(2 / h)
print(f"  at 2 s: q1 lags by {abs(out[k] - ref[k])[0]:.3f} deg, tip filtered {np.round(fk(out[k]), 4)}, "
      f"offset {1000 * np.linalg.norm(fk(out[k]) - fk(ref[k])):.1f} mm")
k = round(4 / h)
print(f"  at 4 s: offset {1000 * np.linalg.norm(fk(out[k]) - fk(ref[k])):.3f} mm")

# ---------------------------------------------------------------- figures
FIG.mkdir(exist_ok=True)
plt.rcParams.update({"figure.dpi": 130, "axes.grid": True, "grid.alpha": 0.3, "font.size": 9,
                     "axes.spines.top": False, "axes.spines.right": False})
LINK = ["#0b245b", "#008655", "#8a94ad"]


def joints(q):
    sig = np.cumsum(np.radians(q))
    return np.vstack([[0, 0], np.cumsum(np.c_[L * np.cos(sig), L * np.sin(sig)], 0)])


def draw(ax, q, alpha=1.0):
    J = joints(q)
    for i in range(3):
        ax.plot(*J[i:i + 2].T, color=LINK[i], lw=5, alpha=alpha, solid_capstyle="round")
    ax.plot(*J[:3].T, "o", color="white", mec="black", ms=7, alpha=alpha)
    ax.plot(*J[3], "o", color="#008655", ms=8, alpha=alpha)
    return J


fig, axs = plt.subplots(1, 4, figsize=(13, 3.7), sharex=True, sharey=True)
for n, (ax, q) in enumerate(zip(axs, CONFIGS), 1):
    J = draw(ax, q)
    ax.set(title=f"{n}: {q}°\nE = ({J[3, 0]:.4f}, {J[3, 1]:.4f}) m", aspect="equal",
           xlim=(-0.1, 1), ylim=(-0.5, 0.95), xlabel="x (m)")
axs[0].set_ylabel("y (m)")
fig.tight_layout(); fig.savefig(FIG / "configurations.png"); plt.close(fig)

t, q, qd = traj(S3, TF)
p = fk(q)
fig, ax = plt.subplots(figsize=(5.2, 5.6))
for qq, al in ((QA, .9), (qm, .3), (QB, .9)):
    draw(ax, qq, al)
ax.plot(*p.T, color="#c2410c", lw=2, label="tip path")
ax.plot(*np.c_[PA, PB], "k--", lw=1, label="straight line A-B")
for lab, pt in (("A", PA), ("B", PB), ("t = 2 s", pm)):
    ax.annotate(lab, pt, xytext=(9, 3), textcoords="offset points")
ax.set(aspect="equal", xlabel="x (m)", ylabel="y (m)", xlim=(-0.1, 1), title="Tip path from qA to qB (computed)")
ax.legend(loc="upper left"); fig.tight_layout(); fig.savefig(FIG / "tip_path.png"); plt.close(fig)

fig, axs = plt.subplots(3, 2, figsize=(9, 7.5), sharex=True, sharey="row")
for j, (name, s) in enumerate((("Degree 3", S3), ("Degree 5", S5))):
    t, q, qd = traj(s, TF)
    for i in range(3):
        axs[0, j].plot(t, q[:, i], color=LINK[i], label=f"q{i + 1}")
        axs[1, j].plot(t, qd[:, i], color=LINK[i], label=f"q{i + 1}")
    axs[2, j].plot(t, tip_speed(q, qd), color="#c2410c")
    axs[2, j].axhline(0.20, color="k", ls="--", lw=1)
    axs[2, j].text(1.3, 0.17, "safety limit 0.20 m/s", fontsize=8)
    axs[0, j].set_title(name); axs[2, j].set_xlabel("t (s)")
for a, lab in zip(axs[:, 0], ("position (deg)", "joint speed (deg/s)", "tip speed (m/s)")):
    a.set_ylabel(lab)
axs[0, 0].legend(ncol=3, fontsize=8)
fig.tight_layout(); fig.savefig(FIG / "profiles.png"); plt.close(fig)

fig, ax = plt.subplots(figsize=(5, 5))
rng = np.random.default_rng(0)
ax.plot(*fk(rng.uniform(-180, 180, (15000, 3))).T, ".", ms=1.2, color="#d3d9e6")
ax.add_patch(plt.Circle((0, 0), rmax, fill=False, color="#0b245b", lw=1.5))
draw(ax, (0, t2, t3))
ax.set(aspect="equal", xlabel="x (m)", ylabel="y (m)",
       title="Workspace: disc of radius 0.9 m\nArm drawn with its tip on the first axis")
fig.tight_layout(); fig.savefig(FIG / "workspace.png"); plt.close(fig)

print("\nALL CHECKS PASSED" if not failures else f"\n{failures} CHECK(S) FAILED")
raise SystemExit(bool(failures))
