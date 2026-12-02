# /// script
# requires-python = ">=3.11"
# dependencies = [
#     "matplotlib>=3.8",
#     "numpy>=1.26",
# ]
# ///
"""main_proof 1부(제1장·제2장) 본문용 시각 자료(총 3종) 생성 스크립트."""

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
    LIGHT_GRAY,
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
from matplotlib.patches import FancyArrowPatch, FancyBboxPatch, Rectangle  # noqa: E402

OUT_DIR = IMG_ROOT / "main_proof"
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


def legendre_symbol(n: int, d: int) -> int:
    """홀수 소수 d에 대한 르장드르 기호 (n / d)."""
    r = n % d
    if r == 0:
        return 0
    val = pow(r, (d - 1) // 2, d)
    return 1 if val == 1 else -1


def compute_c1(d: int) -> float:
    """홀수 소수 d에 대한 상수 c_1 = -1 - (gamma - L'(1, chi_d)/L(1, chi_d)) 수치 계산."""
    gamma_em = 0.5772156649015329
    m_blocks = 3500
    l_val = 0.0
    lp_val = 0.0
    chi = [legendre_symbol(r, d) for r in range(d)]
    for b in range(m_blocks):
        base = d * b
        for r in range(1, d):
            n = base + r
            c = chi[r]
            l_val += c / n
            lp_val -= c * math.log(n) / n
    return -1.0 - (gamma_em - (lp_val / l_val))


def real_zeta(s: float) -> float:
    """실수 s != 1 에서 오일러 급수 가속을 통한 리만 제타 함수 zeta(s) 고정밀 계산."""
    if abs(s - 1.0) < 1e-6:
        return float("nan")
    # eta(s) = sum_{k=0}^infty (-1)^k a_k, a_k = (k+1)^(-s)
    n_terms = 48
    a = [1.0 / ((k + 1) ** s) for k in range(n_terms)]
    eta = 0.0
    # 전진 차분 반복으로 수치 안정성 확보
    cur = a[:]
    pow2 = 0.5
    for _ in range(n_terms):
        eta += cur[0] * pow2
        cur = [cur[i] - cur[i + 1] for i in range(len(cur) - 1)]
        pow2 *= 0.5
    return eta / (1.0 - (2.0 ** (1.0 - s)))


def make_ch1_fig() -> None:
    """01_critical_line_reduction_map.png: 제1장 영점 지도 및 명제 1.3 대칭 환원."""
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(13.4, 5.9), dpi=220)
    style_axes(ax1)
    style_axes(ax2)

    # (a) 복소평면 영점 분류와 명제 1.3(a)의 대칭 압축
    ax1.axvspan(0.5, 2.2, color=LIGHT_BLUE, alpha=0.55, zorder=1)
    ax1.axvspan(0.0, 0.5, color=LIGHT_AMBER, alpha=0.35, zorder=1)
    ax1.axvspan(-4.4, 0.0, color=LIGHT_GRAY, alpha=0.55, zorder=1)

    ax1.axhline(0.0, color=SLATE, lw=0.9, zorder=2)
    ax1.axvline(0.0, color=SLATE, lw=1.1, ls="--", zorder=3)
    ax1.axvline(1.0, color=SLATE, lw=1.1, ls="--", zorder=3)
    ax1.axvline(0.5, color=NAVY, lw=2.2, zorder=4)

    # 임계선 위 실제 영점 표시
    ax1.scatter([0.5, 0.5], [14.13, -14.13], s=58, color=NAVY, zorder=6)

    # 비원시 지표 허수축 오일러 영점 (Re(s) = 0)
    euler_ts = [-11.5, -5.8, 5.8, 11.5]
    ax1.scatter(
        [0.0] * len(euler_ts),
        euler_ts,
        s=46,
        facecolors="white",
        edgecolors=AMBER,
        linewidths=1.8,
        zorder=6,
    )
    ax1.annotate(
        "비원시 오일러 영점\n($\\mathrm{Re}(s)=0$ 에만 위치)",
        xy=(0.0, 11.5),
        xytext=(-4.1, 11.6),
        fontsize=8.5,
        color=DARK_AMBER,
        arrowprops=dict(arrowstyle="->", color=AMBER, lw=1.2),
        bbox=dict(boxstyle="round,pad=0.28", fc=LIGHT_AMBER, ec=AMBER, lw=0.8),
    )

    # 자명한 영점 (음의 정수: gamma_chi 극점)
    triv_xs = [-1.0, -2.0, -3.0, -4.0]
    ax1.scatter(triv_xs, [0.0] * len(triv_xs), s=44, marker="s", color=SLATE, zorder=6)
    ax1.annotate(
        "자명한 영점 ($\\gamma_\\chi$ 의 극점)\n$s = -2n$ 또는 $-(2n-1)$",
        xy=(-2.0, 0.0),
        xytext=(-4.2, -7.8),
        fontsize=8.4,
        color=SLATE,
        arrowprops=dict(arrowstyle="->", color=SLATE, lw=1.1),
        bbox=dict(boxstyle="round,pad=0.28", fc="white", ec=SPINE_COL, lw=0.8),
    )

    # s = 1 단순극점 표시 (오른쪽 위 여백에 배치)
    ax1.scatter([1.0], [0.0], s=76, marker="X", color=CORAL, zorder=7)
    ax1.annotate(
        "$s = 1$ 극점\n($\\chi = 1$ 일 때만 제외)",
        xy=(1.0, 0.0),
        xytext=(1.08, 4.8),
        fontsize=8.3,
        color=DARK_RED,
        arrowprops=dict(arrowstyle="->", color=CORAL, lw=1.1),
        bbox=dict(boxstyle="round,pad=0.25", fc=LIGHT_CORAL, ec=CORAL, lw=0.8),
    )

    # 가상 이탈 영점 s 와 반사점 1 - s 모순 화살표
    s_pt = (0.22, 6.2)
    ref_pt = (0.78, -6.2)
    ax1.scatter([s_pt[0], ref_pt[0]], [s_pt[1], ref_pt[1]], s=62, marker="x", color=CORAL, linewidths=2.1, zorder=7)
    arrow = FancyArrowPatch(
        s_pt,
        ref_pt,
        connectionstyle="arc3,rad=-0.16",
        arrowstyle="-|>",
        mutation_scale=13,
        lw=1.6,
        ls="--",
        color=CORAL,
        zorder=6,
    )
    ax1.add_patch(arrow)
    ax1.annotate(
        "가상 영점 $s$\n($\\mathrm{Re}(s)<1/2$)",
        xy=s_pt,
        xytext=(-2.45, 5.2),
        fontsize=8.4,
        color=DARK_RED,
        arrowprops=dict(arrowstyle="->", color=CORAL, lw=1.1),
        bbox=dict(boxstyle="round,pad=0.24", fc="white", ec=CORAL, lw=0.8),
    )
    ax1.annotate(
        "반사 영점 $1-s$\n$\\mathrm{Re}(1-s)>1/2$ (모순)",
        xy=ref_pt,
        xytext=(0.82, -11.5),
        fontsize=8.4,
        color=DARK_RED,
        arrowprops=dict(arrowstyle="->", color=CORAL, lw=1.1),
        bbox=dict(boxstyle="round,pad=0.24", fc="white", ec=CORAL, lw=0.8),
    )

    ax1.text(1.36, 13.8, "정리 1.1(1) 무영점 영역\n$\\mathrm{Re}(z) > 1/2$: $L(z,\\chi)\\neq 0$", fontsize=8.7, color=NAVY, ha="center", weight="bold")
    ax1.text(0.5, -15.9, "임계선 $\\mathrm{Re}(s)=1/2$", fontsize=8.7, color=NAVY, ha="center", weight="bold",
             bbox=dict(boxstyle="round,pad=0.2", fc="white", ec=NAVY, lw=0.9))

    ax1.set_xlim(-4.4, 2.2)
    ax1.set_ylim(-17.6, 17.6)
    ax1.set_xlabel("실수부 $\\sigma = \\mathrm{Re}(s)$", fontsize=10, color=DARK)
    ax1.set_ylabel("허수부 $t = \\mathrm{Im}(s)$", fontsize=10, color=DARK)
    ax1.set_title("(a) 디리클레 $L$-함수의 영점 지도와 명제 1.3(a)의 거울 반사", fontsize=10.8, color=DARK, pad=10, weight="bold")
    ax1.grid(True, color=GRID_COL, lw=0.6, zorder=0)

    # (b) 실수축 위의 리만 제타 함수 zeta(sigma)와 감마 인자 상쇄 구조 (명제 1.3(b))
    xs_left = np.linspace(-4.5, 0.86, 360)
    ys_left = np.array([real_zeta(float(x)) for x in xs_left])
    xs_right = np.linspace(1.14, 2.5, 180)
    ys_right = np.array([real_zeta(float(x)) for x in xs_right])

    ax2.axhline(0.0, color=SLATE, lw=1.0, zorder=2)
    ax2.axvline(0.0, color=SLATE, lw=0.9, ls=":", zorder=2)
    ax2.axvline(1.0, color=CORAL, lw=1.3, ls="--", zorder=3)
    ax2.axvspan(0.0, 1.0, color=LIGHT_BLUE, alpha=0.32, zorder=1)

    ax2.plot(xs_left, ys_left, color=NAVY, lw=2.2, zorder=5, label="실수축 $\\zeta(\\sigma)$ 곡선")
    xs_neg = np.linspace(-4.5, -0.45, 260)
    ys_neg_zoom = np.array([real_zeta(float(x)) * 35.0 for x in xs_neg])
    ax2.plot(xs_neg, ys_neg_zoom, color=TEAL, lw=1.8, ls="-.", zorder=4, label="$35\\times \\zeta(\\sigma)$ (자명한 영점 확대)")
    ax2.plot(xs_right, ys_right, color=NAVY, lw=2.2, zorder=5)

    ax2.scatter([-4.0, -2.0], [0.0, 0.0], s=58, color=TEAL, zorder=6)
    ax2.scatter([0.0], [-0.5], s=64, color=CORAL, zorder=7)

    ax2.annotate(
        "자명한 영점 $\\zeta(-2)=\\zeta(-4)=0$\n($\\Gamma_{\\mathbb{R}}$ 의 단순극점이 만듦)",
        xy=(-2.0, 0.0),
        xytext=(-4.35, 1.55),
        fontsize=8.5,
        color=DARK_TEAL,
        arrowprops=dict(arrowstyle="->", color=TEAL, lw=1.2),
        bbox=dict(boxstyle="round,pad=0.28", fc=LIGHT_TEAL, ec=TEAL, lw=0.8),
    )
    ax2.annotate(
        "$\\zeta(0) = -\\frac{1}{2} \\neq 0$\n($\\Lambda(s)$ 와 $\\Gamma_{\\mathbb{R}}(s)$ 의 극점 상쇄\n$\\Rightarrow$ 영점이면 자동으로 $s \\neq 0$)",
        xy=(0.0, -0.5),
        xytext=(-3.65, -2.85),
        fontsize=8.4,
        color=DARK_RED,
        arrowprops=dict(arrowstyle="->", color=CORAL, lw=1.2),
        bbox=dict(boxstyle="round,pad=0.28", fc=LIGHT_CORAL, ec=CORAL, lw=0.8),
    )
    ax2.text(
        -2.35,
        3.22,
        "$\\zeta(z) = \\frac{\\Lambda(z)}{\\Gamma_{\\mathbb{R}}(z)},\\quad \\Lambda(1-s) = \\Lambda(s)$",
        fontsize=8.9,
        color=NAVY,
        ha="center",
        bbox=dict(boxstyle="round,pad=0.3", fc=LIGHT_BLUE, ec=BLUE, lw=0.9),
    )
    ax2.text(1.06, -3.55, "$\\sigma = 1$ 단순극점", fontsize=8.5, color=DARK_RED, ha="left")

    ax2.set_xlim(-4.5, 2.5)
    ax2.set_ylim(-4.0, 4.0)
    ax2.set_xlabel("실수 변수 $\\sigma$", fontsize=10, color=DARK)
    ax2.set_ylabel("함수값 $\\zeta(\\sigma)$", fontsize=10, color=DARK)
    ax2.set_title("(b) 실수축 $\\zeta(\\sigma)$ 거동과 명제 1.3(b)의 $s = 0, -2n$ 예외 판별", fontsize=10.8, color=DARK, pad=10, weight="bold")
    ax2.legend(loc="upper right", fontsize=8.3, framealpha=0.94)
    ax2.grid(True, color=GRID_COL, lw=0.6, zorder=0)

    fig.tight_layout(pad=1.5)
    fig.savefig(OUT_DIR / "01_critical_line_reduction_map.png", dpi=220)
    plt.close(fig)


def make_ch2_fig1() -> None:
    """02_remainder_and_pole_cancellation.png: 정리 2.1~2.3 단측 여유분과 유수 잠금."""
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(13.4, 5.9), dpi=220)
    style_axes(ax1)
    style_axes(ax2)

    # (a) d = 23 (= 7 mod 8), q = 1 에서 위아래 진동이 뚜렷한 구간 v in [1.5, 7.6] 표시
    d_prime = 23
    y_max = 3000
    lam = von_mangoldt_array(y_max)
    lam_k = np.array([lam[n] * (1 - legendre_symbol(n, d_prime)) if n >= 1 else 0.0 for n in range(y_max + 1)])
    c1 = compute_c1(d_prime)

    vs = np.linspace(1.3, math.log(y_max), 550)
    cum_s0 = np.cumsum(np.concatenate(([0.0], lam_k[1:] / np.arange(1, y_max + 1))))
    cum_s1 = np.cumsum(lam_k)

    r_vals = np.empty_like(vs)
    for idx, v in enumerate(vs):
        y = math.exp(v)
        ny = int(math.floor(y))
        r_vals[idx] = cum_s0[ny] - (cum_s1[ny] / y) - v - c1

    beta = 0.72
    v0 = 2.0
    ceil_vals = np.exp((beta - 1.0) * vs)

    ax1.axhline(0.0, color=SLATE, lw=0.95, zorder=2)
    ax1.axvline(v0, color=SLATE, lw=1.1, ls=":", zorder=3)

    mask = vs >= v0
    ax1.fill_between(
        vs[mask],
        r_vals[mask],
        ceil_vals[mask],
        color=LIGHT_TEAL,
        alpha=0.72,
        zorder=2,
        label="비음수 여유분 $h(v) = e^{(\\beta-1)v} - R_q(e^v) \\geq 0$",
    )
    ax1.plot(vs, ceil_vals, color=CORAL, lw=2.2, ls="--", zorder=5, label="단측 상계 천장 $e^{(\\beta-1)v}$ ($\\beta = 0.72$)")
    ax1.plot(vs, r_vals, color=NAVY, lw=1.8, zorder=6, label="실제 가중 나머지 $f(v) = R_1(e^v)$ ($d=23$)")

    # 음수 골짜기 지점 찾기 (v in [2.3, 5.8])
    sub_mask = (vs >= 2.3) & (vs <= 5.8)
    sub_indices = np.where(sub_mask)[0]
    min_idx = int(sub_indices[np.argmin(r_vals[sub_indices])])
    v_dip = vs[min_idx]
    r_dip = r_vals[min_idx]
    c_dip = ceil_vals[min_idx]
    ax1.annotate(
        "",
        xy=(v_dip, c_dip),
        xytext=(v_dip, r_dip),
        arrowprops=dict(arrowstyle="<->", color=DARK_TEAL, lw=1.6),
        zorder=7,
    )
    ax1.annotate(
        "음수 골짜기로 깊게 내려갈수록\n여유분 $h(v) > 0$ 은 오히려 더 커짐\n(아래쪽 하한 통제가 불필요한 이유)",
        xy=(v_dip, r_dip),
        xytext=(3.55, -0.43),
        fontsize=8.4,
        color=DARK_TEAL,
        arrowprops=dict(arrowstyle="->", color=DARK_TEAL, lw=1.1),
        bbox=dict(boxstyle="round,pad=0.28", fc="white", ec=TEAL, lw=0.85),
        zorder=8,
    )
    ax1.text(v0 + 0.08, -0.49, "절단점 $v_0$", fontsize=8.5, color=SLATE)

    ax1.set_xlim(1.3, math.log(y_max))
    ax1.set_ylim(-0.55, 0.82)
    ax1.set_xlabel("로그 척도 $v = \\log y$", fontsize=10, color=DARK)
    ax1.set_ylabel("함수값", fontsize=10, color=DARK)
    ax1.set_title("(a) 단측 상계를 비음수 적분 대상 $h(v) \\geq 0$ 으로 뒤집기", fontsize=10.8, color=DARK, pad=10, weight="bold")
    ax1.legend(loc="upper right", fontsize=8.2, framealpha=0.95)
    ax1.grid(True, color=GRID_COL, lw=0.6, zorder=0)

    # (b) 변환 함수 g(s)의 유수 정화 영역과 실수축 부호 충돌 (정리 2.1 & 2.3)
    beta_s = 0.62
    t_rho = 6.8

    clean_rect = Rectangle(
        (beta_s, -t_rho),
        1.76 - beta_s,
        2.0 * t_rho,
        facecolor=LIGHT_TEAL,
        edgecolor=TEAL,
        lw=1.4,
        ls="-",
        alpha=0.52,
        zorder=2,
    )
    ax2.add_patch(clean_rect)

    ax2.axhline(0.0, color=SLATE, lw=1.0, zorder=3)
    ax2.axvline(0.5, color=GRAY, lw=1.1, ls=":", zorder=3)
    ax2.axvline(beta_s, color=NAVY, lw=1.9, ls="--", zorder=4)
    ax2.axvline(1.0, color=SLATE, lw=1.1, ls="--", zorder=3)

    # 바깥쪽(높이 |Im| > T 또는 Re < beta, 단 Re < 1)에만 이차 비틀림 영점 가능
    twist_pts = [(0.5, 9.6), (0.82, 10.6), (0.85, -9.6), (0.94, -10.9)]
    ax2.scatter(
        [p[0] for p in twist_pts],
        [p[1] for p in twist_pts],
        s=50,
        marker="^",
        color=AMBER,
        zorder=6,
        label="띠 바깥 $E_{\\chi\\chi_K}$ 영점 (무관)",
    )

    # 목표 점 rho
    rho_pt = (0.82, t_rho)
    ax2.scatter([rho_pt[0]], [rho_pt[1]], s=75, color=NAVY, zorder=8)
    ax2.annotate(
        "검사 목표점 $\\rho$\n($T := |\\mathrm{Im}(\\rho)|$ 설정 $\\Rightarrow r(\\rho)=0$)",
        xy=rho_pt,
        xytext=(1.04, 9.4),
        fontsize=8.4,
        color=NAVY,
        arrowprops=dict(arrowstyle="->", color=NAVY, lw=1.2),
        bbox=dict(boxstyle="round,pad=0.26", fc=LIGHT_BLUE, ec=BLUE, lw=0.8),
        zorder=9,
    )

    # s = 1 제거가능 특이점
    ax2.scatter([1.0], [0.0], s=68, facecolors="white", edgecolors=TEAL, linewidths=2.2, zorder=8)
    ax2.annotate(
        "$s = 1$ 제거가능 특이점\n($G_q(1)=c_q \\Rightarrow r(1)=0$)",
        xy=(1.0, 0.0),
        xytext=(1.07, -4.4),
        fontsize=8.3,
        color=DARK_TEAL,
        arrowprops=dict(arrowstyle="->", color=TEAL, lw=1.1),
        bbox=dict(boxstyle="round,pad=0.25", fc="white", ec=TEAL, lw=0.8),
        zorder=9,
    )

    # 가상 수렴횡좌표 sigma_c in (beta, 1) 부호 잠금 표시
    sig_c = 0.79
    ax2.scatter([sig_c], [0.0], s=72, marker="D", color=CORAL, zorder=8)
    ax2.annotate(
        "가상 경계 $\\sigma_c > \\beta$ 부호 잠금:\n"
        "① $h(v)\\geq 0 \\Rightarrow r(\\sigma_c) \\leq 0$\n"
        "② $x(1-x)>0 \\Rightarrow r(\\sigma_c) \\geq 0$\n"
        "$\\therefore r(\\sigma_c)=0$ (극점 소멸 모순)",
        xy=(sig_c, 0.0),
        xytext=(0.31, -11.3),
        fontsize=8.2,
        color=DARK_RED,
        arrowprops=dict(arrowstyle="->", color=CORAL, lw=1.2),
        bbox=dict(boxstyle="round,pad=0.28", fc=LIGHT_CORAL, ec=CORAL, lw=0.85),
        zorder=9,
    )

    ax2.text(
        1.22,
        3.2,
        "깨끗한 소수 $d \\equiv d_0 \\;(\\mathrm{mod}\\; q_0)$ 선택:\n"
        "이 영역 안 모든 $E_{\\chi\\chi_K}(s) \\neq 0$\n"
        "$\\Rightarrow r(s) = \\frac{n(s)}{\\varphi(q_0)s(1-s)}$",
        fontsize=8.5,
        color=DARK_TEAL,
        ha="center",
        bbox=dict(boxstyle="round,pad=0.3", fc="white", ec=TEAL, lw=0.85),
        zorder=9,
    )
    ax2.text(beta_s + 0.02, 7.6, "$\\mathrm{Re}(s)=\\beta$", fontsize=8.5, color=NAVY, ha="left", weight="bold")

    ax2.set_xlim(0.28, 1.74)
    ax2.set_ylim(-13.0, 13.0)
    ax2.set_xlabel("실수부 $\\mathrm{Re}(s)$", fontsize=10, color=DARK)
    ax2.set_ylabel("허수부 $\\mathrm{Im}(s)$", fontsize=10, color=DARK)
    ax2.set_title("(b) 이차 비틀림 극점 분리와 단측 란다우 보조정리의 결합", fontsize=10.8, color=DARK, pad=10, weight="bold")
    ax2.legend(loc="upper left", fontsize=8.2, framealpha=0.94)
    ax2.grid(True, color=GRID_COL, lw=0.6, zorder=0)

    fig.tight_layout(pad=1.5)
    fig.savefig(OUT_DIR / "02_remainder_and_pole_cancellation.png", dpi=220)
    plt.close(fig)


def make_ch2_fig2() -> None:
    """02_polylog_decay_and_scale_bridge.png: 정리 2.5 다중로그 감쇠와 x_1 척도 증폭."""
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(13.4, 5.7), dpi=220)
    style_axes(ax1)
    style_axes(ax2)

    # (a) 넓은 범위 y <= 25000 에서 |R_1(e^v)| 의 실제 감쇠와 1 / v^B 포락선
    y_max = 25000
    lam = von_mangoldt_array(y_max)
    lam_k = np.array([lam[n] * (1 - legendre_symbol(n, 7)) if n >= 1 else 0.0 for n in range(y_max + 1)])
    c1 = compute_c1(7)

    vs = np.linspace(1.2, math.log(y_max), 650)
    cum_s0 = np.cumsum(np.concatenate(([0.0], lam_k[1:] / np.arange(1, y_max + 1))))
    cum_s1 = np.cumsum(lam_k)

    abs_r = np.empty_like(vs)
    for idx, v in enumerate(vs):
        y = math.exp(v)
        ny = int(math.floor(y))
        r_val = cum_s0[ny] - (cum_s1[ny] / y) - v - c1
        abs_r[idx] = abs(r_val)

    env1 = 0.85 / vs
    env2 = 1.65 / (vs ** 2)

    ax1.plot(vs, env1, color=AMBER, lw=1.8, ls="--", zorder=4, label="로그 감쇠 포락선 $\\propto (\\log y)^{-1} = v^{-1}$")
    ax1.plot(vs, env2, color=CORAL, lw=2.0, ls="-.", zorder=5, label="이중로그 포락선 $\\propto (\\log y)^{-2} = v^{-2}$")
    ax1.plot(vs, abs_r, color=NAVY, lw=1.6, zorder=6, label="실제 $|R_1(e^v)|$ ($d = 7,\\; y \\leq 25000$)")

    ax1.annotate(
        "명제 2.4(1) 립시츠 완만 변화:\n기울기 $|R_q(e^v)-R_q(e^u)| \\leq 26(v-u)$\n(바늘 스파이크 발생 원천 차단)",
        xy=(4.2, abs_r[195]),
        xytext=(3.7, 0.42),
        fontsize=8.5,
        color=DARK,
        arrowprops=dict(arrowstyle="->", color=SLATE, lw=1.1),
        bbox=dict(boxstyle="round,pad=0.28", fc=LIGHT_BLUE, ec=BLUE, lw=0.8),
    )

    ax1.set_xlim(1.2, math.log(y_max))
    ax1.set_ylim(0.0, 0.72)
    ax1.set_xlabel("로그 척도 $v = \\log y$", fontsize=10, color=DARK)
    ax1.set_ylabel("절댓값 $|R_1(e^v)|$", fontsize=10, color=DARK)
    ax1.set_title("(a) 정량적 타우버 정리(정리 2.5)에 의한 $|R_q(y)| \\leq (\\log y)^{-B}$ 감쇠", fontsize=10.6, color=DARK, pad=10, weight="bold")
    ax1.legend(loc="upper right", fontsize=8.3, framealpha=0.94)
    ax1.grid(True, color=GRID_COL, lw=0.6, zorder=0)

    # (b) 목표 척도 x 와 초지수 보조 척도 x_1 에서 정리 2.5의 감쇠력 비교 다이어그램
    ax2.set_xlim(-0.1, 10.3)
    ax2.set_ylim(0.0, 6.8)
    ax2.axis("off")

    box_top = FancyBboxPatch(
        (0.35, 3.85),
        9.5,
        2.35,
        boxstyle="round,pad=0.25",
        facecolor=LIGHT_CORAL,
        edgecolor=CORAL,
        lw=1.3,
    )
    ax2.add_patch(box_top)
    ax2.text(
        5.1,
        5.72,
        "① 목표 척도 $y = x$ 에 직접 대입할 때 (고전적 무영점 영역의 한계)",
        fontsize=9.5,
        color=DARK_RED,
        ha="center",
        weight="bold",
    )
    ax2.text(
        5.1,
        4.68,
        "$|R_{q_0}(x)| \\leq (\\log x)^{-B} \\quad \\gg \\quad x^{-1/2 + \\varepsilon}$\n"
        "아무리 $B$ 를 크게 잡아도 로그 감쇠는 목표 거듭제곱 $x^{-1/2+\\varepsilon}$ 에 도달 불가",
        fontsize=8.85,
        color=DARK,
        ha="center",
        linespacing=1.45,
    )

    # 중앙 연결 화살표 및 중앙 배지
    ax2.annotate(
        "",
        xy=(2.2, 2.92),
        xytext=(2.2, 3.75),
        arrowprops=dict(arrowstyle="-|>", color=NAVY, lw=2.1, mutation_scale=15),
    )
    ax2.text(
        5.65,
        3.34,
        "제3~4장 3단계 척도 증폭: $\\log x_1 \\geq x^{\\delta/12}$ 및 $B \\geq 24/\\delta$",
        fontsize=8.5,
        color=NAVY,
        ha="center",
        va="center",
        weight="bold",
        bbox=dict(boxstyle="round,pad=0.24", fc=LIGHT_BLUE, ec=BLUE, lw=0.8),
    )

    box_bot = FancyBboxPatch(
        (0.35, 0.3),
        9.5,
        2.45,
        boxstyle="round,pad=0.25",
        facecolor=LIGHT_TEAL,
        edgecolor=TEAL,
        lw=1.4,
    )
    ax2.add_patch(box_bot)
    ax2.text(
        5.1,
        2.28,
        "② 거대 보조 척도 $y = x_1 \\geq \\exp(x^{\\delta/12})$ 에 대입할 때 (제4.3절 정리 4.3)",
        fontsize=9.5,
        color=DARK_TEAL,
        ha="center",
        weight="bold",
    )
    ax2.text(
        5.1,
        1.16,
        "$|R_{q_0}(x_1)|,\\; |R_1(x_1)| \\leq (\\log x_1)^{-B} \\leq (x^{\\delta/12})^{-24/\\delta} = x^{-2} \\ll x^{-1/2 + \\varepsilon}$\n"
        "보조 척도의 찌꺼기 오차가 $x^{-2}$ 급으로 완전히 소거되어 $R_{q_0}(x)$ 상계만 깔끔하게 분리됨",
        fontsize=8.8,
        color=DARK,
        ha="center",
        linespacing=1.45,
    )

    ax2.set_title("(b) 왜 약한 다중로그 감쇠(정리 2.5)가 제4장에서 $x^{-2}$ 초강력 소거기가 되는가?", fontsize=10.6, color=DARK, pad=10, weight="bold")

    fig.tight_layout(pad=1.5)
    fig.savefig(OUT_DIR / "02_polylog_decay_and_scale_bridge.png", dpi=220)
    plt.close(fig)


def main() -> None:
    make_ch1_fig()
    make_ch2_fig1()
    make_ch2_fig2()
    print(f"렌더링 완료: {OUT_DIR}")


if __name__ == "__main__":
    main()
