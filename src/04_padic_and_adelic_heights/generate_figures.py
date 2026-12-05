# /// script
# requires-python = ">=3.11"
# dependencies = [
#     "matplotlib>=3.8",
#     "numpy>=1.26",
# ]
# ///
"""textbook/04_padic_and_adelic_heights 단원용 시각 자료(총 3종) 생성 스크립트."""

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
from matplotlib.patches import FancyBboxPatch, Rectangle  # noqa: E402

OUT_DIR = IMG_ROOT / "04_padic_and_adelic_heights"
OUT_DIR.mkdir(parents=True, exist_ok=True)


def draw_box(
    ax,
    x: float,
    y: float,
    w: float,
    h: float,
    text: str,
    facecolor: str = LIGHT_BLUE,
    edgecolor: str = BLUE,
    fontsize: float = 9.6,
    textcolor: str = DARK,
    lw: float = 1.5,
) -> None:
    """둥근 모서리 설명 상자와 중앙 정렬 텍스트를 그린다."""
    box = FancyBboxPatch(
        (x, y),
        w,
        h,
        boxstyle="round,pad=0.018,rounding_size=0.025",
        facecolor=facecolor,
        edgecolor=edgecolor,
        linewidth=lw,
    )
    ax.add_patch(box)
    ax.text(
        x + w / 2,
        y + h / 2,
        text,
        ha="center",
        va="center",
        fontsize=fontsize,
        color=textcolor,
        linespacing=1.72,
    )


def draw_arrow(
    ax,
    x1: float,
    y1: float,
    x2: float,
    y2: float,
    color: str = SLATE,
    lw: float = 1.7,
) -> None:
    """두 상자 사이를 잇는 화살표를 그린다."""
    ax.annotate(
        "",
        xy=(x2, y2),
        xytext=(x1, y1),
        arrowprops=dict(
            arrowstyle="-|>,head_length=0.55,head_width=0.32",
            color=color,
            lw=lw,
        ),
    )


def make_fig1() -> None:
    """01_padic_ultrametric_and_legendre.png 렌더링."""
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(13.6, 5.8), dpi=220)
    style_axes(ax1)

    # (a) Legendre factorial valuation v_2(12!) = 6 + 3 + 1 = 10
    ns = list(range(1, 13))
    layer_colors = [BLUE, TEAL, AMBER]
    layer_labels = [
        r"$k=1$ 층 ($2^1$의 배수): $\lfloor 12/2 \rfloor = 6$개",
        r"$k=2$ 층 ($2^2$의 배수): $\lfloor 12/4 \rfloor = 3$개",
        r"$k=3$ 층 ($2^3$의 배수): $\lfloor 12/8 \rfloor = 1$개",
    ]

    for k_idx, k in enumerate([1, 2, 3]):
        xs_layer = []
        bottoms = []
        heights = []
        for n in ns:
            if n % (2**k) == 0:
                xs_layer.append(n)
                bottoms.append(k - 1)
                heights.append(1.0)
        ax1.bar(
            xs_layer,
            heights,
            bottom=bottoms,
            width=0.66,
            color=layer_colors[k_idx],
            edgecolor=DARK,
            linewidth=1.0,
            label=layer_labels[k_idx],
            zorder=3,
        )

    for n in ns:
        v = 0
        tmp = n
        while tmp % 2 == 0:
            v += 1
            tmp //= 2
        if v > 0:
            ax1.text(
                n,
                v + 0.08,
                rf"$v_2={v}$",
                ha="center",
                va="bottom",
                fontsize=8.6,
                color=DARK,
            )

    ax1.set_xlim(0.2, 12.8)
    ax1.set_ylim(0, 4.55)
    ax1.set_xticks(ns)
    ax1.set_yticks([0, 1, 2, 3, 4])
    ax1.set_xlabel(r"자연수 $n$ ($1 \leq n \leq 12$)", fontsize=10.5, color=DARK)
    ax1.set_ylabel(r"$2$-진 부치 $v_2(n)$ 층 높이", fontsize=10.5, color=DARK)
    ax1.set_title(
        r"(a) 르장드르 공식 $v_2(12!) = 6 + 3 + 1 = 10$ 과 초거리 부등식",
        fontsize=11.5,
        fontweight="bold",
        color=DARK,
        pad=11,
    )
    ax1.grid(axis="y", linestyle="--", alpha=0.45, zorder=0)
    ax1.legend(loc="upper left", fontsize=8.7, framealpha=0.95, edgecolor="#CBD5E1")

    note_a = (
        "초거리 삼각부등식과 행렬식 상계:\n"
        r"$\|\sum_{k=1}^N x_k\|_\iota \leq \max_k \|x_k\|_\iota$ (항 개수 $N$ 미증폭)"
        + "\n"
        + r"$\Longrightarrow\; A \in M_n(\mathcal{O}_\iota)$ 이면 $\|\det A\|_\iota \leq 1$"
    )
    ax1.text(
        0.97,
        0.96,
        note_a,
        transform=ax1.transAxes,
        ha="right",
        va="top",
        fontsize=8.6,
        color=DARK,
        linespacing=1.75,
        bbox=dict(
            boxstyle="round,pad=0.4",
            facecolor=LIGHT_AMBER,
            edgecolor=AMBER,
            lw=1.1,
        ),
    )

    # (b) Algebraic norm projection & Product Formula
    ax2.axis("off")
    ax2.set_xlim(0, 1)
    ax2.set_ylim(-0.025, 1)
    ax2.set_title(
        "(b) 대수적 승수의 체 노름 투영과 유리수 로그 곱 공식",
        fontsize=11.5,
        fontweight="bold",
        color=DARK,
        pad=11,
    )

    draw_box(
        ax2,
        0.08,
        0.77,
        0.84,
        0.16,
        r"공통 복소 승수 $\eta \in \mathbb{C}^\times$ 의 대수성 판정 (정리 1.5(1))"
        + "\n"
        + r"모든 $\iota | 2$ 에서 $\|\eta\|_\iota \leq C \;\Longrightarrow\; \eta \in \overline{\mathbb{Q}}^\times$,  "
        + r"$F := \mathbb{Q}(\eta)$ ($n = [F:\mathbb{Q}] \geq 1$)",
        facecolor=LIGHT_BLUE,
        edgecolor=BLUE,
        fontsize=9.3,
    )

    draw_box(
        ax2,
        0.03,
        0.45,
        0.44,
        0.21,
        "아르키메데스 자리 ($n$개 매장)\n"
        + r"$\sigma_1, \dots, \sigma_n \in \mathrm{Aut}(\mathbb{C})$"
        + "\n"
        + r"$|\sigma_j(\eta)| \leq e^{r_0} \;\Rightarrow\; \log|q| \leq n r_0$",
        facecolor=LIGHT_CORAL,
        edgecolor=CORAL,
        fontsize=9.0,
    )

    draw_box(
        ax2,
        0.53,
        0.45,
        0.44,
        0.21,
        r"비-아르키메데스 자리 (소수 $\ell$마다 $n$개)"
        + "\n"
        + r"$\iota_1, \dots, \iota_n | \ell$"
        + "\n"
        + r"$\|\eta\|_{\iota_j} \leq \ell^{h(\ell)} \;\Rightarrow\; \log|q|_\ell \leq n h(\ell)\log\ell$",
        facecolor=LIGHT_TEAL,
        edgecolor=TEAL,
        fontsize=9.0,
    )

    draw_box(
        ax2,
        0.08,
        0.18,
        0.84,
        0.18,
        r"유리수 체 노름 투영:  $q := N_{F/\mathbb{Q}}(\eta) = \prod_{j=1}^n \sigma_j(\eta) \in \mathbb{Q}^\times$"
        + "\n\n"
        + r"유리수 로그 곱 공식 (정리 1.4):  $\log|q| + \sum_{\ell < M} \log|q|_\ell = 0$",
        facecolor=LIGHT_AMBER,
        edgecolor=AMBER,
        fontsize=9.1,
    )

    draw_box(
        ax2,
        0.14,
        0.01,
        0.72,
        0.12,
        r"결론 (명제 3.3(1)):  $0 \leq n\left(r_0 + \sum_{\ell < M} h(\ell)\log\ell\right) \leq n c \;\Longrightarrow\; c \geq 0$",
        facecolor=LIGHT_GRAY,
        edgecolor=NAVY,
        fontsize=9.3,
    )

    draw_arrow(ax2, 0.32, 0.77, 0.25, 0.66, BLUE)
    draw_arrow(ax2, 0.68, 0.77, 0.75, 0.66, BLUE)
    draw_arrow(ax2, 0.25, 0.45, 0.35, 0.36, CORAL)
    draw_arrow(ax2, 0.75, 0.45, 0.65, 0.36, TEAL)
    draw_arrow(ax2, 0.50, 0.18, 0.50, 0.13, NAVY)

    fig.tight_layout(pad=1.4)
    fig.savefig(OUT_DIR / "01_padic_ultrametric_and_legendre.png")
    plt.close(fig)


def make_fig2() -> None:
    """02_colength_and_smith_pivot.png 렌더링."""
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(13.6, 5.8), dpi=220)
    style_axes(ax1)

    # (a) Lattice submodules P \subseteq N \subseteq M and transitivity
    gx, gy = np.meshgrid(range(0, 9), range(0, 7))
    ax1.scatter(
        gx.ravel(),
        gy.ravel(),
        s=24,
        color=GRAY,
        alpha=0.75,
        label=r"전체 가군 $M = \mathbb{Z}^2$",
        zorder=2,
    )

    nx, ny = np.meshgrid(range(0, 9, 2), range(0, 7, 3))
    ax1.scatter(
        nx.ravel(),
        ny.ravel(),
        s=70,
        color=BLUE,
        marker="o",
        label=r"중간 부분가군 $N = 2\mathbb{Z} \oplus 3\mathbb{Z}$ ($\det m = 6 | z$)",
        zorder=4,
    )

    px, py = np.meshgrid(range(0, 9, 4), range(0, 7, 3))
    ax1.scatter(
        px.ravel(),
        py.ravel(),
        s=115,
        color=TEAL,
        marker="D",
        edgecolor=DARK,
        linewidth=0.9,
        label=r"안쪽 부분가군 $P = 4\mathbb{Z} \oplus 3\mathbb{Z}$ ($\det m' = 2 | a$)",
        zorder=5,
    )

    rect_n = Rectangle(
        (0, 0),
        2,
        3,
        facecolor=BLUE,
        alpha=0.13,
        edgecolor=BLUE,
        lw=1.6,
        linestyle="--",
        zorder=1,
    )
    rect_p = Rectangle(
        (0, 0),
        4,
        3,
        facecolor=TEAL,
        alpha=0.09,
        edgecolor=TEAL,
        lw=1.6,
        linestyle="-.",
        zorder=1,
    )
    ax1.add_patch(rect_p)
    ax1.add_patch(rect_n)

    ax1.annotate(
        r"1단계: $\psi = m\phi \in N$" + "\n" + r"($\det m = 6 | z$)",
        xy=(2, 3),
        xytext=(0.45, 4.30),
        fontsize=8.9,
        color=NAVY,
        bbox=dict(boxstyle="round,pad=0.3", facecolor=LIGHT_BLUE, edgecolor=BLUE),
        arrowprops=dict(arrowstyle="->", color=BLUE, lw=1.4),
    )
    ax1.annotate(
        r"2단계 합성: $m'\psi = (m'm)\phi \in P$" + "\n" + r"($\det(m'm) = 12 | za$)",
        xy=(4, 3),
        xytext=(4.35, 4.30),
        fontsize=8.9,
        color="#0F766E",
        bbox=dict(boxstyle="round,pad=0.3", facecolor=LIGHT_TEAL, edgecolor=TEAL),
        arrowprops=dict(arrowstyle="->", color=TEAL, lw=1.4),
    )

    ax1.set_xlim(-0.5, 8.6)
    ax1.set_ylim(-0.5, 6.6)
    ax1.set_xticks(range(0, 9))
    ax1.set_yticks(range(0, 7))
    ax1.set_xlabel("첫째 좌표", fontsize=10.5, color=DARK)
    ax1.set_ylabel("둘째 좌표", fontsize=10.5, color=DARK)
    ax1.set_title(
        r"(a) 가군 사슬 $P \subseteq N \subseteq M$ 과 공길이 추이성 ($\det(m'm) | za$)",
        fontsize=11.3,
        fontweight="bold",
        color=DARK,
        pad=11,
    )
    ax1.grid(True, linestyle=":", alpha=0.45, zorder=0)
    ax1.legend(loc="upper right", fontsize=8.4, framealpha=0.95, edgecolor="#CBD5E1")

    # (b) Valuation ring pivot column replacement & Smith Normal Form
    ax2.axis("off")
    ax2.set_xlim(0, 1)
    ax2.set_ylim(0, 1)
    ax2.set_title(
        "(b) 부치 정역의 피벗 열 교체와 DVR 스미스 표준형",
        fontsize=11.3,
        fontweight="bold",
        color=DARK,
        pad=11,
    )

    draw_box(
        ax2,
        0.05,
        0.72,
        0.90,
        0.20,
        r"1. 부치 정역 $O$ (예: $\mathcal{O}_\iota$) 위의 주 아이디얼 전순서"
        + "\n"
        + r"$\phi_1, \dots, \phi_n \in M$ 중 최대 주 아이디얼 $(f(\phi_p))$ 선택 "
        + r"$\Longrightarrow\; f(\phi_i) = c_i f(\phi_p)$ ($c_i \in O$)",
        facecolor=LIGHT_BLUE,
        edgecolor=BLUE,
        fontsize=9.1,
    )

    draw_box(
        ax2,
        0.05,
        0.39,
        0.90,
        0.24,
        r"2. $I_n$ 의 $p$번째 열만 교체한 소거 행렬 $m$ 구성 (명제 3.2(3) 전반부)"
        + "\n"
        + r"행 $p$: $a\phi_p \Rightarrow f(a\phi_p) \in aO$   |   "
        + r"행 $i \neq p$: $\phi_i - c_i\phi_p \Rightarrow f(\phi_i - c_i\phi_p) = 0 \in aO$"
        + "\n"
        + r"여인수 전개로 $\det m = a$ 이므로 $M \cap f^{-1}(aO)$ 는 $M$ 에서 $a$ 를 나누는 공길이를 가짐",
        facecolor=LIGHT_AMBER,
        edgecolor=AMBER,
        fontsize=8.9,
    )

    draw_box(
        ax2,
        0.05,
        0.04,
        0.90,
        0.27,
        "3. 이산부치환(DVR) 위 스미스 표준형과 가군 길이 상계 (명제 3.2(3) 후반부)\n"
        + r"$m = Q\,\mathrm{diag}(a_1, \dots, a_n)\,P$ ($P, Q \in GL_n(O)$),  $\psi := P\phi$,  $a_j\psi_j \in M \cap N$"
        + "\n\n"
        + r"전사 사상 $\bigoplus_{j=1}^n O/(a_j) \to M/(M \cap N) \;\Longrightarrow\; "
        + r"\ell_O(M/(M \cap N)) \leq \sum_{j=1}^n v(a_j) = v(\det m) \leq v(z)$",
        facecolor=LIGHT_TEAL,
        edgecolor=TEAL,
        fontsize=8.8,
    )

    draw_arrow(ax2, 0.50, 0.72, 0.50, 0.63, SLATE)
    draw_arrow(ax2, 0.50, 0.39, 0.50, 0.31, SLATE)

    fig.tight_layout(pad=1.4)
    fig.savefig(OUT_DIR / "02_colength_and_smith_pivot.png")
    plt.close(fig)


def make_fig3() -> None:
    """03_adelic_height_and_twisted_lattice.png 렌더링."""
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(13.6, 5.9), dpi=220)
    style_axes(ax1)

    # (a) Adelic height multiplier exchange (\alpha = 1/5 vs \alpha = 5)
    categories = [
        "분모 있는 수\n" + r"$\alpha = 1/5$" + "\n" + r"($\eta = 1$)",
        "분모 제거 환전\n" + r"$\alpha = 1/5$" + "\n" + r"($\eta = 5$)",
        "가분성 이득 환전\n" + r"$\alpha = 5$" + "\n" + r"($\eta = 1/5$)",
    ]
    x = np.arange(len(categories))
    w = 0.25
    log5 = math.log(5.0)

    r0_vals = [0.0, log5, -log5]
    h_vals = [log5, 0.0, 0.0]
    tot_vals = [log5, log5, -log5]

    b1 = ax1.bar(
        x - w,
        r0_vals,
        width=w,
        color=BLUE,
        edgecolor=DARK,
        linewidth=0.9,
        label=r"승수 아르키메데스 지수 $r_0$",
    )
    b2 = ax1.bar(
        x,
        h_vals,
        width=w,
        color=AMBER,
        edgecolor=DARK,
        linewidth=0.9,
        label=r"비-아르키메데스 잉여 합 $\sum h(\ell)\log\ell \geq 0$",
    )
    b3 = ax1.bar(
        x + w,
        tot_vals,
        width=w,
        color=TEAL,
        edgecolor=DARK,
        linewidth=0.9,
        label=r"아델 높이 상계 $H = r_0 + \sum h(\ell)\log\ell$",
    )

    ax1.axhline(0, color=DARK, linewidth=1.1)
    for bars in [b1, b2, b3]:
        for bar in bars:
            val = bar.get_height()
            offset = 0.07 if val >= 0 else -0.10
            ax1.text(
                bar.get_x() + bar.get_width() / 2,
                val + offset,
                f"{val:+.2f}",
                ha="center",
                va="bottom" if val >= 0 else "top",
                fontsize=8.5,
                fontweight="bold",
                color=DARK,
            )

    ax1.set_xticks(x)
    ax1.set_xticklabels(categories, fontsize=9.2, color=DARK)
    ax1.set_ylim(-2.35, 2.40)
    ax1.set_ylabel("로그 비용 / 이득 크기", fontsize=10.5, color=DARK)
    ax1.set_title(
        r"(a) 아델 높이 $\mathrm{ht}(\alpha) \leq H$ 와 음수 높이의 원리 ($\log 5 \approx 1.61$)",
        fontsize=11.3,
        fontweight="bold",
        color=DARK,
        pad=11,
    )
    ax1.grid(axis="y", linestyle="--", alpha=0.45)
    ax1.legend(loc="upper right", fontsize=8.4, framealpha=0.95, edgecolor="#CBD5E1")

    ax1.text(
        0.03,
        0.04,
        r"핵심: $h(\ell) \geq 0$ 이지만 공통 승수 $\eta = 1/5$ 를 곱하면"
        + "\n"
        + r"$\|\eta\cdot 5\|_\iota = 1$ ($h \equiv 0$) 이면서 $r_0 = -\log 5 < 0$ 이 되어 음수 높이가 기록됨",
        transform=ax1.transAxes,
        ha="left",
        va="bottom",
        fontsize=8.5,
        color=DARK,
        bbox=dict(
            boxstyle="round,pad=0.35",
            facecolor=LIGHT_TEAL,
            edgecolor=TEAL,
            lw=1.0,
        ),
    )

    # (b) 3-step architecture of Theorem 3.4
    ax2.axis("off")
    ax2.set_xlim(0, 1)
    ax2.set_ylim(0, 1)
    ax2.set_title(
        "(b) 비틀린 격자 곱 공식(정리 3.4)의 3단계 증명 구조",
        fontsize=11.3,
        fontweight="bold",
        color=DARK,
        pad=11,
    )

    draw_box(
        ax2,
        0.04,
        0.72,
        0.92,
        0.20,
        "Step 1. 그람 행렬식 인수분해와 자리별 항등식 ($w = (y, z)$ 완비 기저)\n"
        + r"$\mathrm{Gram}(\xi) = Z(\xi)\det(\langle w_i, w_k \rangle_V) \;\Longrightarrow\; "
        + r"\mathrm{Gram}(1) = \left(|\gamma(\xi_\iota)|^{2n'}\mathrm{Gram}(\xi_\iota)\right)"
        + r"\cdot |\gamma(\xi_\iota)|^{-2n'} \cdot \frac{Z(1)}{Z(\xi_\iota)}$",
        facecolor=LIGHT_BLUE,
        edgecolor=BLUE,
        fontsize=8.9,
    )

    draw_box(
        ax2,
        0.04,
        0.41,
        0.44,
        0.22,
        "Step 2. 비-아르키메데스 적분성 평가\n"
        + r"자리 쌍 $(\bar{\iota}, \iota)$ 에 $v', v$ 적용:"
        + "\n"
        + r"$\|\det v'\|_{\bar{\iota}}\|\mathrm{Gram}(\xi_\iota)\|_\iota\|\det v\|_\iota \leq 1$"
        + "\n"
        + r"$\Rightarrow \mathrm{ht}(\mathrm{Gram}(1)) \leq 2\delta + n'b_{\mathrm{denom}} + b_{\mathrm{vol}}$",
        facecolor=LIGHT_TEAL,
        edgecolor=TEAL,
        fontsize=8.6,
    )

    draw_box(
        ax2,
        0.52,
        0.41,
        0.44,
        0.22,
        "Step 3 전반. 아르키메데스 공부피 상계\n"
        + r"아다마르·피셔 부등식 (명제 3.3(2)):"
        + "\n"
        + r"$\mathrm{cov}(y, z) \leq c + n'b_{\mathrm{short}}$"
        + "\n"
        + r"$\Rightarrow |\sigma(\mathrm{Gram}(1))| \leq \exp(c + n'b_{\mathrm{short}})$",
        facecolor=LIGHT_CORAL,
        edgecolor=CORAL,
        fontsize=8.6,
    )

    draw_box(
        ax2,
        0.04,
        0.08,
        0.92,
        0.22,
        r"Step 3 후반. 단일 고정 상수 $\mathrm{Gram}(1) \neq 0$ 에 명제 3.3(1)(ii) ($-\mathrm{ht}(z) \leq c'$) 적용"
        + "\n"
        + r"$-(2\delta + n'b_{\mathrm{denom}} + b_{\mathrm{vol}}) \leq c + n'b_{\mathrm{short}}$"
        + "\n"
        + r"$\Longrightarrow\; 0 \leq c + 2\delta + n'(b_{\mathrm{short}} + b_{\mathrm{denom}}) + b_{\mathrm{vol}}$",
        facecolor=LIGHT_AMBER,
        edgecolor=AMBER,
        fontsize=9.1,
    )

    draw_arrow(ax2, 0.30, 0.72, 0.26, 0.63, BLUE)
    draw_arrow(ax2, 0.70, 0.72, 0.74, 0.63, BLUE)
    draw_arrow(ax2, 0.26, 0.41, 0.35, 0.30, TEAL)
    draw_arrow(ax2, 0.74, 0.41, 0.65, 0.30, CORAL)

    fig.tight_layout(pad=1.4)
    fig.savefig(OUT_DIR / "03_adelic_height_and_twisted_lattice.png")
    plt.close(fig)


if __name__ == "__main__":
    make_fig1()
    make_fig2()
    make_fig3()
    print(f"Rendered 3 figures in {OUT_DIR}")
