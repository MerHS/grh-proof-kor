# /// script
# requires-python = ">=3.11"
# dependencies = [
#     "matplotlib>=3.8",
#     "numpy>=1.26",
# ]
# ///
"""textbook/02_analytic_number_theory 단원용 시각 자료(총 4종) 생성 스크립트."""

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
    LIGHT_AMBER,
    LIGHT_BLUE,
    LIGHT_CORAL,
    LIGHT_TEAL,
    NAVY,
    SLATE,
    TEAL,
    configure_matplotlib,
    style_axes,
)

configure_matplotlib()

import matplotlib.pyplot as plt  # noqa: E402
import numpy as np  # noqa: E402
from matplotlib.patches import Circle, FancyBboxPatch, Rectangle  # noqa: E402

OUT_DIR = IMG_ROOT / "02_analytic_number_theory"
OUT_DIR.mkdir(parents=True, exist_ok=True)

DARK_RED = "#B91C1C"
DARK_TEAL = "#0F766E"
DARK_AMBER = "#92400E"
GRID_COL = "#E2E8F0"
SPINE_COL = "#CBD5E1"


def von_mangoldt_array(n_max: int) -> np.ndarray:
    """1..n_max 까지의 폰 망골트 함수 Lambda(n) 배열을 반환한다."""
    lam = np.zeros(n_max + 1, dtype=float)
    is_prime = np.ones(n_max + 1, dtype=bool)
    is_prime[:2] = False
    for p in range(2, n_max + 1):
        if is_prime[p]:
            for mult in range(p * p, n_max + 1, p):
                is_prime[mult] = False
            log_p = math.log(p)
            pk = p
            while pk <= n_max:
                lam[pk] = log_p
                pk *= p
    return lam


def legendre_mod7(n: int) -> int:
    """법 7에 대한 르장드르 기호 (n / 7)."""
    r = n % 7
    if r == 0:
        return 0
    if r in (1, 2, 4):
        return 1
    return -1


def compute_c1_mod7() -> float:
    """d = 7에 대한 상수 c_1 = -1 - (gamma - L'(1, chi_7)/L(1, chi_7)) 수치 계산."""
    gamma_em = 0.5772156649015329
    m_blocks = 4000
    l_val = 0.0
    lp_val = 0.0
    chi = [0, 1, 1, -1, 1, -1, -1]
    for b in range(m_blocks):
        base = 7 * b
        block_l = 0.0
        block_lp = 0.0
        for r in range(1, 7):
            n = base + r
            c = chi[r]
            block_l += c / n
            block_lp -= c * math.log(n) / n
        l_val += block_l
        lp_val += block_lp
    log_deriv = lp_val / l_val
    return -1.0 - (gamma_em - log_deriv)


def make_fig1() -> None:
    """01_euler_gamma_and_character_filter.png 렌더링."""
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(12.6, 5.7), dpi=220)
    style_axes(ax1)
    style_axes(ax2)

    # (a) 조화급수 계단과 1/x 적분 차이 -> 오일러-마스케로니 상수 gamma
    n_max = 7
    xs_curve = np.linspace(1.0, n_max + 1.0, 500)
    ax1.plot(xs_curve, 1.0 / xs_curve, color=NAVY, lw=2.3, zorder=5)

    for n in range(1, n_max + 1):
        ts = np.linspace(n, n + 1, 80)
        ax1.fill_between(ts, 0, 1.0 / ts, color=LIGHT_BLUE, alpha=0.55, zorder=2)
        ax1.fill_between(ts, 1.0 / ts, 1.0 / n, color="#FCA5A5", alpha=0.78, zorder=3)
        ax1.plot([n, n + 1], [1.0 / n, 1.0 / n], color=CORAL, lw=1.9, zorder=6)
        ax1.plot([n, n], [0.0, 1.0 / n], color=SPINE_COL, lw=0.9, ls=":", zorder=3)
        ax1.plot([n + 1, n + 1], [1.0 / (n + 1), 1.0 / n], color=CORAL, lw=1.2, ls="--", zorder=4)

    ax1.annotate(
        r"붉은 조각들의 총합 $\to \gamma \approx 0.5772$"
        + "\n"
        + r"$\gamma = \lim_{N\to\infty}\left(\sum_{n=1}^N \frac{1}{n} - \log N\right)$",
        xy=(1.55, 0.80),
        xytext=(4.45, 0.86),
        fontsize=9.2,
        color=DARK_RED,
        ha="center",
        bbox=dict(boxstyle="round,pad=0.34", fc="white", ec=CORAL, lw=1.1, alpha=0.96),
        arrowprops=dict(arrowstyle="->", color=CORAL, lw=1.25),
        zorder=8,
    )
    ax1.annotate(
        r"푸른 곡선 아래 넓이 $= \int_1^{N+1} \frac{dt}{t} = \log(N+1)$"
        + "\n"
        + r"$\Rightarrow \zeta(s) = \frac{1}{s-1} + \gamma + O(s-1)$ ($E_1'(1)/E_1(1)=\gamma$)",
        xy=(3.2, 0.16),
        xytext=(4.65, 0.44),
        fontsize=9.0,
        color=NAVY,
        ha="center",
        bbox=dict(boxstyle="round,pad=0.34", fc="#EFF6FF", ec=BLUE, lw=1.05, alpha=0.96),
        arrowprops=dict(arrowstyle="->", color=BLUE, lw=1.2),
        zorder=8,
    )

    ax1.set_xlim(0.75, n_max + 1.25)
    ax1.set_ylim(0.0, 1.12)
    ax1.set_xticks(range(1, n_max + 2))
    ax1.set_xlabel(r"실수 변수 $t$", fontsize=10.5, color=SLATE)
    ax1.set_ylabel(r"높이 $1/n$ 및 $1/t$", fontsize=10.5, color=SLATE)
    ax1.set_title(
        r"(a) 조화급수와 로그 적분의 차이: 오일러 상수 $\gamma$"
        + "\n"
        + r"($s = 1$ 극점 제거 후 상수항 $E_1'(1)/E_1(1) = \gamma$ 의 기원)",
        fontsize=11.3,
        pad=10,
        color=DARK,
        fontweight="bold",
    )

    # (b) 법 q = 5 디리클레 지표 직교성 필터 (보강 간섭 vs 상쇄 간섭)
    ax2.axhline(0, color=GRAY, lw=0.85, ls=":", zorder=1)
    ax2.axvline(0, color=GRAY, lw=0.85, ls=":", zorder=1)

    c1_x, c1_y, rad = -1.18, 0.16, 0.66
    c2_x, c2_y = 1.18, 0.16

    th = np.linspace(0, 2 * np.pi, 240)
    ax2.plot(c1_x + rad * np.cos(th), c1_y + rad * np.sin(th), ls="--", lw=1.3, color=TEAL, zorder=2)
    ax2.plot(c2_x + rad * np.cos(th), c2_y + rad * np.sin(th), ls="--", lw=1.3, color=CORAL, zorder=2)
    ax2.scatter([c1_x, c2_x], [c1_y, c2_y], s=30, color=SLATE, zorder=4)

    for dy, alpha_v in [(-0.09, 0.85), (-0.03, 0.92), (0.03, 0.92), (0.09, 0.85)]:
        ax2.annotate(
            "",
            xy=(c1_x + rad * 0.96, c1_y + dy),
            xytext=(c1_x, c1_y + dy),
            arrowprops=dict(arrowstyle="-|>", lw=2.0, color=TEAL, mutation_scale=12, alpha=alpha_v),
            zorder=5,
        )
    ax2.scatter([c1_x + rad], [c1_y], s=85, color=DARK_TEAL, zorder=6)
    ax2.text(c1_x + rad + 0.08, c1_y - 0.04, r"$+1$", fontsize=9.0, color=DARK_TEAL, fontweight="bold")

    dirs = [(1, 0), (0, 1), (-1, 0), (0, -1)]
    for dx, dy in dirs:
        ax2.annotate(
            "",
            xy=(c2_x + rad * 0.95 * dx, c2_y + rad * 0.95 * dy),
            xytext=(c2_x, c2_y),
            arrowprops=dict(arrowstyle="-|>", lw=2.0, color=CORAL, mutation_scale=12),
            zorder=5,
        )
        ax2.scatter([c2_x + rad * dx], [c2_y + rad * dy], s=58, color=CORAL, zorder=6)

    ax2.text(c2_x + rad + 0.07, c2_y - 0.04, r"$+1$", fontsize=8.8, color=DARK_RED, fontweight="bold")
    ax2.text(c2_x, c2_y + rad + 0.09, r"$+i$", fontsize=8.8, color=DARK_RED, ha="center", fontweight="bold")
    ax2.text(c2_x - rad - 0.07, c2_y - 0.04, r"$-1$", fontsize=8.8, color=DARK_RED, ha="right", fontweight="bold")
    ax2.text(c2_x, c2_y - rad - 0.17, r"$-i$", fontsize=8.8, color=DARK_RED, ha="center", fontweight="bold")

    ax2.text(
        c1_x,
        1.22,
        r"목표 나머지 $n \equiv 1\ (\mathrm{mod}\ 5)$" + "\n" + r"(보강 간섭: $\psi(1)=1$ 일제히 정렬)",
        fontsize=9.1,
        color=DARK_TEAL,
        ha="center",
        fontweight="bold",
        bbox=dict(boxstyle="round,pad=0.28", fc=LIGHT_TEAL, ec=TEAL, lw=1.05),
    )
    ax2.text(
        c2_x,
        1.22,
        r"다른 나머지 $n \equiv 2\ (\mathrm{mod}\ 5)$" + "\n" + r"(상쇄 간섭: 위상 대칭으로 합 $= 0$)",
        fontsize=9.1,
        color=DARK_RED,
        ha="center",
        fontweight="bold",
        bbox=dict(boxstyle="round,pad=0.28", fc=LIGHT_CORAL, ec=CORAL, lw=1.05),
    )

    ax2.text(
        c1_x,
        -0.86,
        r"평균 $= \frac{1+1+1+1}{4} = 1$",
        fontsize=9.3,
        color=DARK_TEAL,
        ha="center",
        fontweight="bold",
        bbox=dict(boxstyle="round,pad=0.26", fc="white", ec=TEAL, lw=1.0),
    )
    ax2.text(
        c2_x,
        -0.86,
        r"평균 $= \frac{1+i-1-i}{4} = 0$",
        fontsize=9.3,
        color=DARK_RED,
        ha="center",
        fontweight="bold",
        bbox=dict(boxstyle="round,pad=0.26", fc="white", ec=CORAL, lw=1.0),
    )

    ax2.text(
        0.0,
        -1.38,
        r"지표 직교성 스위치: $\frac{1}{\varphi(q)}\sum_{\psi\ \mathrm{mod}\ q}\psi(n) = \mathbf{1}_{n \equiv 1\ (\mathrm{mod}\ q)}$",
        fontsize=9.2,
        color=NAVY,
        ha="center",
        bbox=dict(boxstyle="round,pad=0.28", fc="#EFF6FF", ec=BLUE, lw=1.0),
    )

    ax2.set_xlim(-2.36, 2.36)
    ax2.set_ylim(-1.66, 1.64)
    ax2.set_aspect("equal")
    ax2.set_xticks([])
    ax2.set_yticks([])
    ax2.set_title(
        r"(b) 디리클레 지표 직교성의 주파수 필터링 원리 ($q = 5, \varphi(5)=4$)"
        + "\n"
        + r"(원하는 합동류 $n \equiv 1\ (\mathrm{mod}\ q)$ 만 통과시키고 나머지는 완전 소거)",
        fontsize=11.3,
        pad=10,
        color=DARK,
        fontweight="bold",
    )

    fig.tight_layout(pad=1.5)
    fig.savefig(OUT_DIR / "01_euler_gamma_and_character_filter.png", dpi=220)
    plt.close(fig)


def make_fig2() -> None:
    """02_abel_summation_and_remainder.png 렌더링."""
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(12.6, 5.7), dpi=220)
    style_axes(ax1)
    style_axes(ax2)

    t_grid = np.linspace(0.0, 20.0, 800)
    lam20 = von_mangoldt_array(20)
    cum_lam = np.cumsum(lam20)
    a_vals = cum_lam[np.floor(t_grid).astype(int)]

    ax1.fill_between(t_grid, 0, a_vals, step="post", color=LIGHT_BLUE, alpha=0.55, zorder=2)
    ax1.step(t_grid, a_vals, where="post", color=BLUE, lw=2.2, zorder=5, label=r"누적 계단합 $\psi(t) = \sum_{n \leq t}\Lambda(n)$")
    ax1.plot(t_grid, t_grid, color=TEAL, lw=2.0, ls="--", zorder=4, label=r"주항 추세선 $y = t$ (소수 정리)")
    ax1.plot(t_grid, 2.0 * t_grid, color=CORAL, lw=1.6, ls=":", zorder=4, label=r"초등 선형 상계 ($\psi(t) \leq 6t$)")

    for pk, lbl in [(4, r"$2^2$"), (8, r"$2^3$"), (9, r"$3^2$"), (16, r"$2^4$")]:
        ax1.scatter([pk], [cum_lam[pk]], s=52, color=AMBER, edgecolor="white", linewidth=0.7, zorder=7)
        ax1.text(pk - 0.18, cum_lam[pk] + 1.05, lbl, fontsize=8.5, color=DARK_AMBER, ha="center", fontweight="bold")

    ax1.annotate(
        r"소수 $p$ 마다 $\log p$ 점프," + "\n" + r"거듭제곱 $p^k$ 에서도 $\log p$ 보정 점프",
        xy=(9.0, cum_lam[9]),
        xytext=(13.2, 5.5),
        fontsize=9.0,
        color=NAVY,
        ha="center",
        bbox=dict(boxstyle="round,pad=0.32", fc="white", ec=BLUE, lw=1.05, alpha=0.96),
        arrowprops=dict(arrowstyle="->", color=BLUE, lw=1.2),
        zorder=8,
    )
    ax1.text(
        10.5,
        36.2,
        r"아벨 부분합 변환:" + "\n" + r"$\sum_{n \leq y} a_n\left(\frac{1}{n}-\frac{1}{y}\right) = \int_1^y \frac{A(t)}{t^2}\,dt$",
        fontsize=9.2,
        color=DARK_TEAL,
        ha="center",
        bbox=dict(boxstyle="round,pad=0.32", fc=LIGHT_TEAL, ec=TEAL, lw=1.05, alpha=0.96),
        zorder=8,
    )

    ax1.set_xlim(0.0, 20.0)
    ax1.set_ylim(0.0, 44.5)
    ax1.legend(loc="upper left", fontsize=8.6, framealpha=0.94, edgecolor=SPINE_COL)
    ax1.set_xlabel(r"실수 절단점 $t$", fontsize=10.5, color=SLATE)
    ax1.set_ylabel(r"폰 망골트 누적합 $\sum_{n \leq t}\Lambda(n)$", fontsize=10.5, color=SLATE)
    ax1.set_title(
        r"(a) 폰 망골트 계단합 $\sum_{n \leq t}\Lambda(n)$ 과 아벨 부분합"
        + "\n"
        + r"(불연속 점프 수열을 연속 미분가능 적분으로 매끄럽게 변환)",
        fontsize=11.3,
        pad=10,
        color=DARK,
        fontweight="bold",
    )

    # (b) 실제 가중 소수 나머지 함수 R_1(y) (d = 7) 와 단측 상계 천장 y^{\beta - 1}
    y_max = 350
    lam_arr = von_mangoldt_array(y_max)
    lam_k = np.array([lam_arr[n] * (1 - legendre_mod7(n)) for n in range(y_max + 1)])
    c1 = compute_c1_mod7()

    ys = np.geomspace(2.0, y_max, 900)
    ns = np.arange(1, y_max + 1, dtype=float)
    r1_vals = np.empty_like(ys)
    for idx, yv in enumerate(ys):
        m = int(yv)
        s0_minus_s1 = np.sum(lam_k[1 : m + 1] * (1.0 / ns[:m] - 1.0 / yv))
        r1_vals[idx] = s0_minus_s1 - math.log(yv) - c1

    env = 1.25 * (ys ** (-0.42))

    ax2.axhline(0.0, color=GRAY, lw=1.0, zorder=1)
    ax2.fill_between(ys, env, 1.15, color=LIGHT_CORAL, alpha=0.55, zorder=2)
    ax2.plot(ys, env, color=CORAL, lw=2.2, ls="-", zorder=6, label=r"단측 위쪽 천장 $y^{\beta - 1}$ ($\beta > 1/2$)")
    ax2.plot(ys, -env, color=GRAY, lw=1.3, ls="--", zorder=3, label=r"아래쪽 진동 (제2장 판정법에서 무제약)")
    ax2.plot(ys, r1_vals, color=NAVY, lw=1.7, zorder=5, label=r"실제 나머지 함수 $R_1(y)$ ($d = 7$)")

    ax2.annotate(
        r"제2장 단측 무영점 판정법:" + "\n" + r"오직 위쪽 천장 $R_{q_0}(y) \leq y^{\beta-1}$ 만" + "\n" + r"막아 주면 $\mathrm{Re}(\rho) > \beta$ 무영점 확립",
        xy=(35.0, 1.25 * (35.0 ** (-0.42))),
        xytext=(78.0, 0.72),
        fontsize=9.0,
        color=DARK_RED,
        ha="center",
        bbox=dict(boxstyle="round,pad=0.32", fc="white", ec=CORAL, lw=1.1, alpha=0.96),
        arrowprops=dict(arrowstyle="->", color=CORAL, lw=1.25),
        zorder=8,
    )
    ax2.annotate(
        r"아래쪽으로 얼마나 내려가는지는" + "\n" + r"전혀 통제할 필요가 없음 ($h(v) \geq 0$ 유지)",
        xy=(14.0, -0.35),
        xytext=(68.0, -0.58),
        fontsize=8.8,
        color=SLATE,
        ha="center",
        bbox=dict(boxstyle="round,pad=0.28", fc="white", ec=GRAY, lw=1.0, alpha=0.95),
        arrowprops=dict(arrowstyle="->", color=GRAY, lw=1.15),
        zorder=8,
    )

    ax2.set_xscale("log")
    ax2.set_xlim(2.0, y_max)
    ax2.set_ylim(-1.05, 1.08)
    ax2.legend(loc="lower right", fontsize=8.4, framealpha=0.94, edgecolor=SPINE_COL)
    ax2.set_xlabel(r"척도 $y$ (로그 눈금)", fontsize=10.5, color=SLATE)
    ax2.set_ylabel(r"가중 소수 나머지 $R_1(y)$", fontsize=10.5, color=SLATE)
    ax2.set_title(
        r"(b) 실제 가중 소수 나머지 $R_1(y)$ ($d=7$) 의 진동과 단측 천장"
        + "\n"
        + r"(양측 절댓값 상계 대신 위쪽 상계만으로 리만 가설을 겨냥하는 구조)",
        fontsize=11.3,
        pad=10,
        color=DARK,
        fontweight="bold",
    )

    fig.tight_layout(pad=1.5)
    fig.savefig(OUT_DIR / "02_abel_summation_and_remainder.png", dpi=220)
    plt.close(fig)


def make_fig3() -> None:
    """03_zero_free_region_and_tauberian.png 렌더링."""
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(12.6, 5.7), dpi=220)
    style_axes(ax1)
    style_axes(ax2)

    ax1.axvspan(0.35, 1.0, facecolor="#F8FAFC", zorder=1)
    ax1.axvspan(1.0, 1.65, facecolor="#ECFDF5", alpha=0.85, zorder=1)

    zfr_box = Rectangle(
        (0.78, -0.52),
        0.22,
        1.04,
        facecolor=LIGHT_TEAL,
        edgecolor=TEAL,
        lw=1.6,
        ls="--",
        alpha=0.85,
        zorder=2,
    )
    ax1.add_patch(zfr_box)

    ax1.axhline(0, color=GRAY, lw=0.9, zorder=2)
    ax1.axvline(0.5, color=NAVY, lw=1.6, ls="-.", zorder=3)
    ax1.axvline(1.0, color=BLUE, lw=1.9, ls="-", zorder=4)

    for ty in [-0.28, 0.0, 0.28]:
        c_patch = Circle(
            (1.12, ty),
            0.27,
            facecolor="#BFDBFE",
            alpha=0.36,
            edgecolor=BLUE,
            lw=1.35,
            zorder=5,
        )
        ax1.add_patch(c_patch)
        ax1.scatter([1.12], [ty], s=38, color=NAVY, zorder=6)

    lbl_bg = dict(boxstyle="round,pad=0.15", fc="white", ec="none", alpha=0.90)
    ax1.text(0.50, 0.60, r"임계선 $\mathrm{Re}(s)=\frac{1}{2}$", fontsize=8.6, color=NAVY, ha="center", fontweight="bold", bbox=lbl_bg, zorder=7)
    ax1.text(1.04, 0.60, r"경계선 $\mathrm{Re}(s)=1$", fontsize=8.6, color=BLUE, ha="left", fontweight="bold", bbox=lbl_bg, zorder=7)

    ax1.annotate(
        r"고전적 무영점 영역 (명제 2.4(2))"
        + "\n"
        + r"$\mathrm{Re}(s) \geq 1 - l^{-26},\; |s| \leq e^l$"
        + "\n"
        + r"영점 없음 $\cdot$ $|G_q(s)/s| \leq l^{26}$",
        xy=(0.82, 0.20),
        xytext=(0.64, 0.41),
        fontsize=8.4,
        color=DARK_TEAL,
        ha="center",
        bbox=dict(boxstyle="round,pad=0.26", fc="white", ec=TEAL, lw=1.05, alpha=0.96),
        arrowprops=dict(arrowstyle="->", color=TEAL, lw=1.2),
        zorder=8,
    )
    ax1.annotate(
        r"테일러 원판이 $\mathrm{Re}(s)=1$ 너머로"
        + "\n"
        + r"침투 $\Rightarrow$ 코시 계수 부등식으로"
        + "\n"
        + r"복소 선적분 없이 감쇠율 추출",
        xy=(0.91, -0.28),
        xytext=(1.14, -0.53),
        fontsize=8.4,
        color=NAVY,
        ha="center",
        bbox=dict(boxstyle="round,pad=0.26", fc="white", ec=BLUE, lw=1.05, alpha=0.96),
        arrowprops=dict(arrowstyle="->", color=BLUE, lw=1.2),
        zorder=8,
    )

    ax1.set_xlim(0.32, 1.66)
    ax1.set_ylim(-0.68, 0.68)
    ax1.set_aspect("equal")
    ax1.set_xlabel(r"실수부 $\sigma = \mathrm{Re}(s)$", fontsize=10.5, color=SLATE)
    ax1.set_ylabel(r"허수부 $t = \mathrm{Im}(s)$ (축약 척도)", fontsize=10.5, color=SLATE)
    ax1.set_title(
        r"(a) 고전적 무영점 영역과 테일러 급수 계수 추정"
        + "\n"
        + r"($\mathrm{Re}(s)=1$ 왼쪽 틈새 정칙성이 다중로그 감쇠의 원천)",
        fontsize=11.3,
        pad=10,
        color=DARK,
        fontweight="bold",
    )

    vs = np.linspace(0.0, 4.0, 700)
    v0 = 2.05
    delta_h = 0.80
    slope = 0.95

    needle = delta_h * np.exp(-((vs - 0.72) / 0.045) ** 2)
    cone = np.maximum(0.0, delta_h - slope * np.abs(vs - v0))
    smooth_f = delta_h * np.exp(-((vs - v0) / 0.85) ** 2) - 0.16 * np.sin(2.4 * (vs - 1.1)) * np.exp(-((vs - 2.7) / 1.1) ** 2)
    idx0 = np.argmin(np.abs(vs - v0))
    smooth_f = smooth_f - (smooth_f[idx0] - delta_h)
    smooth_f = np.maximum(smooth_f, cone)

    ax2.axhline(0.0, color=GRAY, lw=1.0, zorder=1)
    ax2.plot(vs, needle, color=GRAY, lw=1.6, ls=":", zorder=3, label="가상의 바늘 스파이크 (적분 넓이 ≈ 0)")
    ax2.plot(vs, smooth_f, color=NAVY, lw=2.3, zorder=6, label=r"완만 변화 함수 $f(v)=R_q(e^v)$")

    tri_mask = cone > 0
    ax2.fill_between(vs[tri_mask], 0.0, cone[tri_mask], color="#FDE68A", alpha=0.68, zorder=4)
    ax2.plot(vs[tri_mask], cone[tri_mask], color=AMBER, lw=1.9, ls="--", zorder=5, label=r"립시츠 기울기 장벽 $|f(v)-f(v_0)| \leq 26|v-v_0|$")
    ax2.scatter([v0], [delta_h], s=75, color=CORAL, zorder=7)

    ax2.annotate(
        r"립시츠 조건 위반 시:" + "\n" + r"높이는 커도 적분에 미포착",
        xy=(0.72, 0.70),
        xytext=(0.75, 1.06),
        fontsize=8.6,
        color=SLATE,
        ha="center",
        bbox=dict(boxstyle="round,pad=0.26", fc="white", ec=GRAY, lw=0.95, alpha=0.95),
        arrowprops=dict(arrowstyle="->", color=GRAY, lw=1.1),
        zorder=8,
    )
    ax2.annotate(
        r"만약 $f(v_0) = \delta$ 로 솟아오르면"
        + "\n"
        + r"기울기 상계 $26$ 때문에 급락 불가:"
        + "\n"
        + r"최소 넓이 $\geq \frac{\delta^2}{52}$ 삼각형이 강제되어"
        + "\n"
        + r"라플라스 평균 상계와 충돌 $\Rightarrow |R_q(y)| \leq (\log y)^{-B}$",
        xy=(v0, 0.34),
        xytext=(2.90, 0.96),
        fontsize=8.6,
        color=DARK_AMBER,
        ha="center",
        bbox=dict(boxstyle="round,pad=0.30", fc="#FFFBEB", ec=AMBER, lw=1.1, alpha=0.97),
        arrowprops=dict(arrowstyle="->", color=AMBER, lw=1.2),
        zorder=8,
    )

    ax2.set_xlim(0.0, 4.0)
    ax2.set_ylim(-0.32, 1.35)
    ax2.legend(loc="lower left", fontsize=8.3, framealpha=0.94, edgecolor=SPINE_COL)
    ax2.set_xlabel(r"로그 척도 $v = \log y$", fontsize=10.5, color=SLATE)
    ax2.set_ylabel(r"나머지 함수 $f(v) = R_q(e^v)$", fontsize=10.5, color=SLATE)
    ax2.set_title(
        r"(b) 타우버 정리의 핵심 기하학: 립시츠 완만 변화 (명제 2.4(1))"
        + "\n"
        + r"(적분 평균의 작음을 점별 크기의 작음으로 바꾸는 안전장치)",
        fontsize=11.3,
        pad=10,
        color=DARK,
        fontweight="bold",
    )

    fig.tight_layout(pad=1.5)
    fig.savefig(OUT_DIR / "03_zero_free_region_and_tauberian.png", dpi=220)
    plt.close(fig)


def make_fig4() -> None:
    """04_quadratic_twist_and_landau_lock.png 렌더링."""
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(12.6, 5.7), dpi=220)
    style_axes(ax1)
    style_axes(ax2)

    beta = 0.62
    t_height = 1.62
    rho_x, rho_y = 0.78, 1.62

    ax1.axvspan(0.40, 1.25, facecolor="#FAFBFD", zorder=1)
    rect_clean = Rectangle(
        (beta, -t_height),
        1.0 - beta,
        2.0 * t_height,
        facecolor=LIGHT_TEAL,
        edgecolor=TEAL,
        lw=2.0,
        alpha=0.72,
        zorder=2,
    )
    ax1.add_patch(rect_clean)

    ax1.axhline(0, color=NAVY, lw=1.5, zorder=3)
    ax1.axvline(0.5, color=GRAY, lw=1.3, ls="-.", zorder=2)
    ax1.axvline(beta, color=TEAL, lw=1.8, ls="--", zorder=4)
    ax1.axvline(1.0, color=BLUE, lw=1.8, ls="-", zorder=4)

    ax1.plot([beta, 1.0], [0.0, 0.0], color=DARK_TEAL, lw=4.0, zorder=5)
    ax1.scatter([rho_x], [rho_y], s=125, marker="*", color=CORAL, edgecolor="white", linewidth=0.7, zorder=8)

    out_zeros_x = [0.5, 0.5, 0.5, 0.5, 0.72, 0.84]
    out_zeros_y = [-1.98, -0.85, 0.65, 2.02, 2.05, -2.02]
    ax1.scatter(out_zeros_x, out_zeros_y, s=50, marker="x", color=SLATE, linewidths=1.6, zorder=6)

    top_bg = dict(boxstyle="round,pad=0.16", fc="white", ec="none", alpha=0.93)
    ax1.text(0.50, 2.36, r"$\mathrm{Re}=\frac{1}{2}$", fontsize=8.8, color=SLATE, ha="center", bbox=top_bg, zorder=7)
    ax1.text(beta, 2.36, r"$\mathrm{Re}=\beta$", fontsize=8.8, color=DARK_TEAL, ha="center", fontweight="bold", bbox=top_bg, zorder=7)
    ax1.text(1.00, 2.36, r"$\mathrm{Re}=1$", fontsize=8.8, color=BLUE, ha="center", fontweight="bold", bbox=top_bg, zorder=7)

    ax1.annotate(
        r"검사할 목표 점 $\rho$" + "\n" + r"($T := |\mathrm{Im}(\rho)|$)",
        xy=(rho_x, rho_y),
        xytext=(1.08, 1.82),
        fontsize=8.9,
        color=DARK_RED,
        ha="center",
        bbox=dict(boxstyle="round,pad=0.28", fc="white", ec=CORAL, lw=1.05, alpha=0.96),
        arrowprops=dict(arrowstyle="->", color=CORAL, lw=1.2),
        zorder=9,
    )
    ax1.text(
        0.81,
        0.72,
        r"청소된 직사각형"
        + "\n"
        + r"$[\beta, 1] \times [-T, T]$"
        + "\n"
        + r"$\mathrm{ord}_s E_{\chi\chi_K} = 0$",
        fontsize=8.9,
        color=DARK_TEAL,
        ha="center",
        fontweight="bold",
        bbox=dict(boxstyle="round,pad=0.28", fc="white", ec=TEAL, lw=1.05, alpha=0.95),
        zorder=8,
    )
    ax1.annotate(
        r"실수축 구간 $(\beta, 1)$ 자동 포함"
        + "\n"
        + r"($x(1-x) > 0 \Rightarrow r(x) \geq 0$)",
        xy=(0.81, -0.04),
        xytext=(0.82, -1.06),
        fontsize=8.8,
        color=NAVY,
        ha="center",
        bbox=dict(boxstyle="round,pad=0.28", fc="#EFF6FF", ec=BLUE, lw=1.05, alpha=0.96),
        arrowprops=dict(arrowstyle="->", color=BLUE, lw=1.2),
        zorder=8,
    )
    ax1.text(
        0.825,
        -2.42,
        r"소수 공급 $\gg \frac{D}{\log D} \;\gg\; O(D^{1-\delta})$ (비틀림 영점 총수) $\Rightarrow$ 깨끗한 소수 $d$ 존재",
        fontsize=8.5,
        color=DARK,
        ha="center",
        bbox=dict(boxstyle="round,pad=0.25", fc=LIGHT_AMBER, ec=AMBER, lw=0.95),
        zorder=8,
    )

    ax1.set_xlim(0.40, 1.25)
    ax1.set_ylim(-2.72, 2.65)
    ax1.set_xlabel(r"실수부 $\mathrm{Re}(s)$", fontsize=10.5, color=SLATE)
    ax1.set_ylabel(r"허수부 $\mathrm{Im}(s)$", fontsize=10.5, color=SLATE)
    ax1.set_title(
        r"(a) 이차 비틀림 극점 분리 (보조정리 2.2(1))"
        + "\n"
        + r"(큰 체 영점 밀도 추정으로 방해꾼 영점을 직사각형 밖으로 제거)",
        fontsize=11.3,
        pad=10,
        color=DARK,
        fontweight="bold",
    )

    ax2.set_xlim(0.0, 10.0)
    ax2.set_ylim(0.0, 10.0)
    ax2.axis("off")

    def draw_box(x, y, w, h, text, fc, ec, tc, fs=9.0, bold=False):
        box = FancyBboxPatch(
            (x, y),
            w,
            h,
            boxstyle="round,pad=0.20,rounding_size=0.26",
            facecolor=fc,
            edgecolor=ec,
            linewidth=1.4,
            zorder=3,
        )
        ax2.add_patch(box)
        ax2.text(
            x + w / 2.0,
            y + h / 2.0,
            text,
            ha="center",
            va="center",
            fontsize=fs,
            color=tc,
            fontweight="bold" if bold else "normal",
            zorder=4,
        )

    draw_box(
        1.5,
        8.35,
        7.0,
        1.15,
        r"귀류법 가정: 수렴횡좌표 $\sigma_c > \beta$"
        + "\n"
        + r"토넬리 정리에 의해 실수 점 $s = \sigma_c$ 에 극점 필수",
        "#FEF2F2",
        CORAL,
        DARK_RED,
        fs=9.1,
        bold=True,
    )

    draw_box(
        0.30,
        5.05,
        4.40,
        2.25,
        r"[잠금 1] 단측 상계 $R_{q_0}(e^v) \leq e^{(\beta-1)v}$"
        + "\n"
        + r"$h(v) = e^{(\beta-1)v} - f(v) \geq 0$"
        + "\n"
        + r"$\Rightarrow s > \sigma_c$ 에서 $H(s) \geq 0$"
        + "\n"
        + r"$\Rightarrow r(\sigma_c) \leq 0$",
        "#FFFBEB",
        AMBER,
        DARK_AMBER,
        fs=8.8,
        bold=True,
    )

    draw_box(
        5.30,
        5.05,
        4.40,
        2.25,
        r"[잠금 2] 깨끗한 소수 $d$ 선택"
        + "\n"
        + r"실수 $\sigma_c \in (\beta, 1)$ 에서 $\sigma_c(1-\sigma_c) > 0$"
        + "\n"
        + r"$n(\sigma_c) = \sum_\chi \mathrm{ord}_{\sigma_c} E_\chi \geq 0$"
        + "\n"
        + r"$\Rightarrow r(\sigma_c) \geq 0$",
        LIGHT_TEAL,
        TEAL,
        DARK_TEAL,
        fs=8.8,
        bold=True,
    )

    draw_box(
        1.75,
        2.65,
        6.5,
        1.55,
        r"양쪽 부호 충돌: $r(\sigma_c) \leq 0$ 이고 $r(\sigma_c) \geq 0 \;\Rightarrow\; r(\sigma_c) = 0$"
        + "\n"
        + r"유수가 $0$ 이면 제거가능 특이점 (극점 소멸로 모순 발생)",
        "#EFF6FF",
        BLUE,
        NAVY,
        fs=9.0,
        bold=True,
    )

    draw_box(
        1.05,
        0.45,
        7.9,
        1.40,
        r"최종 결론: $\sigma_c \leq \beta \;\Rightarrow\; \mathrm{Re}(s) > \beta$ 반평면 전체에서 $g(s)$ 정칙"
        + "\n"
        + r"높이 $T = |\mathrm{Im}(\rho)|$ 의 목표 점에서도 $r(\rho) = 0 \;\Rightarrow\; L(\rho, \psi) \neq 0$",
        "#ECFDF5",
        TEAL,
        DARK_TEAL,
        fs=9.0,
        bold=True,
    )

    arrow_kw = dict(arrowstyle="-|>", lw=1.7, mutation_scale=13, color=SLATE)
    ax2.annotate("", xy=(2.5, 7.38), xytext=(3.8, 8.30), arrowprops=arrow_kw)
    ax2.annotate("", xy=(7.5, 7.38), xytext=(6.2, 8.30), arrowprops=arrow_kw)
    ax2.annotate("", xy=(3.8, 4.28), xytext=(2.5, 5.00), arrowprops=arrow_kw)
    ax2.annotate("", xy=(6.2, 4.28), xytext=(7.5, 5.00), arrowprops=arrow_kw)
    ax2.annotate("", xy=(5.0, 1.93), xytext=(5.0, 2.60), arrowprops=dict(arrowstyle="-|>", lw=2.0, mutation_scale=14, color=NAVY))

    ax2.set_title(
        r"(b) 단측 무영점 판정법(정리 2.3)의 2중 부호 잠금 메커니즘"
        + "\n"
        + r"(실수축의 두 부등식이 복소 반평면 전체의 극점을 동시에 잠그는 원리)",
        fontsize=11.3,
        pad=10,
        color=DARK,
        fontweight="bold",
    )

    fig.tight_layout(pad=1.5)
    fig.savefig(OUT_DIR / "04_quadratic_twist_and_landau_lock.png", dpi=220)
    plt.close(fig)


def main() -> None:
    make_fig1()
    make_fig2()
    make_fig3()
    make_fig4()
    print(f"Generated 4 figures in {OUT_DIR}")


if __name__ == "__main__":
    main()
