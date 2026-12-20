"""Regenerate figures 1, 2 and 6 from processed scores."""
from __future__ import annotations

import csv
import json
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt  # noqa: E402
import numpy as np  # noqa: E402

ROOT = Path(__file__).resolve().parents[1]
S1, S2, S3, S4 = "#257de0", "#f47230", "#00b894", "#f2a600"
TXT, TXT2, GRID = "#191919", "#666666", "#e6e6e6"
plt.rcParams.update({"font.size": 9, "axes.edgecolor": TXT2, "axes.labelcolor": TXT,
                     "xtick.color": TXT2, "ytick.color": TXT2, "axes.spines.top": False,
                     "axes.spines.right": False, "axes.grid": True, "grid.color": GRID,
                     "grid.linewidth": 0.6, "legend.frameon": False})
FIG = ROOT / "generated"


def rows(p):
    with open(p, newline="") as f:
        return list(csv.DictReader(f))


def save(fig, name):
    fig.savefig(FIG / f"{name}.png", dpi=300, bbox_inches="tight")
    fig.savefig(FIG / f"{name}.pdf", bbox_inches="tight")
    plt.close(fig)


def fig1(q):
    a = np.array([float(r["ASFROH_rmse_fermi_mev"]) for r in q])
    qq = np.array([float(r["Q2_rmse_fermi_mev"]) for r in q])
    bn = np.array([float(r["Bnear_rmse_fermi_mev"]) for r in q])
    b0 = np.array([float(r["B0_rmse_fermi_mev"]) for r in q])
    flag = np.array([r["kkprime_placeholder_flag"] == "1" for r in q])
    o = np.argsort(a)
    x = np.arange(1, a.size + 1)
    fig, ax = plt.subplots(figsize=(6.6, 3.6))
    ax.plot(x, b0[o], color=S3, lw=1.6, label="B0: F = 0 eigenvalues (persistence)")
    ax.plot(x, bn[o], color=S2, lw=1.6, label="Bnear: F = −0.05 V/Å eigenvalues (persistence)")
    ax.plot(x, a[o], color=S1, lw=2.0, label="AS-FROH: projected-H linear extrapolation")
    ax.plot(x, qq[o], color=S4, lw=2.0, label="Q2: per-band even quadratic (post-hoc baseline)")
    for i in np.where(flag)[0]:
        xi = int(np.where(o == i)[0][0]) + 1
        ax.plot([xi], [min(qq[i], 13.6)], marker="^", ms=8, mfc="none", mec=TXT, mew=1.2, ls="none")
        ax.plot([xi], [a[i]], marker="o", ms=8, mfc="none", mec=TXT, mew=1.2, ls="none")
    ax.annotate("K/K′ (2 k): AS-FROH = zero-fill placeholder;\nQ2 = 31.6 meV (off scale, ▲). Neither reliable.",
                xy=(a.size, 13.6), xytext=(105, 7.9), fontsize=7.5, color=TXT,
                arrowprops=dict(arrowstyle="-", color=TXT2, lw=0.8))
    ax.set_xlabel("k-points sorted by AS-FROH RMSE (308 of 324 valid; 16 blocked)")
    ax.set_ylabel("Bands 1–8 RMSE vs DFT at +0.20 V/Å (meV)")
    ax.set_ylim(0, 14)
    ax.legend(loc="upper left", fontsize=7.5)
    save(fig, "Fig1_per_k_rmse_sorted")


def fig2(summary, qj):
    order = [("B6_band_linear_extrap", "B6 per-band linear extrapolation"),
             ("B0_persist_F000", "B0 persistence (F = 0)"),
             ("Bnear_persist_Fm005", "Bnear persistence (F = −0.05)"),
             ("EQ8_C0_H_extrap", "EQ8 fixed F=0 basis, H extrap. (q = 8)"),
             ("EQ8_svd_H_extrap", "EQ8 SVD basis, H extrap. (q = 8)"),
             ("RC16_seed0", "RC16 random complement, H extrap. (q = 16)"),
             ("AS_FROH_q16", "AS-FROH response-SVD, H extrap. (q = 16)"),
             ("Q2", "Q2 per-band even quadratic (post-hoc)")]
    vals = {k: (summary[k]["fermi_rmse_mean"], summary[k]["aligned_rmse_mean"]) for k, _ in order if k != "Q2"}
    vals["Q2"] = (qj["quadratic"]["fermi"]["mean"], qj["quadratic"]["aligned"]["mean"])
    fig, axs = plt.subplots(1, 2, figsize=(7.8, 3.6), sharey=True)
    for ax, j, title in ((axs[0], 0, "Fermi-referenced (frozen protocol)"),
                         (axs[1], 1, "Mean-aligned (band shape only)")):
        v = [vals[k][j] for k, _ in order]
        y = np.arange(len(order))
        cols = [S4 if k == "Q2" else S1 for k, _ in order]
        ax.barh(y, v, height=0.55, color=cols, edgecolor="white", linewidth=2)
        for yi, vi in zip(y, v):
            ax.text(vi + 0.08, yi, f"{vi:.3f}", va="center", fontsize=7.5, color=TXT)
        ax.set_title(title, fontsize=9, color=TXT)
        ax.set_xlabel("Mean per-k RMSE, bands 1–8 (meV)")
        ax.grid(axis="y", visible=False)
        ax.set_xlim(0, max(v) * 1.22)
    axs[0].set_yticks(np.arange(len(order)), [lbl for _, lbl in order], fontsize=7.5)
    fig.suptitle("All predictors anchor-only at inference. Q2 was defined after target inspection (post-hoc).",
                 fontsize=8.5, color=TXT2, y=1.02)
    save(fig, "Fig2_baseline_ablation")


def fig6(q):
    a = np.array([float(r["ASFROH_rmse_fermi_mev"]) for r in q])
    qq = np.array([float(r["Q2_rmse_fermi_mev"]) for r in q])
    flag = np.array([r["kkprime_placeholder_flag"] == "1" for r in q])
    fig, ax = plt.subplots(figsize=(4.6, 4.0))
    ax.plot([0, 35], [0, 35], color=TXT2, lw=1, ls="--")
    ax.scatter(a[~flag], qq[~flag], s=22, color=S4, edgecolors="white", linewidths=0.6,
               label=f"{(~flag).sum()} k (Q2 lower at all)")
    ax.scatter(a[flag], qq[flag], s=40, marker="^", facecolors="none", edgecolors=TXT, linewidths=1.2,
               label="K/K′ (2 k): both unreliable")
    ax.set_xscale("log"); ax.set_yscale("log")
    ax.set_xlim(0.5, 40); ax.set_ylim(0.5, 40)
    ax.text(0.6, 30, "above line: AS-FROH better", fontsize=7.5, color=TXT2)
    ax.text(8, 0.6, "below line: Q2 better", fontsize=7.5, color=TXT2)
    ax.set_xlabel("AS-FROH per-k RMSE (meV)")
    ax.set_ylabel("Q2 per-k RMSE (meV)")
    ax.set_aspect("equal")
    ax.legend(loc="upper left", bbox_to_anchor=(0, 0.9), fontsize=7.5)
    ax.set_title("Paired per-k comparison, Fermi-referenced", fontsize=8.5, color=TXT)
    save(fig, "Fig6_asfroh_vs_quadratic_paired")


def main():
    FIG.mkdir(exist_ok=True)
    q = rows(ROOT / "data" / "paired_scores_308k.csv")
    summary = json.loads((ROOT / "data" / "corrected_baselines.json").read_text())["summary"]
    qj = json.loads((ROOT / "data" / "quadratic_reconciliation.json").read_text())
    fig1(q); fig2(summary, qj); fig6(q)
    print(sorted(p.name for p in FIG.iterdir()))


if __name__ == "__main__":
    main()
