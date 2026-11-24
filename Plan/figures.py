"""Chapter 4 figures from the F14/F15 result files. Run: python3 -I figures.py (writes ../Latex/Thesis/figures/)."""
import json, os, collections, statistics as st
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

R = "/home/user/Projects/RLInterceptorDrone/experiments/thesis/"
OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "../Latex/Thesis/figures")
S = [0, 100, 200]
# categorical slots in fixed order (validated: light mode, all checks pass; contrast WARN -> markers + legend + tables)
COL = {"f8": "#2a78d6", "rls": "#eb6834", "rls_frozen": "#1baf7a", "no_rls": "#eda100", "plain": "#e87ba4"}
MRK = {"f8": "o", "rls": "s", "rls_frozen": "D", "no_rls": "^", "plain": "v"}
NAME = {"f8": "AMSPBH (baseline)", "rls": "RLS-trained", "rls_frozen": "RLS frozen at eval.", "no_rls": "No-RLS-trained",
        "plain": "Plain"}
INK, MUTED, GRID = "#0b0b0b", "#898781", "#e1e0d9"
plt.rcParams.update({"font.size": 9, "axes.edgecolor": "#c3c2b7", "axes.labelcolor": INK, "xtick.color": "#52514e",
                     "ytick.color": "#52514e", "axes.grid": True, "grid.color": GRID, "grid.linewidth": 0.6,
                     "axes.spines.top": False, "axes.spines.right": False, "legend.frameon": False,
                     "pdf.fonttype": 42, "figure.dpi": 150})


def switch_by_time():
    d = json.load(open(R + "F15_switch_baseline/results.json"))
    agg = collections.defaultdict(list)
    for r in d["records"]:
        if r["kind"] == "switch":
            agg[(r["model"], r["seed"], r["switch_seconds"])].append(r["post_switch_capture"])
    times = [0.5, 1.0, 1.5]
    fig, ax = plt.subplots(figsize=(4.6, 3.0))
    for k, m in enumerate(["f8", "rls", "rls_frozen", "no_rls"]):
        per_seed = [[st.mean(agg[(m, s, t)]) for t in times] for s in S]
        mean = [st.mean(v[i] for v in per_seed) for i in range(3)]
        dx = (k - 1.5) * 0.03
        for v in per_seed:
            ax.scatter([t + dx for t in times], v, s=10, color=COL[m], alpha=0.35, marker=MRK[m], linewidths=0)
        ax.plot([t + dx for t in times], mean, color=COL[m], lw=2, marker=MRK[m], ms=6, label=NAME[m])
    ax.set_xticks(times)
    ax.set_xlabel("Switch time (s)")
    ax.set_ylabel("Post-switch capture rate")
    ax.set_ylim(0.4, 0.85)
    ax.legend(loc="lower left", ncol=2, fontsize=8)
    fig.tight_layout()
    fig.savefig(os.path.join(OUT, "switch_by_time.pdf"))


def generalization():
    base = json.load(open(R + "F14_generalization_sp/baseline_results.json"))["metrics"]["r0.10"]["f8"]
    E = json.load(open(R + "F14_generalization_sp/stageE_results.json"))["metrics_r0.10"]
    C = json.load(open(R + "F14_generalization_sp/stageC_results.json"))["metrics_r0.10"]
    P26 = json.load(open(R + "F19_plain26/results.json"))["plain26"]
    rows = [("AMSPBH\n(26)", "f8", [base[f"thesis-F8b-roncero-s{s}"] for s in S], True),
            ("RLS\n(26)", "rls", [E["rls"][str(s)] for s in S], True),
            ("Plain\n(26)", "plain", [P26[str(s)] for s in S], True)]
    fig, axes = plt.subplots(1, 3, figsize=(6.3, 2.6), sharey=True)
    for ax, (key, title) in zip(axes, [("g1", "G1"), ("strong_j", "Strong held-out set"), ("cross_j", "Cross-campaign")]):
        for i, (lab, m, vals, filled) in enumerate(rows):
            v = [x[key] for x in vals]
            ax.scatter([i, i, i], v, s=14, color=COL[m], alpha=0.45, zorder=2, marker=MRK[m], linewidths=0)
            ax.scatter([i], [st.mean(v)], s=60, zorder=3, marker=MRK[m], color=COL[m] if filled else "white",
                       edgecolors=COL[m], linewidths=1.8)
            ax.plot([i - 0.25, i + 0.25], [st.mean(v)] * 2, color=COL[m], lw=2, zorder=3)
        ax.set_xticks(range(len(rows)))
        ax.set_xticklabels([r[0] for r in rows], fontsize=8)
        ax.set_title(title, fontsize=9, color=INK)
        ax.set_ylim(0.55, 1.0)
        ax.set_xlim(-0.6, len(rows) - 0.4)
        ax.grid(axis="x", visible=False)
    axes[0].set_ylabel("Neutralization rate $J$")
    fig.tight_layout()
    fig.savefig(os.path.join(OUT, "generalization.pdf"))


def prediction_error():
    d = json.load(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "prederr.json")))
    fig, axes = plt.subplots(1, 3, figsize=(6.3, 2.5), sharey=True)
    for ax, s in zip(axes, S):
        for m in ("rls", "no_rls"):
            v = d[f"{m}_{s}"]
            ks = sorted(int(k) for k in v)          # 0-based stage index in the logs; the thesis counts stages from 1
            ax.plot([k + 1 for k in ks], [v[str(k)] for k in ks], color=COL[m], lw=2, marker=MRK[m], ms=4, label=NAME[m])
        ax.axhline(0.110, color=MUTED, lw=1, ls="--")
        ax.axhline(0.143, color=MUTED, lw=1, ls=":")
        ax.set_title(f"Seed {s}", fontsize=9, color=INK)
        ax.set_xlabel("Pursuer stage")
        ax.set_xticks([1, 9, 17, 25])
    axes[0].set_ylabel("Prediction error (m/s)")
    axes[1].text(25, 0.105, "offline, validation", color=MUTED, fontsize=7, ha="right", va="top")
    axes[1].text(25, 0.148, "offline, test", color=MUTED, fontsize=7, ha="right", va="bottom")
    axes[2].legend(loc="upper left", fontsize=8)
    fig.tight_layout()
    fig.savefig(os.path.join(OUT, "prediction_error.pdf"))


F18 = R + "F18_trajectories/"
EVADER = "#52514e"


def _episode(traj, col, ep_no=0):
    """Positions of pursuer and evader in recorded column ``col`` for its ``ep_no``-th episode."""
    import torch
    z, done, own = traj["z"], traj["done"], traj["own_pos"]
    ends = done[:, col].nonzero().squeeze(-1).tolist()
    start = 0 if ep_no == 0 else ends[ep_no - 1] + 1
    end = ends[ep_no] if ep_no < len(ends) else z.shape[0] - 1
    p = own[start:end + 1, col].numpy()
    e = p + z[start:end + 1, col, 0:3].numpy()
    return p, e


def _outcome(tag, env):
    """Ending of the first episode of ``env``, from the recorded per-episode flags (pursuer's view)."""
    import torch
    ep = torch.load(F18 + "evals/" + tag + "_episodes.pt", map_location="cpu", weights_only=False)["episodes"]
    i = next(k for k, (en, ix) in enumerate(zip(ep["env"].tolist(), ep["episode_index"].tolist()))
             if en == env and ix == 0)
    for key, label in (("capture", "capture"), ("crash", "pursuer crash"), ("opp_crash", "evader crash"),
                       ("opp_out_of_bounds", "evader left arena"), ("timeout", "timeout")):
        if float(ep[key][i]) > 0:
            return label
    return "other ending"


def _modal_ending(tag):
    """Most common ending of the recorded evaluation (from its JSON outcome shares), as an _outcome label."""
    o = list(json.load(open(F18 + "evals/" + tag + ".json"))["matchups"].values())[0]["outcomes"]
    key = max(("capture", "pursuer_crash", "evader_crash", "evader_oob", "timeout"), key=lambda k: o[k])
    return {"capture": "capture", "pursuer_crash": "pursuer crash", "evader_crash": "evader crash",
            "evader_oob": "evader left arena", "timeout": "timeout"}[key], o[key]


def _load(name):
    import torch
    return torch.load(F18 + "traj/" + name + ".pt", map_location="cpu", weights_only=False)


def trajectories_switch():
    import numpy as np, torch
    name = "switch_f10_to_f8"
    fig, axes = plt.subplots(2, 2, figsize=(6.3, 5.4), gridspec_kw={"width_ratios": [1, 1.3]})
    for row, (m, lab) in enumerate((("rls", "RLS-trained"), ("f8", "AMSPBH (baseline)"))):
        tag = f"T1_{m}_s0_{name}"
        traj = _load(tag)
        eps = torch.load(F18 + "evals/" + tag + "_episodes.pt", map_location="cpu", weights_only=False)["episodes"]
        sw_by_env = {int(en): int(st_) for en, st_ in zip(eps["env"].tolist(), eps["switch_step"].tolist())}
        envs = traj["envs"].tolist()
        # selection rule: lowest recorded env whose switch is at 1.0 s, whose first episode outlasts the switch and
        # ends in this pursuer's most common ending
        target, share = _modal_ending(tag)
        col = sw = None
        for c, en in enumerate(envs):
            s_ = sw_by_env.get(en)
            if s_ != 50:
                continue
            p, e = _episode(traj, c)
            if len(p) > s_ + 1 and _outcome(tag, en) == target:
                col, sw = c, s_
                break
        print(tag, "modal ending", target, round(share, 3), "env", envs[col])
        p, e = _episode(traj, col)
        t = np.arange(len(p)) * float(traj["step_dt"])
        ax = axes[row, 0]
        ax.plot([-2, 2, 2, -2, -2], [-2, -2, 2, 2, -2], color=GRID, lw=1)
        ax.plot(p[:, 0], p[:, 1], color=COL[m], lw=2, label=lab)
        ax.plot(e[:, 0], e[:, 1], color=EVADER, lw=1.5, ls="--", label="Evader")
        ax.scatter([p[0, 0], e[0, 0]], [p[0, 1], e[0, 1]], s=25, color=[COL[m], EVADER], zorder=3)
        ax.scatter([e[sw, 0]], [e[sw, 1]], s=45, marker="*", color=INK, zorder=4)
        ax.set_aspect("equal"); ax.set_xlim(-2.2, 2.2); ax.set_ylim(-2.2, 2.2)
        ax.set_xlabel("x (m)"); ax.set_ylabel("y (m)")
        ax.set_title(f"{lab}: top view", fontsize=9, color=INK)
        ax = axes[row, 1]
        d = np.linalg.norm(e - p, axis=1)
        ax.plot(t, d, color=COL[m], lw=2)
        ax.axvline(sw * float(traj["step_dt"]), color=MUTED, ls="--", lw=1)
        ax.axhline(0.1, color=MUTED, ls=":", lw=1)
        ax.text(sw * float(traj["step_dt"]) + 0.05, ax.get_ylim()[1] * 0.92 if ax.get_ylim()[1] > 0 else 1, "switch",
                color=MUTED, fontsize=7)
        ax.set_xlabel("Time (s)"); ax.set_ylabel("Distance (m)")
        ax.set_title(f"{lab}: distance; {_outcome(tag, envs[col])}", fontsize=9, color=INK)
    fig.tight_layout()
    fig.savefig(os.path.join(OUT, "traj_switch.pdf"))


def trajectories_lure():
    import numpy as np
    fig, axes = plt.subplots(2, 2, figsize=(6.3, 5.4), gridspec_kw={"width_ratios": [1, 1.3]})
    for row, (m, lab) in enumerate((("rls", "RLS-trained"), ("f8", "AMSPBH (baseline)"))):
        tag = f"T1_{m}_s0_lure"
        traj = _load(tag)
        # selection rule: lowest recorded env whose first episode ends in this pursuer's most common ending
        target, share = _modal_ending(tag)
        envs = traj["envs"].tolist()
        col = next(c for c, en in enumerate(envs) if _outcome(tag, en) == target)
        print(tag, "modal ending", target, round(share, 3), "env", envs[col])
        p, e = _episode(traj, col)
        t = np.arange(len(p)) * float(traj["step_dt"])
        ax = axes[row, 0]
        ax.plot([-2, 2, 2, -2, -2], [-2, -2, 2, 2, -2], color=GRID, lw=1)
        ax.plot(p[:, 0], p[:, 1], color=COL[m], lw=2)
        ax.plot(e[:, 0], e[:, 1], color=EVADER, lw=1.5, ls="--")
        ax.scatter([p[0, 0], e[0, 0]], [p[0, 1], e[0, 1]], s=25, color=[COL[m], EVADER], zorder=3)
        ax.set_aspect("equal"); ax.set_xlim(-2.2, 2.2); ax.set_ylim(-2.2, 2.2)
        ax.set_xlabel("x (m)"); ax.set_ylabel("y (m)")
        ax.set_title(f"{lab}: top view", fontsize=9, color=INK)
        ax = axes[row, 1]
        ax.plot(t, p[:, 2], color=COL[m], lw=2, label="Pursuer")
        ax.plot(t, e[:, 2], color=EVADER, lw=1.5, ls="--", label="Single-rules attacker")
        ax.axhline(0.1, color=MUTED, ls=":", lw=1)
        ax.set_ylim(0, 3.0)
        ax.set_xlabel("Time (s)"); ax.set_ylabel("Altitude (m)")
        ending = _outcome(tag, envs[col])
        ax.set_title(f"{lab}: altitude; {ending}", fontsize=9, color=INK)
        if row == 0:
            ax.legend(loc="upper right", fontsize=8)
    fig.tight_layout()
    fig.savefig(os.path.join(OUT, "traj_lure.pdf"))


if __name__ == "__main__":
    os.makedirs(OUT, exist_ok=True)
    switch_by_time()
    generalization()
    prediction_error()
    trajectories_switch()
    trajectories_lure()
