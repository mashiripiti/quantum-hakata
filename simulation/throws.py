"""Simulated throws of the four digital tablets (Appendix D of the site).   python3 throws.py model.xml N out.csv
All four start with the marked side up, 30 cm above a flat floor, tilted at random by about 10 degrees, falling freely with a random spin whose
components are normal with standard deviation s (rad/s). The solver is MuJoCo, the model that of Figure 1 on an endless plane, the time step 0.5 ms.
A tablet has a side when its face is within 26 degrees of the horizontal at rest; otherwise it stands on its side (s) or leans (l)."""
import csv, multiprocessing as mp, sys, time
import mujoco, numpy as np
XML, N, OUT = sys.argv[1], int(sys.argv[2]), sys.argv[3]; SPIN = [0, 2, 5, 10, 20]; BLOCK = 250; POS = [(-.032, .072), (.032, .072), (-.032, -.072), (.032, -.072)]
def block(job):
    s, b = job; g = np.random.default_rng([2027, SPIN.index(s), b]); m = mujoco.MjModel.from_xml_path(XML); d = mujoco.MjData(m); out = []
    for _ in range(BLOCK):
        mujoco.mj_resetData(m, d)
        for i, (x, y) in enumerate(POS):
            v = g.normal(0, np.radians(10) / np.sqrt(3), 3); a = np.linalg.norm(v); d.qpos[i*7:i*7+3] = (x, y, .30); d.qpos[i*7+3:i*7+7] = (np.cos(a/2), *(np.sin(a/2) * v / max(a, 1e-9))); d.qvel[i*6+3:i*6+6] = g.normal(0, s, 3) if s else 0
        calm = 0
        for k in range(300):                         # at most 6 seconds
            mujoco.mj_step(m, d, 40); v = np.abs(d.qvel.reshape(4, 6)); calm = calm + 1 if max(v[:, :3].max() * 5, v[:, 3:].max() * .1) < .1 else 0
            if calm > 6: break
        q = d.qpos.reshape(4, 7); up = 1 - 2 * (q[:, 4] ** 2 + q[:, 5] ** 2); out.append("".join("1" if u > .9 else "0" if u < -.9 else "s" if abs(u) < .2 else "l" for u in up) + ("" if calm > 6 else "*"))
    return s, b, out
if __name__ == "__main__":
    t = time.time(); jobs = [(s, b) for b in range(N // BLOCK) for s in SPIN]; f = open(OUT, "w", newline=""); w = csv.writer(f); w.writerow(["spin_sd", "block", "falls"])
    with mp.Pool(4) as p:
        for n, (s, b, o) in enumerate(p.imap_unordered(block, jobs), 1): w.writerow([s, b, " ".join(o)]); f.flush(); n % 40 or print(n, "of", len(jobs), round(time.time() - t), "s", flush=True)
