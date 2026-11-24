"""Within-campaign neutralization matrices (post-hoc, from each campaign's own evaluation DB).

Every learned pursuer of a 26-stage campaign against every learned evader of the same campaign, as recorded by the
self-play driver when it evaluated each learner against the opposing population (db/matchups.json).
Run: python3 -I winrate_matrix.py  (writes ../Latex/Thesis/figures/winrate_matrix.pdf and prints a summary).
"""
import json, os
import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

OUTS = "/home/user/Projects/RLInterceptorDrone/scripts/selfplay/outputs/"
FIG = os.path.join(os.path.dirname(os.path.abspath(__file__)), "../Latex/Thesis/figures")
S = [0, 100, 200]
CAMPAIGNS = {
    "AMSPBH": {0: "thesis-F8b-roncero-s0", 100: "thesis-F8b-roncero-s100", 200: "thesis-F8b-roncero-s200"},
    "Plain (our rules)": {0: "thesis-F11v2d-s0", 100: "thesis-F11v2d-s100", 200: "thesis-F19-v2d-plain-26-s200"},
    "RLS-trained": {0: "thesis-F14-v2d-acc-rls-26-s0", 100: "thesis-F14-v2d-acc-rls-26-s100",
                    200: "thesis-F14-v2d-acc-rls-26-s200"},
}
# learned policies only: pursuer ids s2..s14 = code stages 0..24 (thesis stages 1..25, odd),
# evader ids s4..s16 = code stages 1..25 (thesis stages 2..26, even)
P = [f"pursuer:s{i}" for i in range(2, 15)]
E = [f"evader:s{i}" for i in range(4, 17)]
P_STAGE = list(range(1, 26, 2))
E_STAGE = list(range(2, 27, 2))


def matrix(campaign, key="neutralization_rate"):
    m = json.load(open(os.path.join(OUTS, campaign, "db", "matchups.json")))["matchups"]
    return np.array([[m.get(f"{p}|{e}", {}).get(key, np.nan) for e in E] for p in P])


def main():
    plt.rcParams.update({"font.size": 8, "pdf.fonttype": 42, "axes.linewidth": 0.6})
    fig, axes = plt.subplots(3, 3, figsize=(6.0, 6.0), sharex=True, sharey=True)
    cmap = plt.get_cmap("Blues").copy()
    cmap.set_bad("#d9d9d9")
    for r, (name, camp) in enumerate(CAMPAIGNS.items()):
        for c, s in enumerate(S):
            ax = axes[r, c]
            J = matrix(camp[s])
            im = ax.imshow(J, vmin=0, vmax=1, cmap=cmap, origin="upper", aspect="equal")
            # final pursuer row
            ax.add_patch(plt.Rectangle((-0.5, 11.5), 13, 1, fill=False, ec="#D55E00", lw=1.2))
            ax.set_xticks(range(0, 13, 3), [str(E_STAGE[i]) for i in range(0, 13, 3)])
            ax.set_yticks(range(0, 13, 3), [str(P_STAGE[i]) for i in range(0, 13, 3)])
            ax.tick_params(length=2, pad=1.5)
            if r == 0:
                ax.set_title(f"Seed {s}", fontsize=9)
            if c == 0:
                ax.set_ylabel(f"{name}\npursuer stage", fontsize=8)
            if r == 2:
                ax.set_xlabel("evader stage", fontsize=8)
            print(f"{name:18s} s{s:<3d} final row: min {np.nanmin(J[-1]):.3f}  mean {np.nanmean(J[-1]):.3f}  "
                  f"vs final evader {J[-1, -1]:.3f}  | older evaders (excl. last) min {np.nanmin(J[-1, :-1]):.3f}")
    fig.subplots_adjust(left=0.13, right=0.86, bottom=0.08, top=0.95, wspace=0.06, hspace=0.06)
    cax = fig.add_axes([0.89, 0.25, 0.022, 0.5])
    cb = fig.colorbar(im, cax=cax)
    cb.set_label("neutralization rate $J$ (pursuer row vs evader column)", fontsize=8)
    cb.outline.set_linewidth(0.5)
    fig.savefig(os.path.join(FIG, "winrate_matrix.pdf"))
    fig.savefig("/tmp/claude-1000/-home-user-Documents-KAIST-Thesis/4631f98a-e3f7-438c-bef1-04558da34bd1/scratchpad/winrate_matrix.png", dpi=110)


if __name__ == "__main__":
    main()
