# /// script
# requires-python = ">=3.11"
# dependencies = [
#     "matplotlib>=3.8",
#     "numpy>=1.26",
# ]
# ///
"""textbook/00_bridge 단원용 시각 자료(총 7종) 생성 스크립트."""

from __future__ import annotations

import sys
from pathlib import Path

SRC_ROOT = Path(__file__).resolve().parent.parent
if str(SRC_ROOT) not in sys.path:
    sys.path.insert(0, str(SRC_ROOT))

from plot_style import (  # noqa: E402
    AMBER,
    BLUE,
    CORAL,
    DARK,
    GRAY,
    IMG_ROOT,
    LIGHT_AMBER,
    LIGHT_BLUE,
    LIGHT_CORAL,
    LIGHT_GRAY,
    LIGHT_TEAL,
    NAVY,
    SLATE,
    TEAL,
    configure_matplotlib,
    style_axes,
)

configure_matplotlib()

import matplotlib.patches as patches  # noqa: E402
import matplotlib.pyplot as plt  # noqa: E402
import numpy as np  # noqa: E402
from matplotlib.patches import FancyArrowPatch, FancyBboxPatch  # noqa: E402

OUT_DIR = IMG_ROOT / "00_bridge"
OUT_DIR.mkdir(parents=True, exist_ok=True)


# ==============================================================================
# Figure 1: 01_critical_strip_symmetry.png
# ==============================================================================
def make_fig1() -> None:
    fig, ax = plt.subplots(figsize=(9.6, 6.2), dpi=220)
    style_axes(ax)

    ax.set_xlim(-0.62, 1.82)
    ax.set_ylim(-18.5, 19.8)

    ax.axvspan(-0.62, 0.0, color=LIGHT_GRAY, alpha=0.85, zorder=0)
    ax.axvspan(0.0, 1.0, color=LIGHT_AMBER, alpha=0.55, zorder=0)
    ax.axvspan(1.0, 1.82, color=LIGHT_TEAL, alpha=0.50, zorder=0)

    ax.axhline(0, color="#64748B", lw=1.1, zorder=1)
    ax.axvline(0, color=SLATE, lw=1.5, ls="--", zorder=2)
    ax.axvline(1, color=TEAL, lw=1.5, ls="--", zorder=2)
    ax.axvline(0.5, color=NAVY, lw=2.8, zorder=3)

    box_kw = dict(boxstyle="round,pad=0.3", fc="white", ec="#CBD5E1", alpha=0.92)
    ax.text(-0.31, 17.6, "왼쪽 영역\n$\\mathrm{Re}(s) < 0$", ha="center", va="center",
            fontsize=9.5, color=SLATE, bbox=box_kw)
    ax.text(0.50, 17.6, "임계띠 (Critical Strip)\n$0 < \\mathrm{Re}(s) < 1$", ha="center", va="center",
            fontsize=10, fontweight="bold", color="#92400E",
            bbox=dict(boxstyle="round,pad=0.32", fc="#FFFBEB", ec="#F59E0B", lw=1.1))
    ax.text(1.41, 17.6, "절대수렴 무영점 영역\n$\\mathrm{Re}(s) > 1$  ($\\sum n^{-s}$ 수렴)",
            ha="center", va="center", fontsize=9.5, fontweight="bold", color="#0F766E",
            bbox=dict(boxstyle="round,pad=0.32", fc="#F0FDFA", ec=TEAL, lw=1.1))

    ax.annotate("임계선 (거울 중심축)\n$\\mathrm{Re}(s) = 1/2$",
                xy=(0.5, 3.8), xytext=(1.06, 4.5),
                fontsize=10, fontweight="bold", color=NAVY,
                bbox=dict(boxstyle="round,pad=0.38", fc="white", ec=NAVY, lw=1.2),
                arrowprops=dict(arrowstyle="->", color=NAVY, lw=1.4, connectionstyle="arc3,rad=-0.12"))

    ax.plot([0.5, 0.5], [14.1347, -14.1347], "o", color=NAVY, ms=8.5,
            mec="white", mew=1.5, zorder=6)
    ax.annotate("실제 첫 비자명 영점\n$s_1 = 1/2 + 14.135i$",
                xy=(0.5, 14.1347), xytext=(1.06, 13.8),
                fontsize=9.2, color=NAVY,
                bbox=dict(boxstyle="round,pad=0.35", fc="white", ec="#93C5FD"),
                arrowprops=dict(arrowstyle="->", color=BLUE, lw=1.2), va="center")
    ax.text(0.55, -14.1347, "$\\bar{s}_1 = 1/2 - 14.135i$",
            fontsize=9.2, color=NAVY, va="center",
            bbox=dict(boxstyle="round,pad=0.22", fc="white", ec="none", alpha=0.85))

    s_re, s_im = 0.20, 6.5
    m_re, m_im = 1.0 - s_re, -s_im
    ax.plot([s_re, m_re], [s_im, m_im], "o", color=CORAL, ms=9, mec="white", mew=1.5, zorder=6)
    ax.plot(0.5, 0.0, "D", color=AMBER, ms=7.0, mec="white", mew=1.0, zorder=6)
    ax.text(0.55, 0.95, "대칭 중심 $(1/2, 0)$", fontsize=8.8, fontweight="bold", color="#92400E",
            bbox=dict(boxstyle="round,pad=0.22", fc="#FFFBEB", ec="#FCD34D", lw=0.8))

    arrow_sym = FancyArrowPatch((s_re, s_im), (m_re, m_im),
                                arrowstyle="<->", mutation_scale=15,
                                lw=1.8, ls="--", color=CORAL, zorder=5)
    ax.add_patch(arrow_sym)

    ax.plot([s_re, 0.5], [s_im, s_im], ":", color=CORAL, lw=1.3)
    ax.plot([0.5, m_re], [m_im, m_im], ":", color=CORAL, lw=1.3)
    ax.text(0.35, s_im + 0.7, "거리 $0.3$", ha="center", fontsize=8.5, color=CORAL)
    ax.text(0.65, m_im + 0.7, "거리 $0.3$", ha="center", fontsize=8.5, color=CORAL)

    ax.annotate("가상 영점 $s = 0.2 + 6.5i$\n(임계띠 왼쪽 절반)",
                xy=(s_re, s_im), xytext=(-0.56, 8.8),
                fontsize=9.2, color=CORAL, fontweight="bold",
                bbox=dict(boxstyle="round,pad=0.28", fc=LIGHT_CORAL, ec=CORAL, lw=1.0),
                arrowprops=dict(arrowstyle="->", color=CORAL, lw=1.2))

    ax.annotate("함수방정식 대칭점 $1 - s = 0.8 - 6.5i$\n(우반평면 $\\mathrm{Re} > 1/2$ 에 강제로 출현)",
                xy=(m_re, m_im), xytext=(0.90, -9.8),
                fontsize=9.2, color=CORAL, fontweight="bold",
                bbox=dict(boxstyle="round,pad=0.35", fc=LIGHT_CORAL, ec=CORAL, lw=1.0),
                arrowprops=dict(arrowstyle="->", color=CORAL, lw=1.2))

    ax.annotate("", xy=(0.5, -16.5), xytext=(1.80, -16.5),
                arrowprops=dict(arrowstyle="<->", color=NAVY, lw=2.0))
    ax.text(1.15, -17.65, "우반평면 $\\mathrm{Re}(s) > \\frac{1}{2}$ : 이곳에서 무영점($L \\neq 0$)을 증명하면 거울 대칭으로 왼쪽도 무영점",
            ha="center", va="center", fontsize=9.0, fontweight="bold", color=NAVY,
            bbox=dict(boxstyle="round,pad=0.25", fc="#EFF6FF", ec="#93C5FD"))

    ax.text(0.0, -15.0, "$\\mathrm{Re}(s)=0$", ha="center", fontsize=8.8, color=SLATE,
            bbox=dict(boxstyle="round,pad=0.15", fc="white", ec="none", alpha=0.85))
    ax.text(1.0, -15.0, "$\\mathrm{Re}(s)=1$", ha="center", fontsize=8.8, color=TEAL,
            bbox=dict(boxstyle="round,pad=0.15", fc="white", ec="none", alpha=0.85))

    ax.set_xticks([-0.5, 0.0, 0.5, 1.0, 1.5])
    ax.set_xlabel("실수부 $\\sigma = \\mathrm{Re}(s)$", fontsize=11, fontweight="bold", color=DARK, labelpad=6)
    ax.set_ylabel("허수부 $t = \\mathrm{Im}(s)$", fontsize=11, fontweight="bold", color=DARK, labelpad=6)
    ax.set_title("복소평면의 리만 가설 지리학과 함수방정식 거울 대칭 ($s \\leftrightarrow 1 - s$)",
                 fontsize=12.5, fontweight="bold", color=DARK, pad=12)

    fig.tight_layout()
    fig.savefig(OUT_DIR / "01_critical_strip_symmetry.png", dpi=220)
    plt.close(fig)


# ==============================================================================
# Figure 2: 01_complex_power_and_euler_factor.png
# ==============================================================================
def make_fig2() -> None:
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(11.8, 5.5), dpi=220)
    for ax in (ax1, ax2):
        style_axes(ax)
        ax.set_aspect("equal")
        ax.axhline(0, color="#CBD5E1", lw=1.0, zorder=1)
        ax.axvline(0, color="#CBD5E1", lw=1.0, zorder=1)

    theta_grid = np.linspace(0, 2 * np.pi, 400)
    ax1.plot(np.cos(theta_grid), np.sin(theta_grid), color=GRAY, lw=1.3, ls="-", zorder=2)

    sigma = 0.5
    t0 = 14.134725
    colors_n = {1: NAVY, 2: CORAL, 3: TEAL, 4: AMBER}
    label_offsets = {
        1: (0.04, 0.14),
        2: (-0.12, 0.18),
        3: (-0.12, -0.22),
        4: (0.08, -0.18),
    }

    for n in [2, 3, 4]:
        r = n ** (-sigma)
        ax1.plot(r * np.cos(theta_grid), r * np.sin(theta_grid), color="#CBD5E1", lw=0.9, ls="--", zorder=1)

    for n in [1, 2, 3, 4]:
        r = n ** (-sigma)
        ang = -t0 * np.log(n)
        x, y = r * np.cos(ang), r * np.sin(ang)
        col = colors_n[n]
        arr = FancyArrowPatch((0, 0), (x, y), arrowstyle="-|>", mutation_scale=13,
                              lw=2.2, color=col, zorder=5)
        ax1.add_patch(arr)
        ax1.plot(x, y, "o", color=col, ms=6, zorder=6)
        dx, dy = label_offsets[n]
        if n == 1:
            txt = "$n=1$: $1^{-s} = 1$"
        else:
            txt = f"$n={n}$: $|{n}^{{-s}}|={n}^{{-1/2}}\\approx{r:.2f}$"
        ax1.text(x + dx, y + dy, txt, fontsize=8.6, fontweight="bold", color=col,
                 ha="center" if n in (2, 3) else "left",
                 bbox=dict(boxstyle="round,pad=0.18", fc="white", ec=col, alpha=0.92, lw=0.8))

    ang2 = -t0 * np.log(2)
    ux2, uy2 = np.cos(ang2), np.sin(ang2)
    x2, y2 = (2 ** -0.5) * ux2, (2 ** -0.5) * uy2
    ax1.plot(ux2, uy2, "o", color=CORAL, mfc="white", ms=6.5, mew=1.5, zorder=6)
    ax1.annotate("", xy=(x2, y2), xytext=(ux2, uy2),
                 arrowprops=dict(arrowstyle="->", color=CORAL, lw=1.3, ls=":"))
    ax1.text(-0.82, 0.78, "단위원 위상 $e^{-it\\log 2}$ 에서\n진폭 $2^{-\\sigma}$ 로 수축",
             fontsize=8.2, color=CORAL, ha="center",
             bbox=dict(boxstyle="round,pad=0.18", fc=LIGHT_CORAL, ec="none", alpha=0.88))

    ang2_mod = ang2 % (2 * np.pi)
    arc_t = np.linspace(0, ang2_mod, 80)
    ax1.plot(0.24 * np.cos(arc_t), 0.24 * np.sin(arc_t), color=CORAL, lw=1.2)
    ax1.text(0.16, 0.28, "회전각\n$-t\\log 2$", fontsize=8.0, color=CORAL, ha="center")

    ax1.set_xlim(-1.35, 1.48)
    ax1.set_ylim(-1.22, 1.25)
    ax1.set_xlabel("$\\mathrm{Re}(z)$", fontsize=10.5, color=DARK)
    ax1.set_ylabel("$\\mathrm{Im}(z)$", fontsize=10.5, color=DARK)
    ax1.set_title("(a) $n^{-s} = n^{-\\sigma} e^{-it\\log n}$ 의 진폭·위상 분해\n($s = \\frac{1}{2} + 14.135i$ 에서의 $n = 1, 2, 3, 4$)",
                  fontsize=11, fontweight="bold", color=DARK, pad=10)

    ax2.plot(np.cos(theta_grid), np.sin(theta_grid), color=GRAY, lw=1.3, ls="--", zorder=2)
    ax2.text(-0.72, 0.92, "단위원 $|z| = 1$", fontsize=8.8, color=SLATE,
             bbox=dict(boxstyle="round,pad=0.15", fc="#FAFBFD", ec="none", alpha=0.9))

    rp = 2 ** (-0.65)
    disk = patches.Circle((0, 0), rp, facecolor=LIGHT_BLUE, edgecolor=BLUE, lw=1.6, alpha=0.65, zorder=2)
    ax2.add_patch(disk)
    ax2.text(-0.08, -0.34, "허용 원판\n$|z| \\leq p^{-\\sigma} < 1$\n($\\mathrm{Re}(\\rho) = \\sigma > 0$)",
             ha="center", va="center", fontsize=8.6, color=NAVY, fontweight="bold")

    phi = np.deg2rad(44)
    zx, zy = rp * np.cos(phi), rp * np.sin(phi)
    ax2.plot(1.0, 0.0, "o", color=NAVY, ms=8.5, zorder=7)
    ax2.text(1.05, -0.12, "점 $1$", fontsize=9.8, fontweight="bold", color=NAVY)

    ax2.plot(zx, zy, "o", color=BLUE, ms=7.5, zorder=7)
    arr_z = FancyArrowPatch((0, 0), (zx, zy), arrowstyle="-|>", mutation_scale=12, lw=1.8, color=BLUE, zorder=5)
    ax2.add_patch(arr_z)
    ax2.text(zx - 0.14, zy + 0.18, "$z = \\alpha p^{-\\rho}$\n($|\\alpha| \\leq 1$)",
             fontsize=8.8, fontweight="bold", color=BLUE, ha="center",
             bbox=dict(boxstyle="round,pad=0.18", fc="white", ec=BLUE, lw=0.8))

    arr_diff = FancyArrowPatch((zx, zy), (1.0, 0.0), arrowstyle="<->", mutation_scale=13,
                               lw=2.3, color=CORAL, zorder=6)
    ax2.add_patch(arr_diff)
    ax2.text(0.95, 0.38, "실제 거리\n$|1 - \\alpha p^{-\\rho}|$", fontsize=9.0, fontweight="bold",
             color=CORAL, ha="center",
             bbox=dict(boxstyle="round,pad=0.2", fc=LIGHT_CORAL, ec=CORAL, lw=0.9))

    ax2.plot([rp, rp], [-0.22, 0.05], ":", color=TEAL, lw=1.3)
    ax2.plot([1.0, 1.0], [-0.22, 0.05], ":", color=TEAL, lw=1.3)
    arr_gap = FancyArrowPatch((rp, -0.18), (1.0, -0.18), arrowstyle="<->", mutation_scale=11,
                              lw=2.0, color=TEAL, zorder=6)
    ax2.add_patch(arr_gap)
    ax2.text((rp + 1.0) / 2 + 0.08, -0.46, "최소 안전 간격\n$1 - p^{-\\sigma} > 0$",
             fontsize=8.6, fontweight="bold", color=TEAL, ha="center",
             bbox=dict(boxstyle="round,pad=0.2", fc="#F0FDFA", ec=TEAL, lw=0.9))

    ax2.text(0.14, -1.03, "역삼각부등식: $|1 - \\alpha p^{-\\rho}| \\geq 1 - p^{-\\sigma} > 0$ (무영점)",
             ha="center", fontsize=8.6, fontweight="bold", color=DARK,
             bbox=dict(boxstyle="round,pad=0.24", fc="#F8FAFC", ec="#CBD5E1"))

    ax2.set_xlim(-1.12, 1.40)
    ax2.set_ylim(-1.22, 1.25)
    ax2.set_xlabel("$\\mathrm{Re}(z)$", fontsize=10.5, color=DARK)
    ax2.set_ylabel("$\\mathrm{Im}(z)$", fontsize=10.5, color=DARK)
    ax2.set_title("(b) 국소 오일러 인자 $1 - \\alpha p^{-\\rho}$ 의 우반평면 무영점성\n(단위원 내부 원판 감금과 역삼각부등식)",
                  fontsize=11, fontweight="bold", color=DARK, pad=10)

    fig.tight_layout()
    fig.savefig(OUT_DIR / "01_complex_power_and_euler_factor.png", dpi=220)
    plt.close(fig)


# ==============================================================================
# Figure 3: 02_quadratic_residues_and_filter.png
# ==============================================================================
def make_fig3() -> None:
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(12.0, 5.4), dpi=220,
                                   gridspec_kw={"width_ratios": [1.0, 1.32]})

    ax1.set_xlim(0, 10)
    ax1.set_ylim(0, 10)
    ax1.axis("off")

    card = FancyBboxPatch((0.2, 0.3), 9.6, 9.3, boxstyle="round,pad=0.2",
                          fc="#FAFBFD", ec="#CBD5E1", lw=1.0)
    ax1.add_patch(card)

    ax1.text(2.3, 9.05, "기약잉여계 $(\\mathbb{Z}/7\\mathbb{Z})^\\times$\n($\\pm x$ 짝짓기)",
             ha="center", va="center", fontsize=9.6, fontweight="bold", color=DARK)
    ax1.text(7.5, 9.05, "법 $7$ 제곱 판별 결과\n$\\chi_K(n) = (\\frac{n}{7})$",
             ha="center", va="center", fontsize=9.6, fontweight="bold", color=DARK)

    pairs = [
        (7.3, "1", "6", "$6 \\equiv -1$", 7.5, "1"),
        (5.0, "2", "5", "$5 \\equiv -2$", 5.9, "4"),
        (2.7, "3", "4", "$4 \\equiv -3$", 4.3, "2"),
    ]

    qr_box = FancyBboxPatch((5.9, 3.65), 3.5, 4.65, boxstyle="round,pad=0.15",
                            fc="#EFF6FF", ec="#93C5FD", lw=1.1)
    qnr_box = FancyBboxPatch((5.9, 0.65), 3.5, 2.65, boxstyle="round,pad=0.15",
                             fc=LIGHT_CORAL, ec="#FCA5A5", lw=1.1)
    ax1.add_patch(qr_box)
    ax1.add_patch(qnr_box)

    ax1.text(8.35, 6.0, "이차잉여\n(절반: $3$개)\n$\\chi_K = +1$",
             ha="center", va="center", fontsize=8.8, fontweight="bold", color=NAVY)
    ax1.text(8.35, 1.95, "이차비잉여\n(절반: $3$개)\n$\\chi_K = -1$",
             ha="center", va="center", fontsize=8.8, fontweight="bold", color=CORAL)

    for y_mid, a_str, b_str, sub_lbl, y_target, res_str in pairs:
        cap = FancyBboxPatch((0.75, y_mid - 0.82), 3.0, 1.64, boxstyle="round,pad=0.1",
                             fc="white", ec="#94A3B8", lw=1.0)
        ax1.add_patch(cap)
        y_top, y_bot = y_mid + 0.42, y_mid - 0.38
        for yy, s in [(y_top, a_str), (y_bot, b_str)]:
            c = patches.Circle((1.45, yy), 0.30, fc=LIGHT_GRAY, ec=SLATE, lw=1.1, zorder=4)
            ax1.add_patch(c)
            ax1.text(1.45, yy, f"${s}$", ha="center", va="center", fontsize=9.5, fontweight="bold", color=DARK, zorder=5)
        ax1.text(2.75, y_mid, sub_lbl, ha="center", va="center", fontsize=8.2, color=SLATE)

        ct = patches.Circle((6.65, y_target), 0.36, fc=BLUE, ec="white", lw=1.3, zorder=5)
        ax1.add_patch(ct)
        ax1.text(6.65, y_target, f"${res_str}$", ha="center", va="center", fontsize=10, fontweight="bold", color="white", zorder=6)

        for yy in (y_top, y_bot):
            arr = FancyArrowPatch((3.82, yy), (6.24, y_target), arrowstyle="-|>",
                                  mutation_scale=11, lw=1.35, color=BLUE,
                                  connectionstyle="arc3,rad=0.05", zorder=4)
            ax1.add_patch(arr)

    ax1.text(4.82, 8.42, "$x \\mapsto x^2 \\ (\\mathrm{mod}\\ 7)$", ha="center", fontsize=8.5, color=BLUE, fontweight="bold")

    for idx, qnr_val in enumerate(["3", "5", "6"]):
        yq = 2.75 - idx * 0.80
        cq = patches.Circle((6.65, yq), 0.32, fc="white", ec=CORAL, lw=1.6, ls="--", zorder=5)
        ax1.add_patch(cq)
        ax1.text(6.65, yq, f"${qnr_val}$", ha="center", va="center", fontsize=9.5, fontweight="bold", color=CORAL, zorder=6)

    ax1.text(4.85, 1.25, "화살표 미도달\n(제곱수 불가)", ha="center", va="center", fontsize=8.2, color=CORAL)

    ax1.set_title("(a) $(\\mathbb{Z}/7\\mathbb{Z})^\\times$ 에서 제곱 사상의 $2:1$ 접힘과 절반 분할",
                  fontsize=11, fontweight="bold", color=DARK, pad=6)

    style_axes(ax2)
    d0 = 9239
    primes = [2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37, 41, 43, 47]
    chi_vals = [1 if pow(p, (d0 - 1) // 2, d0) == 1 else -1 for p in primes]
    weights = [1 - c for c in chi_vals]

    x_idx = np.arange(len(primes))

    ax2.axvspan(-0.6, 4.5, color=LIGHT_TEAL, alpha=0.45, zorder=0)
    ax2.axvline(4.5, color=TEAL, lw=1.6, ls="--", zorder=3)

    for i, (p, c, w) in enumerate(zip(primes, chi_vals, weights)):
        if w == 2:
            ax2.bar(i, w, width=0.62, color=CORAL, edgecolor="#991B1B", lw=0.9, zorder=4,
                    label="비분해 소수 ($\\chi_K=-1 \\Rightarrow$ 가중치 $2$)" if i == 7 else None)
            ax2.text(i, w + 0.06, "$2$", ha="center", va="bottom", fontsize=8.8, fontweight="bold", color=CORAL)
        else:
            ax2.bar(i, 0.06, width=0.62, color="#93C5FD", edgecolor=BLUE, lw=0.8, zorder=4,
                    label="분해 소수 ($\\chi_K=+1 \\Rightarrow$ 가중치 $0$)" if i == 0 else None)
            ax2.text(i, 0.11, "$0$", ha="center", va="bottom", fontsize=8.3, color=BLUE)

    ax2.text(2.0, 2.32, "$18480$ 의 소인수 구간 ($p \\leq 11$)\n모두 $\\chi_K(p)=+1 \\Rightarrow$ 완전 소거",
             ha="center", va="center", fontsize=8.6, fontweight="bold", color="#0F766E",
             bbox=dict(boxstyle="round,pad=0.24", fc="white", ec=TEAL, lw=1.0), zorder=8)

    ax2.annotate("비분해 소수는\n반드시 $p \\geq 13$\n이상에서만 출현",
                 xy=(4.5, 1.25), xytext=(5.58, 1.25),
                 ha="center", va="center",
                 fontsize=8.3, fontweight="bold", color=NAVY,
                 bbox=dict(boxstyle="round,pad=0.22", fc="white", ec="#93C5FD", lw=1.0),
                 arrowprops=dict(arrowstyle="->", color=TEAL, lw=1.3), zorder=8)

    ax2.set_xticks(x_idx)
    ax2.set_xticklabels([str(p) for p in primes], fontsize=8.8)
    ax2.set_yticks([0, 1, 2])
    ax2.set_ylim(0, 2.82)
    ax2.set_xlim(-0.65, len(primes) - 0.35)
    ax2.grid(axis="y", color="#E2E8F0", lw=0.8, zorder=0)
    ax2.legend(loc="upper right", fontsize=8.3, framealpha=0.95, edgecolor="#CBD5E1")
    ax2.set_xlabel("소수 $p$", fontsize=10.5, fontweight="bold", color=DARK)
    ax2.set_ylabel("필터 가중치 $1 - \\chi_K(p)$", fontsize=10.5, fontweight="bold", color=DARK)
    ax2.set_title("(b) 선택 필터 $1 - \\chi_K(p)$ 의 체 작동\n(주증명 $q=1$ 실제 예: $q_0 = 18480,\\; d_0 = 9239$)",
                  fontsize=11, fontweight="bold", color=DARK, pad=10)

    fig.tight_layout()
    fig.savefig(OUT_DIR / "02_quadratic_residues_and_filter.png", dpi=220)
    plt.close(fig)


# ==============================================================================
# Figure 4: 03_coset_fibers_and_shift.png
# ==============================================================================
def make_fig4() -> None:
    fig, ax = plt.subplots(figsize=(10.6, 6.0), dpi=220)
    ax.set_xlim(0, 12)
    ax.set_ylim(0, 8.1)
    ax.axis("off")

    ax.text(6.0, 7.75,
            "전사 준동형사상 $\\pi_{q_0} : \\Phi \\rightarrow (\\mathbb{Z}/q_0\\mathbb{Z})^\\times$ 의 잉여류 섬유 분할과 평행이동 $u(-\\nu)$",
            ha="center", va="center", fontsize=12, fontweight="bold", color=DARK)

    phi_outer = FancyBboxPatch((0.55, 2.35), 10.9, 3.05, boxstyle="round,pad=0.15",
                               fc="#F8FAFC", ec="#94A3B8", lw=1.3, ls="-")
    ax.add_patch(phi_outer)
    ax.text(6.0, 2.55, "무한 자리 아벨군 $\\Phi \\cong (\\mathbb{Z}/q_1\\mathbb{Z})^\\times$   (전체 원소 수 $|\\Phi| = \\varphi(q_0) \\cdot T(s)$)",
            fontsize=9.2, fontweight="bold", color=DARK, ha="center", va="center")

    c1 = FancyBboxPatch((0.95, 2.85), 2.15, 2.35, boxstyle="round,pad=0.1",
                        fc=LIGHT_BLUE, ec=BLUE, lw=1.8)
    ax.add_patch(c1)
    ax.text(2.025, 4.50, "핵 부분군 $\\Phi_a$\n$= \\ker \\pi_{q_0}$",
            ha="center", va="center", fontsize=9.8, fontweight="bold", color=NAVY)
    ax.text(2.025, 3.40, "원소 수 $= T(s)$", ha="center", va="center", fontsize=8.8, color=BLUE,
            bbox=dict(boxstyle="round,pad=0.18", fc="white", ec="#93C5FD"))

    c2 = FancyBboxPatch((3.65, 2.85), 2.15, 2.35, boxstyle="round,pad=0.1",
                        fc=LIGHT_GRAY, ec=GRAY, lw=1.3)
    ax.add_patch(c2)
    ax.text(4.725, 4.50, "일반 잉여류 섬유\n$\\pi_{q_0}^{-1}(-\\nu)$",
            ha="center", va="center", fontsize=9.4, fontweight="bold", color=SLATE)
    ax.text(4.725, 3.40, "원소 수 $= T(s)$\n($\\Phi_b$ 원소 없음)", ha="center", va="center", fontsize=8.4, color=SLATE)

    ax.text(6.75, 4.02, "$\\cdots$\n(총 $\\varphi(q_0)$개의\n동일 크기 방)",
            ha="center", va="center", fontsize=9.0, color=SLATE)

    c4 = FancyBboxPatch((7.85, 2.85), 3.15, 2.35, boxstyle="round,pad=0.1",
                        fc=LIGHT_AMBER, ec=AMBER, lw=1.6)
    ax.add_patch(c4)
    ax.text(9.425, 4.82, "목표 잉여류 $\\pi_{q_0}^{-1}(-1)$  (원소 수 $= T(s)$)",
            ha="center", va="center", fontsize=9.0, fontweight="bold", color="#92400E")

    phib = FancyBboxPatch((8.25, 3.07), 2.35, 1.32, boxstyle="round,pad=0.08",
                          fc=LIGHT_CORAL, ec=CORAL, lw=1.8)
    ax.add_patch(phib)
    ax.text(9.425, 3.73, "희소 부분집합 $\\Phi_b$\n(원소 수 $= |\\Phi_b|$)",
            ha="center", va="center", fontsize=9.5, fontweight="bold", color=CORAL)

    q_outer = FancyBboxPatch((0.55, 0.48), 10.9, 1.12, boxstyle="round,pad=0.12",
                             fc="white", ec="#64748B", lw=1.3)
    ax.add_patch(q_outer)
    ax.text(6.0, 0.18, "몫군 $(\\mathbb{Z}/q_0\\mathbb{Z})^\\times$   (원소 수 $\\varphi(q_0)$개, 각 원소의 역상 크기가 모두 $T(s)$ 로 균등)",
            ha="center", va="center", fontsize=9.2, color=SLATE, fontweight="bold")

    bottom_nodes = [
        (2.025, "$1 \\ (\\mathrm{mod}\\ q_0)$", BLUE, LIGHT_BLUE),
        (4.725, "$-\\nu \\neq -1$", SLATE, LIGHT_GRAY),
        (9.425, "$-1 \\ (\\mathrm{mod}\\ q_0)$", AMBER, LIGHT_AMBER),
    ]
    for xx, lbl, ec_col, fc_col in bottom_nodes:
        bnode = FancyBboxPatch((xx - 0.96, 0.70), 1.92, 0.68, boxstyle="round,pad=0.08",
                               fc=fc_col, ec=ec_col, lw=1.3)
        ax.add_patch(bnode)
        ax.text(xx, 1.04, lbl, ha="center", va="center", fontsize=9.0, fontweight="bold", color=DARK)
        arr_p = FancyArrowPatch((xx, 2.30), (xx, 1.44), arrowstyle="-|>", mutation_scale=13,
                                lw=1.6, color=ec_col)
        ax.add_patch(arr_p)
        ax.text(xx + 0.36, 1.88, "$\\pi_{q_0}$", fontsize=9.5, color=ec_col, fontweight="bold")

    ax.text(6.75, 1.04, "$\\cdots$", ha="center", va="center", fontsize=12, color=SLATE)

    arr_miss = FancyArrowPatch((1.85, 5.26), (4.55, 5.26),
                               arrowstyle="-|>", mutation_scale=13,
                               lw=1.7, ls="--", color=SLATE,
                               connectionstyle="arc3,rad=-0.28")
    ax.add_patch(arr_miss)
    ax.text(2.65, 6.52, "$\\nu \\ \\mathrm{mod}\\ q_0 \\neq 1$ 일 때:\n다른 방으로 이동 $\\Rightarrow$ 교집합 $0$개",
            ha="center", va="center", fontsize=8.6, color=SLATE,
            bbox=dict(boxstyle="round,pad=0.22", fc="white", ec="#CBD5E1"))

    arr_hit = FancyArrowPatch((2.45, 5.28), (9.35, 5.28),
                              arrowstyle="-|>", mutation_scale=15,
                              lw=2.3, color=CORAL,
                              connectionstyle="arc3,rad=-0.22")
    ax.add_patch(arr_hit)
    ax.text(7.75, 6.92, "$\\nu \\equiv 1\\ (\\mathrm{mod}\\ q_0)$ 일 때: 전단사 이동 $u(-\\nu)\\Phi_a = \\pi_{q_0}^{-1}(-1)$ $\\Rightarrow$ $|\\Phi_b|$개 적중",
            ha="center", va="center", fontsize=8.9, fontweight="bold", color=CORAL,
            bbox=dict(boxstyle="round,pad=0.24", fc=LIGHT_CORAL, ec=CORAL, lw=1.1))

    fig.tight_layout()
    fig.savefig(OUT_DIR / "03_coset_fibers_and_shift.png", dpi=220)
    plt.close(fig)


# ==============================================================================
# Figure 5: 03_spherical_behrend.png
# ==============================================================================
def make_fig5() -> None:
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(11.8, 5.5), dpi=220,
                                   gridspec_kw={"width_ratios": [1.02, 1.15]})

    style_axes(ax1)
    ax1.set_aspect("equal")

    th = np.linspace(0, np.pi / 2, 300)
    ax1.fill_between(5 * np.cos(th), 0, 5 * np.sin(th), color=LIGHT_BLUE, alpha=0.40, zorder=0)
    ax1.plot(5 * np.cos(th), 5 * np.sin(th), color=NAVY, lw=2.4, zorder=3, label="구면 껍질 $v_0^2 + v_1^2 = 25$")

    for r_other in [np.sqrt(10), np.sqrt(18), np.sqrt(34)]:
        th_o = np.linspace(0, np.pi / 2, 200)
        ax1.plot(r_other * np.cos(th_o), r_other * np.sin(th_o), color="#CBD5E1", lw=0.8, ls=":", zorder=1)

    gx, gy = np.meshgrid(range(6), range(6))
    ax1.scatter(gx.ravel(), gy.ravel(), s=26, color="#94A3B8", zorder=2)

    sphere_pts = [(0, 5), (3, 4), (4, 3), (5, 0)]
    for px, py in sphere_pts:
        ax1.plot(px, py, "o", color=NAVY, ms=9.5, mec="white", mew=1.4, zorder=6)
    ax1.plot([], [], "o", color=NAVY, ms=8, label="구면 격자점 $\\mathcal{S}_{25}$ ($4$개)")

    ax1.text(0.18, 5.18, "$u = (0, 5)$", fontsize=9.0, fontweight="bold", color=NAVY)
    ax1.text(3.12, 4.18, "$(3, 4)$", fontsize=8.6, color=NAVY)
    ax1.text(4.12, 3.05, "$w = (4, 3)$", fontsize=9.0, fontweight="bold", color=NAVY)
    ax1.text(4.55, 0.30, "$(5, 0)$", fontsize=8.6, color=NAVY)

    ax1.plot([0, 4], [5, 3], "--", color=CORAL, lw=2.0, zorder=5)
    ax1.plot(2, 4, "X", color=CORAL, ms=10.5, mec="white", mew=1.2, zorder=7,
             label="중점 $v = (2, 4)$: $\\Vert v \\Vert^2 = 20 < 25$")

    ax1.annotate("등차중항(중점) $v = \\frac{u+w}{2} = (2, 4)$\n$\\Vert v \\Vert^2 = 2^2 + 4^2 = 20 < 25$\n(구면 안쪽으로 빠져 $\\mathcal{S}_{25}$ 탈락)",
                 xy=(2, 4), xytext=(0.35, 1.45),
                 fontsize=8.6, fontweight="bold", color=CORAL,
                 bbox=dict(boxstyle="round,pad=0.24", fc=LIGHT_CORAL, ec=CORAL, lw=1.0),
                 arrowprops=dict(arrowstyle="->", color=CORAL, lw=1.4, connectionstyle="arc3,rad=-0.15"))

    ax1.set_xlim(-0.45, 5.85)
    ax1.set_ylim(-0.45, 5.85)
    ax1.set_xticks(range(6))
    ax1.set_yticks(range(6))
    ax1.legend(loc="upper right", fontsize=8.0, framealpha=0.94, edgecolor="#CBD5E1")
    ax1.set_xlabel("자릿수 좌표 $v_0 \\in [0, H-1]$", fontsize=10.2, fontweight="bold", color=DARK)
    ax1.set_ylabel("자릿수 좌표 $v_1 \\in [0, H-1]$", fontsize=10.2, fontweight="bold", color=DARK)
    ax1.set_title("(a) 구면 껍질 $\\mathcal{S}_R$ 의 엄격 볼록성 ($H=6, R=25$)\n구면 위의 서로 다른 세 점은 일직선(등차수열) 불가",
                  fontsize=10.8, fontweight="bold", color=DARK, pad=10)

    style_axes(ax2)
    H_val = 5
    L_val = 3
    B_val = L_val * H_val
    max_comb = L_val * (H_val - 1)

    slots = [0, 1, 2]
    slot_labels = ["$l = 0$ 자리\n$\\times (LH)^0$", "$l = 1$ 자리\n$\\times (LH)^1$", "$l = 2$ 자리\n$\\times (LH)^2$"]

    ax2.axhline(B_val, color=CORAL, lw=2.0, ls="--", zorder=4)
    ax2.text(2.48, B_val + 0.40, "다음 자리 받아올림 경계 $B = LH$",
             ha="right", va="bottom", fontsize=8.8, fontweight="bold", color=CORAL)

    ax2.axhline(max_comb, color=TEAL, lw=1.3, ls=":", zorder=3)
    ax2.text(2.48, max_comb + 0.32, "가중합 상한 $L(H-1) < LH$ (여유 완충 지대)",
             ha="right", va="bottom", fontsize=8.3, color="#0F766E", fontweight="bold")

    example_comb = [10, 12, 8]

    for idx, x0 in enumerate(slots):
        bg_bar = FancyBboxPatch((x0 - 0.30, 0), 0.60, B_val, boxstyle="square,pad=0",
                                fc="#F8FAFC", ec="#CBD5E1", lw=1.1, zorder=1)
        ax2.add_patch(bg_bar)

        comb_bar = FancyBboxPatch((x0 - 0.30, 0), 0.60, example_comb[idx], boxstyle="square,pad=0",
                                  fc=LIGHT_TEAL, ec=TEAL, lw=1.2, zorder=2,
                                  label="가중합 $\\alpha u_l + \\alpha' w_l \\leq L(H-1)$" if idx == 0 else None)
        ax2.add_patch(comb_bar)

        orig_bar = FancyBboxPatch((x0 - 0.30, 0), 0.60, H_val - 1, boxstyle="square,pad=0",
                                  fc=LIGHT_BLUE, ec=BLUE, lw=1.2, zorder=3,
                                  label="원래 자릿수 구간 $[0, H-1]$" if idx == 0 else None)
        ax2.add_patch(orig_bar)

        ax2.text(x0, (H_val - 1) / 2, "$u_l, v_l, w_l$\n$\\leq H-1$",
                 ha="center", va="center", fontsize=7.9, color=NAVY, fontweight="bold", zorder=4)
        ax2.text(x0, (H_val - 1 + example_comb[idx]) / 2, "가중합\n안전 수용",
                 ha="center", va="center", fontsize=7.6, color="#0F766E", fontweight="bold", zorder=4)

    for x0 in [0, 1]:
        arr_c = FancyArrowPatch((x0 + 0.22, max_comb - 0.2), (x0 + 0.78, 2.2),
                                arrowstyle="-|>", mutation_scale=12,
                                lw=1.4, ls="--", color=GRAY,
                                connectionstyle="arc3,rad=-0.22", zorder=5)
        ax2.add_patch(arr_c)
        ax2.text(x0 + 0.50, 7.8, "Carry $= 0$\n(차단)", ha="center", va="center",
                 fontsize=8.0, fontweight="bold", color=CORAL,
                 bbox=dict(boxstyle="round,pad=0.16", fc="white", ec=CORAL, lw=1.0), zorder=6)

    ax2.text(1.0, 18.4,
             "$(LH)^n \\leq o$ 및 받아올림 없음 $\\Rightarrow$ 법 $o$ 합동식이 자리별 등식 $(\\alpha+\\alpha')v_l = \\alpha u_l + \\alpha' w_l$ 로 격상",
             ha="center", va="center", fontsize=8.2, fontweight="bold", color=DARK,
             bbox=dict(boxstyle="round,pad=0.24", fc=LIGHT_AMBER, ec=AMBER, lw=0.9))

    ax2.set_xlim(-0.62, 2.58)
    ax2.set_ylim(0, 20.2)
    ax2.set_xticks(slots)
    ax2.set_xticklabels(slot_labels, fontsize=9.2)
    ax2.set_yticks([0, H_val - 1, max_comb, B_val])
    ax2.set_yticklabels(["$0$", "$H-1$", "$L(H-1)$", "$LH$"], fontsize=9.0)
    ax2.legend(loc="upper left", bbox_to_anchor=(0.0, 0.86), fontsize=8.0, framealpha=0.94, edgecolor="#CBD5E1")
    ax2.set_ylabel("각 자릿수 계수 크기", fontsize=10.2, fontweight="bold", color=DARK)
    ax2.set_title("(b) 밑 $B = LH$ 진법 전개의 무받아올림(Carry-free) 원리\n($\\alpha + \\alpha' \\leq L$ 일 때 자리 간 간섭 원천 차단)",
                  fontsize=10.8, fontweight="bold", color=DARK, pad=10)

    fig.tight_layout()
    fig.savefig(OUT_DIR / "03_spherical_behrend.png", dpi=220)
    plt.close(fig)


# ==============================================================================
# Figure 6: 04_definite_vs_indefinite.png
# ==============================================================================
def make_fig6() -> None:
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(11.6, 5.5), dpi=220)
    gx, gy = np.meshgrid(range(-4, 5), range(-4, 5))

    for ax in (ax1, ax2):
        style_axes(ax)
        ax.set_aspect("equal")
        ax.axhline(0, color="#CBD5E1", lw=1.0, zorder=1)
        ax.axvline(0, color="#CBD5E1", lw=1.0, zorder=1)
        ax.scatter(gx.ravel(), gy.ravel(), s=22, color="#CBD5E1", zorder=2)
        ax.set_xlim(-4.45, 4.45)
        ax.set_ylim(-4.45, 4.45)
        ax.set_xticks(range(-4, 5, 2))
        ax.set_yticks(range(-4, 5, 2))
        ax.set_xlabel("$x_1$", fontsize=10.5, fontweight="bold", color=DARK)
        ax.set_ylabel("$x_2$", fontsize=10.5, fontweight="bold", color=DARK)

    th = np.linspace(0, 2 * np.pi, 400)
    for r_bg in [1.0, np.sqrt(10), 4.0]:
        ax1.plot(r_bg * np.cos(th), r_bg * np.sin(th), color="#CBD5E1", lw=0.9, ls=":", zorder=1)

    r5 = np.sqrt(5)
    ax1.fill(r5 * np.cos(th), r5 * np.sin(th), color=LIGHT_BLUE, alpha=0.32, zorder=1)
    ax1.plot(r5 * np.cos(th), r5 * np.sin(th), color=NAVY, lw=2.5, zorder=4, label="$x_1^2 + x_2^2 = 5$ (닫힌 구면)")

    pts_def = [(1, 2), (2, 1), (-1, 2), (-2, 1), (-1, -2), (-2, -1), (1, -2), (2, -1)]
    ax1.scatter([p[0] for p in pts_def], [p[1] for p in pts_def],
                s=65, color=NAVY, edgecolors="white", linewidths=1.2, zorder=6,
                label="정수 격자점: 유한 개 ($8$개)")
    ax1.plot(0, 0, "o", color=TEAL, ms=7, zorder=6)
    ax1.text(0.22, -0.45, "유일한 영노름 $(0,0)$", fontsize=8.4, color="#0F766E", fontweight="bold")

    ax1.text(0, -3.85,
             "유계·콤팩트 구면 $\\Rightarrow$ 합이 항상 유한\n(주증명 $X_j$ 사슬: $p$-진 가분성 정밀 추적)",
             ha="center", va="center", fontsize=8.6, fontweight="bold", color=NAVY,
             bbox=dict(boxstyle="round,pad=0.25", fc="white", ec="#93C5FD", alpha=0.95))

    ax1.legend(loc="upper right", fontsize=8.2, framealpha=0.94, edgecolor="#CBD5E1")
    ax1.set_title("(a) 완전 정부호 형식 $\\langle x, x \\rangle = x_1^2 + x_2^2$\n부호수 $(2, 0)$ : 닫힌 구면과 유한 격자점",
                  fontsize=11, fontweight="bold", color=DARK, pad=10)

    t_line = np.linspace(-4.4, 4.4, 200)
    ax2.plot(t_line, t_line, "--", color=CORAL, lw=1.8, zorder=3, label="등방 원뿔 $x_1^2 - x_2^2 = 0$ ($x_1 = \\pm x_2$)")
    ax2.plot(t_line, -t_line, "--", color=CORAL, lw=1.8, zorder=3)

    iso_pts = [(k, s * k) for k in [-4, -3, -2, -1, 1, 2, 3, 4] for s in (-1, 1)]
    ax2.scatter([p[0] for p in iso_pts], [p[1] for p in iso_pts],
                s=52, marker="D", facecolors="white", edgecolors=CORAL, linewidths=1.5, zorder=6,
                label="등방 격자점 ($x \\neq 0$ 인데 노름 $0$, 무한 개)")

    y_hyp = np.linspace(-4.1, 4.1, 300)
    x_hyp = np.sqrt(3.0 + y_hyp ** 2)
    ax2.plot(x_hyp, y_hyp, color=BLUE, lw=2.4, zorder=4, label="$x_1^2 - x_2^2 = 3$ (무한 쌍곡면)")
    ax2.plot(-x_hyp, y_hyp, color=BLUE, lw=2.4, zorder=4)

    ax2.plot(y_hyp, x_hyp, color="#93C5FD", lw=1.1, ls=":", zorder=2)
    ax2.plot(y_hyp, -x_hyp, color="#93C5FD", lw=1.1, ls=":", zorder=2)

    hyp_pts = [(2, 1), (2, -1), (-2, 1), (-2, -1)]
    ax2.scatter([p[0] for p in hyp_pts], [p[1] for p in hyp_pts],
                s=62, color=BLUE, edgecolors="white", linewidths=1.2, zorder=6)

    ax2.annotate("등방 벡터 예: $(1, 1)^\\top$\n$1^2 - 1^2 = 0$",
                 xy=(1.02, 1.08), xytext=(0.0, 2.35),
                 ha="center", va="center",
                 fontsize=8.3, fontweight="bold", color=CORAL,
                 bbox=dict(boxstyle="round,pad=0.2", fc=LIGHT_CORAL, ec=CORAL, lw=0.9),
                 arrowprops=dict(arrowstyle="->", color=CORAL, lw=1.3), zorder=8)

    ax2.text(0, -3.85,
             "비콤팩트 쌍곡면 $\\Rightarrow$ 무한히 뻗어 나감\n(주증명 $Y_j$ 사슬: 스펙트럼 · 푸앵카레 급수 무대)",
             ha="center", va="center", fontsize=8.6, fontweight="bold", color=NAVY,
             bbox=dict(boxstyle="round,pad=0.25", fc="white", ec="#93C5FD", alpha=0.95))

    ax2.legend(loc="upper right", fontsize=7.9, framealpha=0.95, edgecolor="#CBD5E1")
    ax2.set_title("(b) 부정부호 형식 $\\langle x, x \\rangle = x_1^2 - x_2^2$\n부호수 $(1, 1)$ : 등방 원뿔과 무한 쌍곡면",
                  fontsize=11, fontweight="bold", color=DARK, pad=10)

    fig.tight_layout()
    fig.savefig(OUT_DIR / "04_definite_vs_indefinite.png", dpi=220)
    plt.close(fig)


# ==============================================================================
# Figure 7: 04_gram_hadamard_fischer.png
# ==============================================================================
def make_fig7() -> None:
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(11.8, 5.4), dpi=220)

    style_axes(ax1)
    ax1.set_aspect("equal")

    w1_len = 3.2
    w2_len = 2.35
    theta = np.deg2rad(42)
    w2x, w2y = w2_len * np.cos(theta), w2_len * np.sin(theta)

    rect = patches.Rectangle((0, 0), w1_len, w2_len, facecolor=LIGHT_GRAY,
                             edgecolor=GRAY, lw=1.4, ls="--", alpha=0.65, zorder=1)
    ax1.add_patch(rect)
    ax1.text(w1_len / 2, w2_len + 0.16, "직교 시 최대 넓이 $= \\Vert w_1 \\Vert \\Vert w_2 \\Vert$",
             ha="center", va="bottom", fontsize=9.0, color=SLATE, fontweight="bold")

    arc_th = np.linspace(0, np.pi / 2, 100)
    ax1.plot(w2_len * np.cos(arc_th), w2_len * np.sin(arc_th), ":", color=CORAL, lw=1.3, zorder=2)

    arr_orth = FancyArrowPatch((0, 0), (0, w2_len), arrowstyle="-|>", mutation_scale=12,
                               lw=1.4, ls="--", color=SLATE, zorder=3)
    ax1.add_patch(arr_orth)
    ax1.text(-0.12, w2_len * 0.55, "$\\Vert w_2 \\Vert$", ha="right", va="center", fontsize=9.5, color=SLATE)

    para_xy = np.array([[0, 0], [w1_len, 0], [w1_len + w2x, w2y], [w2x, w2y]])
    para = patches.Polygon(para_xy, closed=True, facecolor=LIGHT_BLUE,
                           edgecolor=NAVY, lw=1.6, alpha=0.72, zorder=2)
    ax1.add_patch(para)
    ax1.text(2.86, w2y * 0.42, "실제 넓이 $= \\sqrt{\\mathrm{Gram}(w_1, w_2)}$\n$= \\Vert w_1 \\Vert \\Vert w_2^\\perp \\Vert \\leq \\Vert w_1 \\Vert \\Vert w_2 \\Vert$",
             ha="center", va="center", fontsize=8.4, fontweight="bold", color=NAVY, zorder=5)

    ax1.add_patch(FancyArrowPatch((0, 0), (w1_len, 0), arrowstyle="-|>", mutation_scale=14, lw=2.5, color=NAVY, zorder=6))
    ax1.add_patch(FancyArrowPatch((0, 0), (w2x, w2y), arrowstyle="-|>", mutation_scale=14, lw=2.5, color=CORAL, zorder=6))
    ax1.text(w1_len * 0.5, -0.30, "밑변 벡터 $w_1$  (길이 $\\Vert w_1 \\Vert$)", ha="center", fontsize=9.2, fontweight="bold", color=NAVY)
    ax1.text(0.62, 1.32, "$w_2$\n(길이 $\\Vert w_2 \\Vert$)", ha="center", fontsize=8.9, fontweight="bold", color=CORAL,
             bbox=dict(boxstyle="round,pad=0.14", fc="#FAFBFD", ec="none", alpha=0.88))

    ax1.plot([w2x, w2x], [0, w2y], color=TEAL, lw=2.2, zorder=5)
    sq = 0.16
    ax1.plot([w2x, w2x + sq, w2x + sq], [sq, sq, 0], color=TEAL, lw=1.2, zorder=5)
    ax1.text(w2x + 0.14, w2y * 0.84, "$\\Vert w_2^\\perp \\Vert = \\Vert w_2 \\Vert \\sin\\theta$",
             fontsize=8.5, fontweight="bold", color="#0F766E",
             bbox=dict(boxstyle="round,pad=0.15", fc="white", ec="none", alpha=0.90))

    th_small = np.linspace(0, theta, 40)
    ax1.plot(0.55 * np.cos(th_small), 0.55 * np.sin(th_small), color=CORAL, lw=1.2)
    ax1.text(0.68, 0.24, "$\\theta$", fontsize=9.8, color=CORAL, fontweight="bold")

    ax1.set_xlim(-0.68, 5.38)
    ax1.set_ylim(-0.55, 3.05)
    ax1.set_xticks([])
    ax1.set_yticks([])
    ax1.set_title("(a) 아다마르 부등식 (Hadamard's Inequality)\n$\\det(\\langle w_i, w_k \\rangle) \\leq \\prod_i \\Vert w_i \\Vert^2$ : 기울어지면 부피 감소",
                  fontsize=11, fontweight="bold", color=DARK, pad=10)

    ax2.set_xlim(-0.8, 6.4)
    ax2.set_ylim(-0.9, 4.6)
    ax2.axis("off")

    bg2 = FancyBboxPatch((-0.65, -0.75), 6.9, 5.15, boxstyle="round,pad=0.12",
                         fc="#FAFBFD", ec="#CBD5E1", lw=1.0)
    ax2.add_patch(bg2)

    O = np.array([0.5, 0.55])
    ey1 = np.array([3.1, 0.0])
    ey2 = np.array([1.25, 0.95])

    plane_poly = np.array([
        O - 0.35 * ey1 - 0.25 * ey2,
        O + 1.32 * ey1 - 0.25 * ey2,
        O + 1.32 * ey1 + 1.32 * ey2,
        O - 0.35 * ey1 + 1.32 * ey2,
    ])
    ax2.add_patch(patches.Polygon(plane_poly, closed=True, fc=LIGHT_GRAY, ec="#CBD5E1", lw=1.0, zorder=1))
    ax2.text(4.75, 0.22, "부분공간 $W_y = \\mathrm{span}(y)$", fontsize=8.6, color=SLATE, ha="center")

    base_poly = np.array([O, O + ey1, O + ey1 + ey2, O + ey2])
    ax2.add_patch(patches.Polygon(base_poly, closed=True, fc=LIGHT_BLUE, ec=NAVY, lw=1.8, alpha=0.82, zorder=2))
    ax2.add_patch(FancyArrowPatch(tuple(O), tuple(O + ey1), arrowstyle="-|>", mutation_scale=13, lw=2.2, color=NAVY, zorder=4))
    ax2.add_patch(FancyArrowPatch(tuple(O), tuple(O + ey2), arrowstyle="-|>", mutation_scale=13, lw=2.2, color=NAVY, zorder=4))
    ax2.text(3.22, 0.98, "짧은 기저 묶음 $y$ 의 밑면\n부피 제곱 $= \\det(A)$",
             ha="center", va="center", fontsize=8.6, fontweight="bold", color=NAVY, zorder=5)

    pr_z = np.array([1.45, 0.42])
    z_perp = np.array([0.0, 2.55])
    Z_tip = O + pr_z + z_perp
    P_foot = O + pr_z

    top_poly = base_poly + (pr_z + z_perp)
    ax2.add_patch(patches.Polygon(top_poly, closed=True, fc="#EFF6FF", ec="#93C5FD", lw=1.1, ls="--", alpha=0.45, zorder=2))
    for v_b, v_t in zip(base_poly[1:], top_poly[1:]):
        ax2.plot([v_b[0], v_t[0]], [v_b[1], v_t[1]], ls=":", color="#93C5FD", lw=1.1, zorder=2)

    ax2.add_patch(FancyArrowPatch(tuple(O), tuple(P_foot), arrowstyle="-|>", mutation_scale=11,
                                  lw=1.6, ls="--", color=AMBER, zorder=4))
    ax2.text(1.40, 0.36, "$\\mathrm{pr}_{W_y} z$ (비대각 블록 $B$)", fontsize=8.1, color="#92400E", fontweight="bold")

    ax2.add_patch(FancyArrowPatch(tuple(P_foot), tuple(Z_tip), arrowstyle="-|>", mutation_scale=13,
                                  lw=2.4, color=TEAL, zorder=5))
    ax2.plot([P_foot[0] - 0.18, P_foot[0] - 0.18, P_foot[0]],
             [P_foot[1] + 0.0, P_foot[1] + 0.18, P_foot[1] + 0.18], color=TEAL, lw=1.2, zorder=5)
    ax2.text(P_foot[0] + 0.18, P_foot[1] + 1.45,
             "수직 높이 $z^\\perp$\n$\\det(D - B^* A^{-1} B) \\leq \\det(D)$",
             fontsize=8.6, fontweight="bold", color="#0F766E",
             bbox=dict(boxstyle="round,pad=0.2", fc="white", ec=TEAL, lw=0.9), zorder=6)

    ax2.add_patch(FancyArrowPatch(tuple(O), tuple(Z_tip), arrowstyle="-|>", mutation_scale=14,
                                  lw=2.5, color=CORAL, zorder=6))
    ax2.text(0.32, 2.55, "보완 기저 $z$\n원래 부피 제곱\n$= \\det(D)$",
             ha="center", va="center", fontsize=8.8, fontweight="bold", color=CORAL,
             bbox=dict(boxstyle="round,pad=0.2", fc=LIGHT_CORAL, ec=CORAL, lw=0.9), zorder=6)

    ax2.text(2.8, -0.42,
             "합친 기저 $(y, z)$ 그람 행렬식: $\\det(M) = \\det(A)\\det(D - B^*A^{-1}B) \\leq \\det(A)\\det(D)$",
             ha="center", va="center", fontsize=8.5, fontweight="bold", color=DARK,
             bbox=dict(boxstyle="round,pad=0.24", fc="white", ec="#94A3B8"))

    ax2.set_title("(b) 피셔 블록 부등식 (Fischer's Inequality)\n부분공간 밖 수직 높이만 전체 부피에 기여 ($\\mathrm{cov}(y,z) \\leq c + n'h$)",
                  fontsize=11, fontweight="bold", color=DARK, pad=6)

    fig.tight_layout()
    fig.savefig(OUT_DIR / "04_gram_hadamard_fischer.png", dpi=220)
    plt.close(fig)


def main() -> None:
    make_fig1()
    make_fig2()
    make_fig3()
    make_fig4()
    make_fig5()
    make_fig6()
    make_fig7()
    print(f"Successfully generated all 7 figures in {OUT_DIR}")


if __name__ == "__main__":
    main()
