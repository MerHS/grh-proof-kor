# /// script
# requires-python = ">=3.11"
# dependencies = [
#     "matplotlib>=3.8",
#     "numpy>=1.26",
# ]
# ///
"""main_proof 1부(제1장·제2장) 및 2부(제3장·제4장) 본문용 시각 자료(총 7종) 생성 스크립트."""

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


def make_ch3_fig1() -> None:
    """03_scales_and_sparse_behrend.png: 제3장 3단계 초지수 척도 위계와 구면 베렌트 희소 집합 Phi_b."""
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(13.8, 6.0), dpi=220)
    style_axes(ax1)
    style_axes(ax2)

    # (a) 매개변수 위계 다이어그램 (이중 로그 척도 감각 시각화)
    ax1.set_xlim(0.0, 10.5)
    ax1.set_ylim(-0.3, 8.3)
    ax1.axis("off")

    tiers = [
        (7.25, 1.45, LIGHT_GRAY, SLATE, "$C_0(P),\\; q_0,\\; d$", "고정 상수 ($O(1)$)"),
        (6.2, 2.55, LIGHT_BLUE, BLUE, "$m \\approx \\sqrt{x},\\; x,\\; r \\approx x^5$", "기본 목표 척도"),
        (5.05, 5.15, LIGHT_BLUE, NAVY, "$q_1 \\approx x^{11.5},\\; \\mathrm{rd}_E,\\; \\Delta \\approx x^{40}$", "원분 도체 · 간극"),
        (3.85, 6.5, LIGHT_TEAL, TEAL, "$x_1 = \\lfloor \\exp(x^{\\varepsilon/6}) \\rfloor$", "중간 초지수 절단 ($\\log x_1 \\approx W = x^{\\varepsilon/6}$)"),
        (2.6, 8.0, LIGHT_AMBER, AMBER, "$b \\approx \\exp(x^\\varepsilon),\\quad a = xb$", "장거리 절단 척도 ($\\log b \\approx W^6 = x^\\varepsilon$)"),
        (1.35, 9.1, LIGHT_CORAL, CORAL, "$M = p_0 p_1 \\in [b^{20}, b^{22}]$", "주레벨 ($p_i \\equiv 1 \\;(\\mathrm{mod}\\; q_2^2)$)"),
        (0.15, 10.1, "#F3E8FF", "#7C3AED", "$N \\equiv 1 \\;(\\mathrm{mod}\\; q_2^2),\\; \\log N \\asymp m\\log b$", "레벨 소수 ($N \\geq b^{101} > x_1$)"),
    ]

    for y_pos, width, fc, ec, math_lbl, desc_lbl in tiers:
        bar = FancyBboxPatch(
            (0.25, y_pos),
            width,
            0.78,
            boxstyle="round,pad=0.1",
            facecolor=fc,
            edgecolor=ec,
            lw=1.35,
        )
        ax1.add_patch(bar)
        ax1.text(0.45, y_pos + 0.41, math_lbl, fontsize=8.7, color=DARK, va="center", ha="left", weight="bold")
        if width < 5.0:
            ax1.text(0.35 + width + 0.16, y_pos + 0.41, desc_lbl, fontsize=8.1, color=SLATE, va="center", ha="left")
        else:
            ax1.text(0.25 + width - 0.16, y_pos + 0.41, desc_lbl, fontsize=8.0, color=DARK, va="center", ha="right")

    # 우측 상단 핵심 브리지 콜아웃 박스
    callout = FancyBboxPatch(
        (5.78, 5.08),
        4.52,
        2.92,
        boxstyle="round,pad=0.18",
        facecolor="white",
        edgecolor=NAVY,
        lw=1.2,
    )
    ax1.add_patch(callout)
    ax1.text(8.04, 7.62, "왜 초지수 격차 $x \\ll x_1 \\ll b$ 인가?", fontsize=8.8, color=NAVY, ha="center", weight="bold")
    ax1.text(
        5.96,
        6.34,
        "① 법 $q_2^2 = (q_0 d)^{2(s+6)} \\leq W^n = (\\log b)^{n/6}$\n"
        "   $\\Rightarrow$ 지겔-발피시 정리로 $[b^{10}, b^{11}]$ 에서\n"
        "   합동 소수 $p_0, p_1, N$ 즉시 추출 가능\n"
        "② $\\log x_1 \\geq x^{\\delta/12}$ 이므로 정리 2.5 대입 시\n"
        "   $|R_q(x_1)| \\leq (\\log x_1)^{-B} \\leq x^{-2}$ 소거",
        fontsize=7.85,
        color=DARK,
        va="center",
        ha="left",
        linespacing=1.38,
    )
    ax1.set_title("(a) 허용 데이터의 3단계 절단 척도와 매개변수 크기 위계 (Table 3.1)", fontsize=10.5, color=DARK, pad=8, weight="bold")

    # (b) 무한 자리 군 Phi 분할(Phi_a vs Phi_b)과 구면 베렌트 희소성
    theta = np.linspace(0, 2 * np.pi, 360)
    r_circ = 1.0
    ax2.plot(r_circ * np.cos(theta), r_circ * np.sin(theta), color=SPINE_COL, lw=1.6, zorder=2)

    # 우측 반원 아크: pi_{q_0}(tau) = +1 (Phi_a)
    th_a = np.linspace(-0.36 * np.pi, 0.36 * np.pi, 10)
    ax2.scatter(np.cos(th_a), np.sin(th_a), s=62, color=BLUE, zorder=5, label="$\\Phi_a$: $\\pi_{q_0}(\\tau)=+1$ ($|\\Phi_a|=T(s)$, $\\kappa=a/x_1$)")

    # 좌측 반원 아크: pi_{q_0}(sigma) = -1 내부의 희소 집합 Phi_b 및 일반 원소
    th_minus_all = np.linspace(0.62 * np.pi, 1.38 * np.pi, 13)
    behrend_idx = [1, 2, 5, 9, 11]  # 비등차 구면 베렌트 패턴 예시
    other_idx = [i for i in range(len(th_minus_all)) if i not in behrend_idx]

    ax2.scatter(
        np.cos(th_minus_all[other_idx]),
        np.sin(th_minus_all[other_idx]),
        s=46,
        facecolors="white",
        edgecolors=SLATE,
        linewidths=1.4,
        zorder=4,
        label="그 외 자리 $\\tau \\notin \\Phi_b$ (작은 가중치 $\\kappa=a/x_1$)",
    )
    ax2.scatter(
        np.cos(th_minus_all[behrend_idx]),
        np.sin(th_minus_all[behrend_idx]),
        s=88,
        marker="D",
        color=CORAL,
        zorder=6,
        label="희소 집합 $\\Phi_b$: $\\pi_{q_0}(\\sigma)=-1$ (큰 가중치 $\\kappa=b$)",
    )

    # 위아래 일반 잉여류 점들
    th_rest = np.concatenate([np.linspace(0.43 * np.pi, 0.56 * np.pi, 3), np.linspace(1.44 * np.pi, 1.57 * np.pi, 3)])
    ax2.scatter(np.cos(th_rest), np.sin(th_rest), s=42, facecolors="white", edgecolors=SLATE, linewidths=1.3, zorder=4)

    # 프로베니우스 3항 충돌 회피 화살표 표시
    p1 = (np.cos(th_minus_all[1]), np.sin(th_minus_all[1]))
    p2 = (np.cos(th_minus_all[5]), np.sin(th_minus_all[5]))
    p_forbid = (np.cos(th_minus_all[8]), np.sin(th_minus_all[8]))
    ax2.annotate(
        "",
        xy=p2,
        xytext=p1,
        arrowprops=dict(arrowstyle="->", color=TEAL, lw=1.6, connectionstyle="arc3,rad=0.22"),
        zorder=7,
    )
    ax2.annotate(
        "",
        xy=p_forbid,
        xytext=p2,
        arrowprops=dict(arrowstyle="->", color=AMBER, lw=1.5, ls="--", connectionstyle="arc3,rad=0.22"),
        zorder=7,
    )
    ax2.scatter([p_forbid[0]], [p_forbid[1]], s=95, marker="x", color=DARK_RED, linewidths=2.3, zorder=8)

    # 중앙 구면 베렌트 원리 요약 카드
    center_box = FancyBboxPatch(
        (-0.62, -0.44),
        1.24,
        0.88,
        boxstyle="round,pad=0.06",
        facecolor=LIGHT_TEAL,
        edgecolor=TEAL,
        lw=1.1,
        zorder=5,
    )
    ax2.add_patch(center_box)
    ax2.text(
        0.0,
        0.0,
        "무한 자리 군 $\\Phi \\cong (\\mathbb{Z}/q_1\\mathbb{Z})^\\times$\n"
        "구면 베렌트 지수 $S \\subset [0, 2^s)$:\n"
        "$\\sum v_l^2 = R$ 엄격 볼록성\n"
        "$\\Rightarrow \\mathrm{Sparse}(s, kt, \\Phi_b)$ 성립\n"
        "($\\varepsilon \\ell^i,\\; \\varepsilon' \\ell^j$ 3점 충돌 원천 차단)",
        fontsize=8.0,
        color=DARK,
        ha="center",
        va="center",
        linespacing=1.35,
        zorder=6,
    )

    ax2.text(-1.42, -1.26, "$\\Phi_b = \\{u(-1)g^e : e \\in S\\}$\n밀도 $|\\Phi_b| \\geq T(s)/\\log b$", fontsize=8.1, color=DARK_RED, ha="left", weight="bold")
    ax2.text(1.42, -1.26, "$u(-\\nu): \\Phi_a \\to \\Phi_b$\n($\\nu \\equiv 1 \\;(\\mathrm{mod}\\; q_0)$ 필터)", fontsize=8.1, color=NAVY, ha="right", weight="bold")

    ax2.set_xlim(-1.48, 1.48)
    ax2.set_ylim(-1.42, 1.38)
    ax2.set_xticks([])
    ax2.set_yticks([])
    ax2.set_title("(b) 무한 자리 군 $\\Phi$ 의 가중치 배치와 $\\mathrm{Sparse}(s, kt, \\Phi_b)$ 기하학", fontsize=10.5, color=DARK, pad=8, weight="bold")
    ax2.legend(loc="upper center", fontsize=7.9, framealpha=0.95, ncol=1)

    fig.tight_layout(pad=1.4)
    fig.savefig(OUT_DIR / "03_scales_and_sparse_behrend.png", dpi=220)
    plt.close(fig)


def make_ch3_fig2() -> None:
    """03_twisted_lattice_product_formula.png: 유리수 곱 공식 시소와 비틀린 격자 곱 공식(정리 3.4)."""
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(13.8, 5.9), dpi=220)
    style_axes(ax1)
    style_axes(ax2)

    # (a) 유리수 q = 12 / 35 = 2^2 * 3^1 * 5^(-1) * 7^(-1) 의 자리별 로그 절댓값 합 = 0
    labels = [
        "복소수 크기\n$\\log|q|_\\infty$",
        "$2$-진\n$\\log|q|_2$",
        "$3$-진\n$\\log|q|_3$",
        "$5$-진\n$\\log|q|_5$",
        "$7$-진\n$\\log|q|_7$",
        "그 외 소수\n$p \\geq 11$",
    ]
    vals = [
        math.log(12.0 / 35.0),
        -2.0 * math.log(2.0),
        -1.0 * math.log(3.0),
        1.0 * math.log(5.0),
        1.0 * math.log(7.0),
        0.0,
    ]
    colors = [CORAL if v < 0 else (TEAL if v > 0 else GRAY) for v in vals]
    xs = np.arange(len(labels))

    ax1.axhline(0.0, color=DARK, lw=1.1, zorder=3)
    bars = ax1.bar(xs, vals, width=0.56, color=colors, edgecolor=DARK, linewidth=0.8, alpha=0.88, zorder=4)

    for bar, v in zip(bars, vals):
        offset = 0.09 if v >= 0 else -0.15
        ax1.text(
            bar.get_x() + bar.get_width() / 2.0,
            v + offset,
            f"{v:+.2f}",
            ha="center",
            va="bottom" if v >= 0 else "top",
            fontsize=8.3,
            color=DARK,
            weight="bold",
        )

    ax1.annotate(
        "유리수 곱 공식 시소 ($q = \\frac{12}{35} = 2^2 \\cdot 3 \\cdot 5^{-1} \\cdot 7^{-1}$):\n"
        "$\\log|q| + \\sum_p \\log|q|_p = -1.07 - 1.39 - 1.10 + 1.61 + 1.95 = 0$\n"
        "$\\Rightarrow$ 명제 3.3(1): $\\mathrm{ht}(z) \\leq H,\\; |\\sigma(z)| \\leq e^{c'} \\;\\Rightarrow\\; -H \\leq c'$",
        xy=(3.0, math.log(5.0)),
        xytext=(0.15, 2.38),
        fontsize=8.2,
        color=NAVY,
        bbox=dict(boxstyle="round,pad=0.3", fc=LIGHT_BLUE, ec=BLUE, lw=0.9),
        zorder=6,
    )

    ax1.set_xticks(xs)
    ax1.set_xticklabels(labels, fontsize=8.3)
    ax1.set_ylim(-1.85, 3.25)
    ax1.set_ylabel("로그 절댓값 기여도", fontsize=9.8, color=DARK)
    ax1.set_title("(a) 유리수 곱 공식($\\sum_v \\log|q|_v = 0$)과 아델 높이 하계 원리", fontsize=10.5, color=DARK, pad=8, weight="bold")
    ax1.grid(True, axis="y", color=GRID_COL, lw=0.6, zorder=0)

    # (b) 정리 3.4 비틀린 격자 곱 공식의 3단계 조립 다이어그램
    ax2.set_xlim(0.0, 10.4)
    ax2.set_ylim(0.0, 7.4)
    ax2.axis("off")

    # 좌상단: 아르키메데스 공부피 상계
    b_arch = FancyBboxPatch((0.25, 4.55), 5.65, 2.25, boxstyle="round,pad=0.18", facecolor=LIGHT_BLUE, edgecolor=BLUE, lw=1.3)
    ax2.add_patch(b_arch)
    ax2.text(3.07, 6.42, "아르키메데스 자리 ($\\forall \\sigma \\in \\mathrm{Aut}(\\mathbb{C})$, 자명 리프트 $\\Theta_1$)", fontsize=8.6, color=NAVY, ha="center", weight="bold")
    ax2.text(
        3.07,
        5.35,
        "주 기저 $\\mathrm{cov}(y) \\leq c$  +  보조 기저 $\\|\\Theta_1 z_i\\|_\\sigma^2 \\leq e^{b_{\\mathrm{short}}}$\n"
        "피셔 부등식 $\\Longrightarrow$  $|\\sigma(\\mathrm{Gram}(1))| \\leq \\exp(c + n' b_{\\mathrm{short}})$",
        fontsize=8.15,
        color=DARK,
        ha="center",
        va="center",
        linespacing=1.42,
    )

    # 좌하단: l-진 자리별 비틀림 적분성
    b_padic = FancyBboxPatch((0.25, 1.75), 5.65, 2.35, boxstyle="round,pad=0.18", facecolor=LIGHT_TEAL, edgecolor=TEAL, lw=1.3)
    ax2.add_patch(b_padic)
    ax2.text(3.07, 3.72, "비-아르키메데스 자리 ($\\iota \\mid \\ell$ 마다 허용 비틀림 $\\Theta_{\\xi_\\iota}$ 선택)", fontsize=8.6, color=DARK_TEAL, ha="center", weight="bold")
    ax2.text(
        3.07,
        2.62,
        "$\\mathrm{Gram}(1) = (|\\gamma|^{2n'}\\mathrm{Gram}(\\xi_\\iota)) \\cdot |\\gamma|^{-2n'} \\cdot \\frac{Z(1)}{Z(\\xi_\\iota)}$\n"
        "초거리 적분성 $\\Longrightarrow$  $\\mathrm{ht}(\\mathrm{Gram}(1)) \\leq 2\\delta + n' b_{\\mathrm{denom}} + b_{\\mathrm{vol}}$",
        fontsize=8.1,
        color=DARK,
        ha="center",
        va="center",
        linespacing=1.42,
    )

    # 우측 중앙: 상수 Gram(1) != 0 합류 박스
    b_join = FancyBboxPatch((6.45, 3.35), 3.7, 2.25, boxstyle="round,pad=0.18", facecolor=LIGHT_AMBER, edgecolor=AMBER, lw=1.4)
    ax2.add_patch(b_join)
    ax2.text(8.3, 5.18, "고정 상수 $\\mathrm{Gram}(1) \\neq 0$", fontsize=8.8, color=DARK_AMBER, ha="center", weight="bold")
    ax2.text(
        8.3,
        4.15,
        "$\\iota$ 에 무관한 단일 복소수\n"
        "명제 3.3(1)(ii) 대입:\n"
        "$-\\mathrm{ht}(\\mathrm{Gram}(1)) \\leq c + n'b_{\\mathrm{short}}$",
        fontsize=8.05,
        color=DARK,
        ha="center",
        va="center",
        linespacing=1.38,
    )

    # 화살표 연결
    ax2.annotate("", xy=(6.4, 4.85), xytext=(5.95, 5.55), arrowprops=dict(arrowstyle="-|>", color=BLUE, lw=1.8, mutation_scale=13))
    ax2.annotate("", xy=(6.4, 4.05), xytext=(5.95, 3.05), arrowprops=dict(arrowstyle="-|>", color=TEAL, lw=1.8, mutation_scale=13))
    ax2.annotate("", xy=(8.3, 1.48), xytext=(8.3, 3.28), arrowprops=dict(arrowstyle="-|>", color=CORAL, lw=2.0, mutation_scale=14))

    # 하단 최종 결론 배너
    b_out = FancyBboxPatch((0.25, 0.25), 9.9, 1.12, boxstyle="round,pad=0.15", facecolor=LIGHT_CORAL, edgecolor=CORAL, lw=1.5)
    ax2.add_patch(b_out)
    ax2.text(
        5.2,
        0.81,
        "정리 3.4 (비틀린 격자 곱 공식):   $0 \\leq c + 2\\delta + n'(b_{\\mathrm{short}} + b_{\\mathrm{denom}}) + b_{\\mathrm{vol}}$",
        fontsize=9.3,
        color=DARK_RED,
        ha="center",
        va="center",
        weight="bold",
    )

    ax2.set_title("(b) 비틀린 격자 곱 공식(정리 3.4)의 3단계 증명 흐름도", fontsize=10.5, color=DARK, pad=8, weight="bold")

    fig.tight_layout(pad=1.4)
    fig.savefig(OUT_DIR / "03_twisted_lattice_product_formula.png", dpi=220)
    plt.close(fig)


def make_ch4_fig1() -> None:
    """04_hermitian_chains_and_seesaw_bridge.png: 평행 에르미트 사슬 시소 다리와 c_B 정규화 환전."""
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(13.8, 5.9), dpi=220)
    style_axes(ax1)
    style_axes(ax2)

    # (a) 상단 완전 정부호 사슬 X_j 와 하단 부정부호->정부호 사슬 Y_j 의 시소 사다리
    ax1.set_xlim(0.0, 10.6)
    ax1.set_ylim(0.0, 7.2)
    ax1.axis("off")

    x_positions = [1.2, 3.8, 6.5, 9.2]
    top_labels = [
        ("$U(X_0)$", "$\\mathrm{rk}=k$\n완전 정부호"),
        ("$U(X_1)$", "$\\mathrm{rk}=k+t+1$\n완전 정부호"),
        ("$\\cdots$", "$m$단계 사슬"),
        ("$U(X_m)$", "$\\mathrm{rk}=n_m$\n완전 정부호"),
    ]
    bot_labels = [
        ("$U(Y_0)$", "$\\mathrm{rk}=r$ (부정부호)\n$X_0 \\perp H^{\\frac{m-2}{2}} \\perp \\langle -N\\rangle$"),
        ("$U(Y_1)$", "$\\mathrm{rk}=r+t$\n쌍곡 차원 감소"),
        ("$\\cdots$", "$m$단계 사슬"),
        ("$U(Y_m)$", "$\\mathrm{rk}=r+mt$\n완전 정부호 ($Y_m \\subset X_m$)"),
    ]

    for idx, xp in enumerate(x_positions):
        # 상단 노드
        fc_t = LIGHT_TEAL if idx != 2 else LIGHT_GRAY
        ec_t = TEAL if idx != 2 else GRAY
        w_box = 2.0 if idx != 2 else 1.25
        bx_t = FancyBboxPatch((xp - w_box / 2, 4.85), w_box, 1.45, boxstyle="round,pad=0.12", facecolor=fc_t, edgecolor=ec_t, lw=1.35)
        ax1.add_patch(bx_t)
        ax1.text(xp, 5.88, top_labels[idx][0], fontsize=9.3, color=DARK_TEAL if idx != 2 else SLATE, ha="center", weight="bold")
        ax1.text(xp, 5.23, top_labels[idx][1], fontsize=7.6, color=DARK, ha="center", va="center", linespacing=1.28)

        # 하단 노드
        fc_b = LIGHT_CORAL if idx == 0 else (LIGHT_BLUE if idx == 3 else (LIGHT_AMBER if idx == 1 else LIGHT_GRAY))
        ec_b = CORAL if idx == 0 else (BLUE if idx == 3 else (AMBER if idx == 1 else GRAY))
        bx_b = FancyBboxPatch((xp - w_box / 2, 1.25), w_box, 1.58, boxstyle="round,pad=0.12", facecolor=fc_b, edgecolor=ec_b, lw=1.35)
        ax1.add_patch(bx_b)
        ax1.text(xp, 2.45, bot_labels[idx][0], fontsize=9.3, color=DARK, ha="center", weight="bold")
        ax1.text(xp, 1.72, bot_labels[idx][1], fontsize=7.35, color=DARK, ha="center", va="center", linespacing=1.28)

    # 가로 사슬 화살표
    for idx in range(3):
        w_l = 1.0 if idx != 2 else 0.63
        w_r = 1.0 if idx + 1 != 2 else 0.63
        x_start = x_positions[idx] + w_l
        x_end = x_positions[idx + 1] - w_r
        ax1.annotate("", xy=(x_end, 5.58), xytext=(x_start, 5.58), arrowprops=dict(arrowstyle="-|>", color=TEAL, lw=1.6))
        ax1.annotate("", xy=(x_end, 2.04), xytext=(x_start, 2.04), arrowprops=dict(arrowstyle="-|>", color=NAVY, lw=1.6))

    ax1.text(5.2, 6.62, "상단 정부호 세타 리프트 $\\widetilde{\\Theta}_{\\vartheta, \\Psi}$ (CM 형식군 가분성 계산 용이)", fontsize=8.4, color=DARK_TEAL, ha="center", weight="bold")
    ax1.text(5.2, 0.58, "하단 목표 세타 리프트 $\\Theta_\\vartheta : V_Y \\hookrightarrow S(\\vartheta)$ (목표 비틀린 격자 부여)", fontsize=8.4, color=NAVY, ha="center", weight="bold")

    # 좌우 세로 시소 다리 화살표
    ax1.annotate("", xy=(1.2, 2.92), xytext=(1.2, 4.78), arrowprops=dict(arrowstyle="-|>", color=CORAL, lw=2.0, mutation_scale=14))
    ax1.text(2.42, 3.86, "푸앵카레 사상 $\\mathcal{P}_s$\n$V_X^{\\mathrm{ram}} \\to V_Y$", fontsize=8.1, color=DARK_RED, ha="center", va="center",
             bbox=dict(boxstyle="round,pad=0.2", fc="white", ec=CORAL, lw=0.85))

    ax1.annotate("", xy=(9.2, 2.92), xytext=(9.2, 4.78), arrowprops=dict(arrowstyle="-|>", color=BLUE, lw=2.0, mutation_scale=14))
    ax1.text(7.55, 3.86, "여차원 $1$ 부분공간 제한\n시소 등식: $\\Theta_\\vartheta(\\mathcal{P}(c_{\\mathrm{ss}}^{-1}\\varphi)) = \\widetilde{\\Theta}_{\\vartheta,\\Psi}(\\varphi)$",
             fontsize=7.95, color=NAVY, ha="center", va="center",
             bbox=dict(boxstyle="round,pad=0.22", fc=LIGHT_BLUE, ec=BLUE, lw=0.85))

    ax1.set_title("(a) 평행 에르미트 공간 사슬과 반복 시소 항등식(Seesaw Identity) 구조", fontsize=10.5, color=DARK, pad=8, weight="bold")

    # (b) 역이득 인자 c_B = prod l^(-g_l) 에 의한 l-진 가분성 -> 복소 노름 환전
    cats = ["정규화 전\n$\\Theta_1(\\mathcal{P}_s^{(0)}\\varphi)$", "역이득 $c_B$ 정규화 후\n$\\Theta_1(\\mathcal{P}_s\\varphi) = c_B\\Theta_1(\\mathcal{P}_s^{(0)}\\varphi)$"]
    x_c = np.array([0.0, 1.35])
    w_b = 0.36

    # 모식적 로그 스케일 비율 (직관적 정량 비교)
    arch_vals = [1.0, 0.58]   # 복소 노름 제곱 로그: M + 2*sum(gamma_l log l) - m*rem  -->  M - m*rem + L
    padic_vals = [-0.42, 0.04]  # l-진 노름 제곱 로그 합: -2*sum(gamma_l log l)  -->  +2*err <= 2*E (거의 0)

    ax2.axhline(0.0, color=DARK, lw=1.05, zorder=3)
    ax2.bar(x_c - w_b / 2 - 0.03, arch_vals, width=w_b, color=BLUE, edgecolor=DARK, lw=0.85, zorder=4, label="복소 켤레 노름 로그 $\\log\\|\\cdot\\|_\\sigma^2$")
    ax2.bar(x_c + w_b / 2 + 0.03, padic_vals, width=w_b, color=TEAL, edgecolor=DARK, lw=0.85, zorder=4, label="비분해 소수 $\\ell$-진 로그 합")

    # 감소/상승 화살표 표시
    ax2.annotate(
        "복소 노름 제곱 축소:\n$\\times c_B^2 \\approx \\exp(-2\\sum \\gamma_\\ell\\log\\ell)$\n$\\Rightarrow \\leq \\exp(\\mathcal{M} - m\\cdot\\mathrm{rem} + \\mathcal{L})$",
        xy=(1.35 - w_b / 2 - 0.03, 0.58),
        xytext=(0.48, 1.08),
        fontsize=8.05,
        color=NAVY,
        ha="center",
        arrowprops=dict(arrowstyle="->", color=NAVY, lw=1.3),
        bbox=dict(boxstyle="round,pad=0.25", fc=LIGHT_BLUE, ec=BLUE, lw=0.85),
        zorder=7,
    )
    ax2.annotate(
        "비분해 소수 $\\ell < x_1$ 가분성 여유분:\nCM 형식군 합동으로 쌓인 $\\ell^{g_\\ell}$ 인자를\n$c_B = \\prod \\ell^{-g_\\ell} \\in \\mathbb{Q}_{>0}$ 로 약분\n($\\ell$-진 적분성 손실 $\\leq 2\\mathcal{E}$ 이내 유지)",
        xy=(0.0 + w_b / 2 + 0.03, -0.42),
        xytext=(0.76, -0.68),
        fontsize=7.95,
        color=DARK_TEAL,
        ha="center",
        arrowprops=dict(arrowstyle="->", color=DARK_TEAL, lw=1.3),
        bbox=dict(boxstyle="round,pad=0.25", fc=LIGHT_TEAL, ec=TEAL, lw=0.85),
        zorder=7,
    )

    ax2.set_xticks(x_c)
    ax2.set_xticklabels(cats, fontsize=8.8, weight="bold")
    ax2.set_xlim(-0.55, 1.95)
    ax2.set_ylim(-0.92, 1.42)
    ax2.set_yticks([])
    ax2.set_ylabel("상대적 로그 높이 척도 (모식도)", fontsize=9.6, color=DARK)
    ax2.set_title("(b) 역이득 인자 $c_B$ 의 $\\ell$-진 가분성 $\\to$ 아르키메데스 길이 환전 (정리 A)", fontsize=10.5, color=DARK, pad=8, weight="bold")
    ax2.legend(loc="upper right", fontsize=8.0, framealpha=0.95)
    ax2.grid(True, axis="y", color=GRID_COL, lw=0.6, zorder=0)

    fig.tight_layout(pad=1.4)
    fig.savefig(OUT_DIR / "04_hermitian_chains_and_seesaw_bridge.png", dpi=220)
    plt.close(fig)


def make_ch4_fig2() -> None:
    """04_master_cancellation_and_closure.png: d_T M 주항 상쇄와 GRH·RH 최종 완결 파이프라인."""
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(13.8, 6.0), dpi=220)
    style_axes(ax1)
    style_axes(ax2)

    # (a) 정리 4.2 주 높이항 d_T M 의 완전 상쇄 다이어그램
    ax1.set_xlim(-0.48, 2.58)
    ax1.set_ylim(0.0, 10.65)

    # 왼쪽 기둥: 정리 C 하계 d_T(M - 3L)
    # 오른쪽 기둥: 정리 A + B 상계 d_T(M + L) + 2 d_T I_0 - n(m * rem)
    m_height = 6.75
    ax1.bar([0.38], [m_height - 0.85], width=0.62, color=LIGHT_TEAL, edgecolor=TEAL, lw=1.5, zorder=3)
    ax1.bar([0.38], [0.85], bottom=[m_height - 0.85], width=0.62, facecolor="none", edgecolor=SLATE, lw=1.2, ls="--", zorder=4)

    ax1.bar([1.62], [m_height], width=0.62, color=LIGHT_BLUE, edgecolor=BLUE, lw=1.5, zorder=3)
    ax1.bar([1.62], [1.22], bottom=[m_height], width=0.62, color=LIGHT_AMBER, edgecolor=AMBER, lw=1.4, zorder=4)

    # 기준선 d_T M 표시
    ax1.axhline(m_height, color=CORAL, lw=2.0, ls="--", zorder=5)
    ax1.text(2.50, m_height + 0.15, "거대 기준선 $d_T \\mathcal{M}$", fontsize=8.6, color=DARK_RED, ha="right", weight="bold", zorder=7)

    # 몸통 상쇄 표시 배지
    ax1.text(
        1.0,
        3.25,
        "거대 주 높이항 $d_T \\mathcal{M} \\geq d_T x^4 f a$\n"
        "양변에서 계수 $1:1$ 로\n"
        "완전 상쇄 (Identical Cancellation)",
        fontsize=8.5,
        color=NAVY,
        ha="center",
        va="center",
        weight="bold",
        bbox=dict(boxstyle="round,pad=0.3", fc="white", ec=NAVY, lw=1.1),
        zorder=7,
    )

    ax1.text(0.38, m_height - 0.43, "$-3 d_T \\mathcal{L}$", fontsize=8.1, color=SLATE, ha="center", va="center", weight="bold", zorder=7)
    ax1.text(1.62, m_height + 0.61, "$+d_T \\mathcal{L} + 2 d_T I_0$\n$- n(m\\cdot\\mathrm{rem})$", fontsize=7.65, color=DARK_AMBER, ha="center", va="center", weight="bold", zorder=7)

    # 꼭대기 부등식 결론 박스
    top_box = FancyBboxPatch((-0.24, 8.48), 2.58, 1.72, boxstyle="round,pad=0.15", facecolor=LIGHT_CORAL, edgecolor=CORAL, lw=1.35, zorder=6)
    ax1.add_patch(top_box)
    ax1.text(
        1.05,
        9.34,
        "살아남은 오차 비교 ($n \\geq (1 - 4/b^2)d_T \\geq \\frac{1}{2}d_T > 0$):\n"
        "$n(m\\cdot\\mathrm{rem}) \\leq d_T(4\\mathcal{L} + 2I_0) \\leq 2n(4\\mathcal{L} + 2I_0) \\leq n(f\\,a\\,\\log^5 b)$\n"
        "$\\Longrightarrow$  주 부등식 $(*)$:   $m \\cdot \\mathrm{rem} \\leq f\\,a\\,\\log^5 b$",
        fontsize=8.1,
        color=DARK,
        ha="center",
        va="center",
        linespacing=1.4,
        zorder=7,
    )

    ax1.set_xticks([0.38, 1.62])
    ax1.set_xticklabels(
        ["정리 C (하계 장벽)\n$d_T(\\mathcal{M} - 3\\mathcal{L})$", "정리 A + 정리 B (상계)\n$c + 2\\delta \\leq d_T(\\mathcal{M}+\\mathcal{L}) + 2d_T I_0 - n\\,m\\,\\mathrm{rem}$"],
        fontsize=8.05,
        weight="bold",
    )
    ax1.set_yticks([])
    ax1.set_ylabel("전체 공간 $V_Y$ 의 누적 로그 높이", fontsize=9.6, color=DARK)
    ax1.set_title("(a) 거대 높이항 $d_T \\mathcal{M}$ 상쇄와 주 부등식 $(*)$ 도출 (정리 4.2)", fontsize=10.5, color=DARK, pad=8, weight="bold")
    ax1.grid(True, axis="y", color=GRID_COL, lw=0.6, zorder=0)

    # (b) 명제 4.1(2) -> 정리 4.3 -> 정리 1.1 & 1.2 최종 완결 4단계 파이프라인
    ax2.set_xlim(0.0, 10.2)
    ax2.set_ylim(0.0, 8.4)
    ax2.axis("off")

    steps_data = [
        (
            6.55,
            LIGHT_BLUE,
            BLUE,
            "① 총 나머지 분해 (명제 4.1(2)) & 주 부등식 $(*)$ 대입",
            "$|\\Phi_b|(R_{q_0}(x) - R_{q_0}(x_1)) + |\\Phi_a|R_1(x_1) = \\frac{\\mathrm{rem}}{a} \\leq \\frac{f\\log^5 b}{m}$",
        ),
        (
            4.55,
            LIGHT_TEAL,
            TEAL,
            "② 초지수 보조 척도 $x_1$ 오차 소거 (정리 2.5, $B \\geq 24/\\delta$) & $m \\geq \\sqrt{x}$",
            "$|R_{q_0}(x_1)|, |R_1(x_1)| \\leq x^{-2} \\;\\Rightarrow\\; R_{q_0}(x) \\leq \\frac{\\varphi(q_0)\\log^6 b}{\\sqrt{x}} + O(x^{-2+\\delta}) \\leq C x^{-1/2+6\\delta}$",
        ),
        (
            2.55,
            LIGHT_AMBER,
            AMBER,
            "③ 연속 실수 변수 보간 (명제 2.4(1) 립시츠 상계 $\\lfloor y \\rfloor \\to y$)",
            "정리 4.3 확립: 충분히 큰 모든 실수 $y$ 에 대하여  $R_{q_0}(y) \\leq y^{-1/2 + \\varepsilon}$",
        ),
        (
            0.45,
            LIGHT_CORAL,
            CORAL,
            "④ 단측 무영점 판정법 (정리 2.3, $q_0=18480q$) + 거울 반사 (명제 1.3)",
            "$\\mathrm{Re}(\\rho)>\\frac{1}{2}$ 에서 $L(\\rho,\\chi)\\neq 0$  $\\Longrightarrow$  일반화 리만 가설(정리 1.1) · 리만 가설(정리 1.2) 완결",
        ),
    ]

    for idx, (y_b, fc, ec, title_s, body_s) in enumerate(steps_data):
        bx = FancyBboxPatch((0.25, y_b), 9.7, 1.48, boxstyle="round,pad=0.14", facecolor=fc, edgecolor=ec, lw=1.4)
        ax2.add_patch(bx)
        ax2.text(5.1, y_b + 1.08, title_s, fontsize=8.55, color=DARK, ha="center", va="center", weight="bold")
        ax2.text(5.1, y_b + 0.44, body_s, fontsize=8.05, color=NAVY if idx < 3 else DARK_RED, ha="center", va="center", weight="bold" if idx >= 2 else "normal")
        if idx < 3:
            ax2.annotate("", xy=(5.1, steps_data[idx + 1][0] + 1.54), xytext=(5.1, y_b - 0.04),
                         arrowprops=dict(arrowstyle="-|>", color=SLATE, lw=1.8, mutation_scale=13))

    ax2.set_title("(b) 주 부등식 $(*)$ 에서 일반화 리만 가설 완결까지의 4단계 피날레", fontsize=10.5, color=DARK, pad=8, weight="bold")

    fig.tight_layout(pad=1.4)
    fig.savefig(OUT_DIR / "04_master_cancellation_and_closure.png", dpi=220)
    plt.close(fig)


def main() -> None:
    make_ch1_fig()
    make_ch2_fig1()
    make_ch2_fig2()
    make_ch3_fig1()
    make_ch3_fig2()
    make_ch4_fig1()
    make_ch4_fig2()
    print(f"렌더링 완료: {OUT_DIR}")


if __name__ == "__main__":
    main()
