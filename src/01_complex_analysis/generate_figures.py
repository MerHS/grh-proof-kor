# /// script
# requires-python = ">=3.11"
# dependencies = [
#     "matplotlib>=3.8",
#     "numpy>=1.26",
# ]
# ///
"""textbook/01_complex_analysis 단원용 시각 자료(총 4종) 생성 스크립트."""

from __future__ import annotations

import math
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
    LIGHT_BLUE,
    LIGHT_CORAL,
    NAVY,
    SLATE,
    TEAL,
    configure_matplotlib,
    style_axes,
)

configure_matplotlib()

import matplotlib.gridspec as gridspec  # noqa: E402
import matplotlib.pyplot as plt  # noqa: E402
import numpy as np  # noqa: E402
from matplotlib.patches import Circle  # noqa: E402

OUT_DIR = IMG_ROOT / "01_complex_analysis"
OUT_DIR.mkdir(parents=True, exist_ok=True)

DARK_RED = "#B91C1C"
GRID_COL = "#E2E8F0"
SPINE_COL = "#CBD5E1"

sp_gamma = np.vectorize(math.gamma)


def make_fig1() -> None:
    """01_complex_diff_and_continuation.png 렌더링."""
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(12.4, 5.7), dpi=220)
    style_axes(ax1)
    style_axes(ax2)

    # (a) 평균변화율 복소평면에서의 방향 일치 vs 충돌
    ax1.axhline(0, color=GRAY, lw=0.9, zorder=1)
    ax1.axvline(0, color=GRAY, lw=0.9, zorder=1)

    th = np.linspace(0, 2 * np.pi, 300)
    ax1.plot(np.cos(th), np.sin(th), ls="--", lw=1.3, color=GRAY, zorder=2)

    ax1.scatter([1.0, -1.0], [0.0, 0.0], s=70, color=CORAL, zorder=5)
    ax1.scatter([0.0], [-1.0], s=60, color=AMBER, zorder=5)

    ax1.annotate(
        "", xy=(0.96, 0.0), xytext=(0.0, 0.0),
        arrowprops=dict(arrowstyle="-|>", lw=2.0, color=CORAL, mutation_scale=13),
        zorder=4,
    )
    ax1.annotate(
        "", xy=(-0.96, 0.0), xytext=(0.0, 0.0),
        arrowprops=dict(arrowstyle="-|>", lw=2.0, color=CORAL, mutation_scale=13),
        zorder=4,
    )

    ax1.annotate(
        r"$f(z)=\bar{z}$ 가로 극한 ($h=\Delta x$)" + "\n" + r"$\bar{h}/h = +1$",
        xy=(1.0, -0.03), xytext=(0.52, -0.68),
        fontsize=9.2, color=DARK_RED, ha="center",
        bbox=dict(boxstyle="round,pad=0.32", fc="white", ec=CORAL, lw=1.0, alpha=0.95),
        arrowprops=dict(arrowstyle="->", color=CORAL, lw=1.2),
    )
    ax1.annotate(
        r"$f(z)=\bar{z}$ 세로 극한 ($h=i\Delta y$)" + "\n" + r"$\bar{h}/h = -1$ (충돌)",
        xy=(-1.0, 0.03), xytext=(-0.82, 0.72),
        fontsize=9.2, color=DARK_RED, ha="center",
        bbox=dict(boxstyle="round,pad=0.32", fc="white", ec=CORAL, lw=1.0, alpha=0.95),
        arrowprops=dict(arrowstyle="->", color=CORAL, lw=1.2),
    )
    ax1.annotate(
        r"대각선 ($h=t(1+i)$): $-i$",
        xy=(0.0, -1.0), xytext=(-0.78, -1.32),
        fontsize=8.8, color=AMBER, ha="center",
        bbox=dict(boxstyle="round,pad=0.28", fc="white", ec=AMBER, lw=0.95, alpha=0.95),
        arrowprops=dict(arrowstyle="->", color=AMBER, lw=1.1),
    )

    w0_x, w0_y = 1.25, 1.05
    r_vals = np.linspace(0.55, 0.04, 100)
    ax1.plot(w0_x + r_vals, np.full_like(r_vals, w0_y), color=BLUE, lw=1.8, zorder=4)
    ax1.plot(np.full_like(r_vals, w0_x), w0_y - r_vals, color=TEAL, lw=1.8, zorder=4)
    ax1.plot(w0_x - 0.75 * r_vals, w0_y + 0.65 * r_vals, color=NAVY, lw=1.8, zorder=4)
    sp_t = np.linspace(0.52, 0.04, 120)
    ax1.plot(
        w0_x + sp_t * np.cos(8 * sp_t),
        w0_y + sp_t * np.sin(8 * sp_t),
        color="#4F46E5", lw=1.5, ls=":", zorder=4,
    )
    ax1.scatter([w0_x], [w0_y], s=95, color=NAVY, zorder=6)

    ax1.annotate(
        r"정칙함수 $f(z)=z^2$:" + "\n" + r"모든 방향 극한이 $2z_0$ 한 점에 일치",
        xy=(w0_x, w0_y + 0.05), xytext=(0.45, 1.52),
        fontsize=9.5, color=NAVY, ha="center",
        bbox=dict(boxstyle="round,pad=0.35", fc="#EFF6FF", ec=BLUE, lw=1.15, alpha=0.97),
        arrowprops=dict(arrowstyle="->", color=BLUE, lw=1.3),
    )

    ax1.set_xlim(-1.75, 2.05)
    ax1.set_ylim(-1.62, 1.92)
    ax1.set_aspect("equal")
    ax1.set_xlabel(r"평균변화율 실수부 $\mathrm{Re}\left(\frac{f(z_0+h)-f(z_0)}{h}\right)$", fontsize=10.5, color=SLATE)
    ax1.set_ylabel(r"허수부 $\mathrm{Im}\left(\frac{f(z_0+h)-f(z_0)}{h}\right)$", fontsize=10.5, color=SLATE)
    ax1.set_title("(a) 복소미분의 방향 일치 조건\n(평균변화율 복소평면에서의 수렴 vs 충돌)", fontsize=11.5, pad=10, color=DARK, fontweight="bold")

    # (b) 등비급수 수렴 원판과 유일한 해석적 연속
    ax2.set_facecolor("#ECFDF5")
    ax2.axhline(0, color=GRAY, lw=0.9, zorder=1)
    ax2.axvline(0, color=GRAY, lw=0.9, zorder=1)

    disk = Circle((0, 0), 1.0, facecolor=LIGHT_BLUE, edgecolor=BLUE, lw=2.0, ls="--", zorder=2)
    ax2.add_patch(disk)

    centers = [(-0.45, 0.45, 0.72), (-1.05, 0.65, 0.85), (-1.55, 0.15, 0.75)]
    for cx, cy, cr in centers:
        c_patch = Circle((cx, cy), cr, facecolor="#93C5FD", alpha=0.22, edgecolor="#3B82F6", lw=1.1, ls=":", zorder=3)
        ax2.add_patch(c_patch)
    ax2.plot([0.0, -0.45, -1.05, -1.55], [0.0, 0.45, 0.65, 0.15], "-o", color=NAVY, lw=1.4, markersize=4.5, zorder=4)

    ax2.scatter([1.0], [0.0], s=140, marker="X", color=CORAL, edgecolor="white", linewidth=0.8, zorder=7)
    ax2.scatter([2.0], [0.0], s=65, color=TEAL, zorder=6)

    ax2.text(
        0.0, -0.52,
        r"급수 수렴 원판 $|z| < 1$" + "\n" + r"($1 + z + z^2 + \cdots$ 수렴)",
        fontsize=9.2, color=NAVY, ha="center", va="center",
        bbox=dict(boxstyle="round,pad=0.32", fc="white", ec=BLUE, lw=1.0, alpha=0.95),
        zorder=6,
    )
    ax2.annotate(
        "테일러 원판 사슬 전파\n(항등 정리에 의해 값 유일 고정)",
        xy=(-1.05, 0.65), xytext=(-1.25, 1.52),
        fontsize=9.0, color=NAVY, ha="center",
        bbox=dict(boxstyle="round,pad=0.3", fc="white", ec="#3B82F6", lw=1.0, alpha=0.95),
        arrowprops=dict(arrowstyle="->", color="#3B82F6", lw=1.2),
        zorder=6,
    )
    ax2.annotate(
        r"단순극점 $z = 1$" + "\n(급수 수렴반경 장벽)",
        xy=(1.0, 0.06), xytext=(1.35, 1.15),
        fontsize=9.2, color=DARK_RED, ha="center",
        bbox=dict(boxstyle="round,pad=0.32", fc="white", ec=CORAL, lw=1.1, alpha=0.96),
        arrowprops=dict(arrowstyle="->", color=CORAL, lw=1.3),
        zorder=7,
    )
    ax2.annotate(
        r"급수 발산점 $z = 2$" + "\n" + r"$\tilde{S}(2) = \frac{1}{1-2} = -1$",
        xy=(2.0, -0.05), xytext=(1.62, -1.18),
        fontsize=9.2, color=TEAL, ha="center",
        bbox=dict(boxstyle="round,pad=0.32", fc="white", ec=TEAL, lw=1.1, alpha=0.96),
        arrowprops=dict(arrowstyle="->", color=TEAL, lw=1.2),
        zorder=7,
    )
    ax2.text(
        0.22, -1.72,
        r"유일한 해석적 연속 영역 $\mathbb{C} \setminus \{1\}$: $\tilde{S}(z) = \frac{1}{1 - z}$",
        fontsize=9.3, color=TEAL, ha="center",
        bbox=dict(boxstyle="round,pad=0.28", fc="white", ec="#99F6E4", lw=1.0, alpha=0.94),
        zorder=6,
    )

    ax2.set_xlim(-2.45, 2.65)
    ax2.set_ylim(-1.98, 1.98)
    ax2.set_aspect("equal")
    ax2.set_xlabel(r"$\mathrm{Re}(z)$", fontsize=10.5, color=SLATE)
    ax2.set_ylabel(r"$\mathrm{Im}(z)$", fontsize=10.5, color=SLATE)
    ax2.set_title(r"(b) 등비급수 $\sum z^n$ 의 수렴 원판과 유일한 해석적 연속" + "\n" + r"(급수 영역 너머 $\mathbb{C}\setminus\{1\}$ 로의 확장)", fontsize=11.5, pad=10, color=DARK, fontweight="bold")

    fig.tight_layout(pad=1.6)
    fig.savefig(OUT_DIR / "01_complex_diff_and_continuation.png", dpi=220)
    plt.close(fig)


def make_fig2() -> None:
    """01_removable_vs_pole.png 렌더링."""
    fig = plt.figure(figsize=(12.4, 5.6), dpi=220, facecolor="white")
    ax1 = fig.add_subplot(1, 2, 1, projection="3d", computed_zorder=False)
    ax2 = fig.add_subplot(1, 2, 2, projection="3d", computed_zorder=False)

    u = np.linspace(-1.0, 1.0, 95)
    v = np.linspace(-1.0, 1.0, 95)
    U, V = np.meshgrid(u, v)
    Z = U + 1j * V
    R_abs = np.abs(Z)

    W1 = np.where(R_abs < 1e-6, 1.0, np.abs((np.exp(Z) - 1.0) / np.where(R_abs < 1e-6, 1.0, Z)))
    ax1.plot([1.0, 1.0], [0.0, 0.0], [0.0, 1.0], ls="--", color=NAVY, lw=1.5, zorder=2)
    ax1.plot_surface(
        1.0 + U, V, W1,
        cmap="Blues", alpha=0.82, edgecolor="#3B82F6", linewidth=0.15, antialiased=True, zorder=3,
    )
    ax1.scatter([1.0], [0.0], [1.02], s=95, color="#FEF08A", edgecolor=NAVY, linewidth=2.2, zorder=10)

    ax1.text2D(
        0.5, 0.87,
        r"극한 $r = \lim_{z\to 1}(z-1)g(z) = 0$" + "\n" + r"$\Rightarrow$ 구멍 $(1, 0)$ 이 유한값 $1$ 로 매끄럽게 메워짐",
        transform=ax1.transAxes, ha="center", fontsize=9.3, color=NAVY,
        bbox=dict(boxstyle="round,pad=0.33", fc="white", ec=BLUE, lw=1.05, alpha=0.95),
    )
    ax1.set_xlim(0.0, 2.0)
    ax1.set_ylim(-1.0, 1.0)
    ax1.set_zlim(0.0, 3.2)
    ax1.set_xticks([0.0, 0.5, 1.0, 1.5, 2.0])
    ax1.set_yticks([-1.0, -0.5, 0.0, 0.5, 1.0])
    ax1.view_init(elev=25, azim=-52)
    ax1.set_xlabel(r"$\mathrm{Re}(z)$", fontsize=9.5, labelpad=4)
    ax1.set_ylabel(r"$\mathrm{Im}(z)$", fontsize=9.5, labelpad=4)
    ax1.set_zlabel(r"$|g(z)|$", fontsize=9.5, labelpad=3)
    ax1.set_title(r"(a) 제거가능 특이점 ($r = 0$, 가짜 구멍)" + "\n" + r"예: $g(z) = \frac{F(z)}{z - 1}$ ($F(1) = 0$)", fontsize=11.3, pad=10, color=DARK, fontweight="bold")

    cap = 5.2
    W2 = np.minimum(1.0 / np.maximum(R_abs, 0.08), cap)
    ax2.plot_surface(
        1.0 + U, V, W2,
        cmap="Reds", alpha=0.86, edgecolor="#EF4444", linewidth=0.15, antialiased=True, zorder=3,
    )
    r_collar = 1.0 / cap
    th = np.linspace(0, 2 * np.pi, 120)
    ax2.plot(1.0 + r_collar * np.cos(th), r_collar * np.sin(th), np.full_like(th, cap), color=DARK_RED, lw=2.0, zorder=10)

    ax2.text2D(
        0.5, 0.87,
        r"극한 $r = \lim_{z\to \rho}(z-\rho)g(z) \neq 0$" + "\n" + r"$\Rightarrow |g(z)| \approx \frac{|r|}{|z-\rho|} \to +\infty$ 화산 폭발",
        transform=ax2.transAxes, ha="center", fontsize=9.3, color=DARK_RED,
        bbox=dict(boxstyle="round,pad=0.33", fc="white", ec=CORAL, lw=1.05, alpha=0.95),
    )
    ax2.set_xlim(0.0, 2.0)
    ax2.set_ylim(-1.0, 1.0)
    ax2.set_zlim(0.0, 5.8)
    ax2.set_xticks([0.0, 0.5, 1.0, 1.5, 2.0])
    ax2.set_yticks([-1.0, -0.5, 0.0, 0.5, 1.0])
    ax2.view_init(elev=25, azim=-52)
    ax2.set_xlabel(r"$\mathrm{Re}(z)$", fontsize=9.5, labelpad=4)
    ax2.set_ylabel(r"$\mathrm{Im}(z)$", fontsize=9.5, labelpad=4)
    ax2.set_zlabel(r"$|g(z)|$", fontsize=9.5, labelpad=3)
    ax2.set_title(r"(b) 단순극점 ($r \neq 0$, 진짜 특이점)" + "\n" + r"예: $g(z) = \frac{r}{z - \rho} + h_0(z)$", fontsize=11.3, pad=10, color=DARK, fontweight="bold")

    fig.subplots_adjust(left=0.04, right=0.96, bottom=0.07, top=0.86, wspace=0.18)
    fig.savefig(OUT_DIR / "01_removable_vs_pole.png", dpi=220)
    plt.close(fig)


def make_fig3() -> None:
    """02_log_derivative_residues.png 렌더링."""
    fig = plt.figure(figsize=(12.4, 5.7), dpi=220, facecolor="white")
    gs = gridspec.GridSpec(2, 2, width_ratios=[1.0, 1.05], height_ratios=[1.35, 1.0], wspace=0.24, hspace=0.22)

    ax_left = fig.add_subplot(gs[:, 0])
    ax_top_r = fig.add_subplot(gs[0, 1])
    ax_bot_r = fig.add_subplot(gs[1, 1], sharex=ax_top_r)

    style_axes(ax_left)
    style_axes(ax_top_r)
    style_axes(ax_bot_r)

    x = np.linspace(-1.75, 2.45, 700)
    E_abs = np.abs((x + 1.0) * (x - 1.5) ** 3)

    ax_left.axhline(0, color=GRAY, lw=1.0, zorder=1)
    ax_left.plot(x, E_abs, color=NAVY, lw=2.4, zorder=3)
    ax_left.fill_between(x, 0, np.minimum(E_abs, 7.5), color=LIGHT_BLUE, alpha=0.45, zorder=2)

    ax_left.scatter([-1.0, 1.5], [0.0, 0.0], s=75, color=CORAL, zorder=5)
    ax_left.scatter([0.0], [1.5 ** 3], s=65, color=TEAL, zorder=5)

    ax_left.annotate(
        "단순영점 $x = -1$\n($m = 1$: 뾰족한 접촉)",
        xy=(-1.0, 0.08), xytext=(-1.05, 2.55),
        fontsize=9.2, color=DARK_RED, ha="center",
        bbox=dict(boxstyle="round,pad=0.3", fc="white", ec=CORAL, lw=1.0, alpha=0.95),
        arrowprops=dict(arrowstyle="->", color=CORAL, lw=1.2),
    )
    ax_left.annotate(
        "무영점 $x = 0$\n($|E(0)| = 3.38 > 0$, $m = 0$)",
        xy=(0.0, 3.375), xytext=(0.15, 5.55),
        fontsize=9.0, color=TEAL, ha="center",
        bbox=dict(boxstyle="round,pad=0.3", fc="white", ec=TEAL, lw=1.0, alpha=0.95),
        arrowprops=dict(arrowstyle="->", color=TEAL, lw=1.2),
    )
    ax_left.annotate(
        "삼중영점 $x = 1.5$\n($m = 3$: 납작한 3차 접촉)",
        xy=(1.5, 0.05), xytext=(1.42, 2.35),
        fontsize=9.2, color=DARK_RED, ha="center",
        bbox=dict(boxstyle="round,pad=0.3", fc="white", ec=CORAL, lw=1.0, alpha=0.95),
        arrowprops=dict(arrowstyle="->", color=CORAL, lw=1.2),
    )
    ax_left.text(
        0.35, -0.82,
        r"함수값 대입만으로는 둘 다 $E(\rho)=0$ (중복도 구분 불가)",
        fontsize=9.0, color=SLATE, ha="center",
        bbox=dict(boxstyle="round,pad=0.26", fc="white", ec=SPINE_COL, lw=0.95),
    )

    ax_left.set_xlim(-1.75, 2.45)
    ax_left.set_ylim(-1.25, 7.2)
    ax_left.set_xlabel(r"실수부 $x$", fontsize=10.5, color=SLATE)
    ax_left.set_ylabel(r"원함수 크기 $|E(x)|$", fontsize=10.5, color=SLATE)
    ax_left.set_title(r"(a) 원함수 $E(z) = (z + 1)(z - 1.5)^3$ 의 영점들", fontsize=11.4, pad=10, color=DARK, fontweight="bold")

    ax_top_r.axhline(0, color=GRAY, lw=0.9, zorder=1)
    ax_top_r.axvline(-1.0, color=CORAL, ls="--", lw=1.3, zorder=2)
    ax_top_r.axvline(1.5, color=CORAL, ls="--", lw=1.3, zorder=2)

    for xs in [np.linspace(-1.75, -1.07, 200), np.linspace(-0.93, 1.40, 300), np.linspace(1.60, 2.45, 200)]:
        ys = 1.0 / (xs + 1.0) + 3.0 / (xs - 1.5)
        ax_top_r.plot(xs, ys, color=BLUE, lw=2.0, zorder=3)

    ax_top_r.text(
        -0.96, 11.2, r"단순극점 $\frac{1}{z+1}$",
        fontsize=9.0, color=DARK_RED, ha="left",
        bbox=dict(boxstyle="round,pad=0.22", fc="white", ec=CORAL, lw=0.9, alpha=0.93),
    )
    ax_top_r.text(
        1.44, 11.2, r"단순극점 $\frac{3}{z-1.5}$",
        fontsize=9.0, color=DARK_RED, ha="right",
        bbox=dict(boxstyle="round,pad=0.22", fc="white", ec=CORAL, lw=0.9, alpha=0.93),
    )
    ax_top_r.set_ylim(-16.5, 16.5)
    ax_top_r.set_ylabel(r"$\frac{E'(x)}{E(x)}$", fontsize=11.0, color=SLATE)
    ax_top_r.set_title(r"(b) 로그 도함수 변환과 유수 $\mathrm{ord}_\rho E$ 정수 판독", fontsize=11.4, pad=10, color=DARK, fontweight="bold")
    plt.setp(ax_top_r.get_xticklabels(), visible=False)

    ax_bot_r.axhline(0, color=GRAY, lw=1.0, zorder=1)
    for ytick in [1, 2, 3]:
        ax_bot_r.axhline(ytick, color=GRID_COL, lw=0.8, ls=":", zorder=1)

    ax_bot_r.bar([-1.0, 1.5], [1.0, 3.0], width=0.16, color=LIGHT_CORAL, edgecolor=CORAL, lw=1.5, zorder=3)
    ax_bot_r.scatter([-1.0, 1.5], [1.0, 3.0], s=70, color=CORAL, zorder=5)
    ax_bot_r.scatter([0.0], [0.0], s=65, color=TEAL, zorder=5)

    ax_bot_r.text(-1.0, 1.35, r"유수 $= 1$" + "\n" + r"($\mathrm{ord}_{-1} E = 1$)", fontsize=8.8, color=DARK_RED, ha="center", fontweight="bold")
    ax_bot_r.text(0.0, 0.45, r"유수 $= 0$" + "\n" + r"($\mathrm{ord}_0 E = 0$)", fontsize=8.8, color=TEAL, ha="center")
    ax_bot_r.text(1.5, 3.25, r"유수 $= 3$" + "\n" + r"($\mathrm{ord}_{1.5} E = 3$)", fontsize=8.8, color=DARK_RED, ha="center", fontweight="bold")

    ax_bot_r.set_xlim(-1.75, 2.45)
    ax_bot_r.set_ylim(-0.45, 4.15)
    ax_bot_r.set_yticks([0, 1, 2, 3])
    ax_bot_r.set_xlabel(r"점 $\rho$ 의 위치 ($x$)", fontsize=10.5, color=SLATE)
    ax_bot_r.set_ylabel(r"유수 $\mathrm{ord}_\rho E$", fontsize=10.2, color=SLATE)

    fig.subplots_adjust(left=0.07, right=0.97, bottom=0.11, top=0.89)
    fig.savefig(OUT_DIR / "02_log_derivative_residues.png", dpi=220)
    plt.close(fig)


def make_fig4() -> None:
    """03_gamma_and_laplace_abscissa.png 렌더링."""
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(12.4, 5.7), dpi=220)
    style_axes(ax1)
    style_axes(ax2)

    ax1.axhline(0, color=TEAL, lw=1.6, zorder=2)
    for p in [0, -1, -2, -3]:
        col = CORAL if p % 2 == 0 else GRAY
        lw = 1.5 if p % 2 == 0 else 1.1
        ax1.axvline(p, color=col, ls="--", lw=lw, zorder=2)

    for a, b in [(-3.65, -3.03), (-2.97, -2.03), (-1.97, -1.03), (-0.97, -0.04), (0.04, 4.25)]:
        xs = np.linspace(a, b, 300)
        ys = sp_gamma(xs)
        mask = np.abs(ys) <= 8.5
        ax1.plot(xs[mask], ys[mask], color=NAVY, lw=2.2, zorder=4)

    ax1.scatter([1, 2, 3, 4], [1, 1, 2, 6], s=65, color=BLUE, zorder=6)
    for fx, fy, lbl in [(1, 1, "0!=1"), (2, 1, "1!=1"), (3, 2, "2!=2"), (4, 6, "3!=6")]:
        ax1.text(fx + 0.12, fy - 0.45, f"${lbl}$", fontsize=8.8, color=NAVY)

    ax1.annotate(
        r"짝수/영 극점 $z = 0, -2, -4, \dots$" + "\n" + r"$\Rightarrow \Gamma_{\mathbb{R}}(s)$ 극점 ($\zeta$ 자명한 영점 생성)",
        xy=(-2.0, 5.2), xytext=(-1.55, 6.25),
        fontsize=9.0, color=DARK_RED, ha="center",
        bbox=dict(boxstyle="round,pad=0.3", fc="white", ec=CORAL, lw=1.05, alpha=0.96),
        arrowprops=dict(arrowstyle="->", color=CORAL, lw=1.2),
        zorder=7,
    )
    ax1.annotate(
        "", xy=(0.0, 5.2), xytext=(-0.45, 5.95),
        arrowprops=dict(arrowstyle="->", color=CORAL, lw=1.2),
        zorder=7,
    )
    ax1.annotate(
        r"$\Gamma(z) \neq 0$ (어디서도 $0$ 을 통과하지 않음)",
        xy=(1.5, 0.0), xytext=(1.65, -3.6),
        fontsize=9.2, color=TEAL, ha="center",
        bbox=dict(boxstyle="round,pad=0.32", fc="white", ec=TEAL, lw=1.05, alpha=0.96),
        arrowprops=dict(arrowstyle="->", color=TEAL, lw=1.25),
        zorder=7,
    )

    ax1.set_xlim(-3.65, 4.45)
    ax1.set_ylim(-7.6, 7.8)
    ax1.set_xticks([-3, -2, -1, 0, 1, 2, 3, 4])
    ax1.set_xlabel(r"실수 변수 $x = \mathrm{Re}(z)$", fontsize=10.5, color=SLATE)
    ax1.set_ylabel(r"감마함수 $\Gamma(x)$", fontsize=10.5, color=SLATE)
    ax1.set_title(r"(a) 감마함수 $\Gamma(z)$ 의 무영점성과 단순극점 지도" + "\n" + r"($\Gamma_{\mathbb{R}}(s) = \pi^{-s/2}\Gamma(s/2)$ 의 우반평면 정칙·무영점성)", fontsize=11.3, pad=10, color=DARK, fontweight="bold")

    beta = 0.55
    sigma_c = 1.15
    sigma_1 = 1.62
    sigma_2 = 0.92

    ax2.axvspan(0.2, sigma_c, facecolor="#FEF2F2", alpha=0.8, zorder=1)
    ax2.axvspan(sigma_c, 2.55, facecolor="#ECFDF5", alpha=0.85, zorder=1)
    ax2.axhline(0, color=GRAY, lw=1.0, zorder=2)

    ax2.axvline(beta, color="#64748B", ls=":", lw=1.4, zorder=3)
    ax2.axvline(sigma_c, color=CORAL, ls="-", lw=2.2, zorder=4)

    hyp_disk = Circle((sigma_1, 0.0), 0.82, facecolor="#FDE68A", alpha=0.28, edgecolor=AMBER, lw=1.5, ls="--", zorder=3)
    ax2.add_patch(hyp_disk)
    true_disk = Circle((sigma_1, 0.0), sigma_1 - sigma_c, facecolor="#BFDBFE", alpha=0.52, edgecolor=BLUE, lw=1.9, zorder=4)
    ax2.add_patch(true_disk)

    ax2.scatter([sigma_1], [0.0], s=65, color=NAVY, zorder=6)
    ax2.scatter([sigma_2], [0.0], s=55, color=AMBER, zorder=6)
    ax2.scatter([sigma_c], [0.0], s=145, marker="*", color=CORAL, edgecolor="white", linewidth=0.6, zorder=8)

    ax2.text(beta + 0.03, -1.36, r"$\mathrm{Re}(s)=\beta$", fontsize=9.0, color=SLATE, ha="left")
    ax2.text(sigma_1, -0.22, r"$\sigma_1$", fontsize=10.2, color=NAVY, ha="center", fontweight="bold")
    ax2.text(sigma_2, -0.22, r"$\sigma_2$", fontsize=10.0, color=AMBER, ha="center", fontweight="bold")

    ax2.text(
        1.98, 1.25,
        r"우반평면 $\mathrm{Re}(s) > \sigma_c$" + "\n" + r"적분 수렴 · $H(s)$ 정칙",
        fontsize=9.1, color=TEAL, ha="center",
        bbox=dict(boxstyle="round,pad=0.3", fc="white", ec="#99F6E4", lw=1.0, alpha=0.95),
        zorder=7,
    )
    ax2.text(
        0.66, 1.25,
        r"$\sigma < \sigma_c$" + "\n" + r"실수 적분 $+\infty$ 발산",
        fontsize=9.0, color=DARK_RED, ha="center",
        bbox=dict(boxstyle="round,pad=0.28", fc="white", ec="#FECACA", lw=1.0, alpha=0.95),
        zorder=7,
    )
    ax2.annotate(
        r"실수축 특이점 $s = \sigma_c$" + "\n(테일러 원판 확장 장벽)",
        xy=(sigma_c, 0.06), xytext=(0.74, 0.68),
        fontsize=9.1, color=DARK_RED, ha="center",
        bbox=dict(boxstyle="round,pad=0.3", fc="white", ec=CORAL, lw=1.1, alpha=0.96),
        arrowprops=dict(arrowstyle="->", color=CORAL, lw=1.25),
        zorder=8,
    )
    ax2.annotate(
        r"특이점이 없다면 점선 원판이" + "\n" + r"$\sigma_2 < \sigma_c$ 까지 침범 (토넬리 정리 모순)",
        xy=(sigma_2, -0.05), xytext=(1.38, -1.16),
        fontsize=8.9, color="#92400E", ha="center",
        bbox=dict(boxstyle="round,pad=0.3", fc="#FFFBEB", ec=AMBER, lw=1.05, alpha=0.96),
        arrowprops=dict(arrowstyle="->", color=AMBER, lw=1.2),
        zorder=8,
    )

    ax2.set_xlim(0.2, 2.55)
    ax2.set_ylim(-1.55, 1.55)
    ax2.set_aspect("equal")
    ax2.set_xlabel(r"실수부 $\sigma = \mathrm{Re}(s)$", fontsize=10.5, color=SLATE)
    ax2.set_ylabel(r"허수부 $t = \mathrm{Im}(s)$", fontsize=10.5, color=SLATE)
    ax2.set_title(r"(b) 음 아닌 함수 $h(v) \geq 0$ 의 수렴횡좌표 $\sigma_c$" + "\n" + r"(단측 란다우 보조정리의 테일러 급수·토넬리 장벽)", fontsize=11.3, pad=10, color=DARK, fontweight="bold")

    fig.tight_layout(pad=1.6)
    fig.savefig(OUT_DIR / "03_gamma_and_laplace_abscissa.png", dpi=220)
    plt.close(fig)


def main() -> None:
    make_fig1()
    make_fig2()
    make_fig3()
    make_fig4()
    print(f"Generated 4 figures in {OUT_DIR}")


if __name__ == "__main__":
    main()
