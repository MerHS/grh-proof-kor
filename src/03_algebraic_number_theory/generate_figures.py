# /// script
# requires-python = ">=3.11"
# dependencies = [
#     "matplotlib>=3.8",
#     "numpy>=1.26",
# ]
# ///
"""textbook/03_algebraic_number_theory 단원용 시각 자료(총 4종) 생성 스크립트."""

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
from matplotlib.patches import Circle, FancyBboxPatch, Polygon, Rectangle  # noqa: E402

OUT_DIR = IMG_ROOT / "03_algebraic_number_theory"
OUT_DIR.mkdir(parents=True, exist_ok=True)

DARK_RED = "#B91C1C"
DARK_TEAL = "#0F766E"
DARK_AMBER = "#92400E"
SPINE_COL = "#CBD5E1"


def make_fig1() -> None:
    """01_gauss_sum_and_cm_places.png 렌더링."""
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(12.8, 5.8), dpi=220)
    style_axes(ax1)
    style_axes(ax2)

    # (a) 이차 가우스 합 G_7 = sum_{a=1}^6 (a/7) zeta_7^a = i sqrt(7)
    th = np.linspace(0, 2 * np.pi, 300)
    ax1.axhline(0.0, color=GRAY, lw=0.9, zorder=1)
    ax1.axvline(0.0, color=NAVY, lw=1.2, ls="-.", zorder=1)
    ax1.plot(np.cos(th), np.sin(th), color=GRAY, lw=1.3, ls="--", zorder=2, label=r"단위원 $|z| = 1$")

    chi7 = {1: 1, 2: 1, 3: -1, 4: 1, 5: -1, 6: -1}
    for a in range(1, 7):
        ang = 2.0 * np.pi * a / 7.0
        zx, zy = math.cos(ang), math.sin(ang)
        is_qr = chi7[a] == 1
        col = TEAL if is_qr else CORAL
        ax1.scatter([zx], [zy], s=60, color=col, edgecolor="white", linewidth=0.8, zorder=5)
        ax1.plot([0, zx], [0, zy], color=col, lw=1.1, alpha=0.45, zorder=3)
        lbl_r = 1.21
        sgn_str = "+" if is_qr else "-"
        ax1.text(
            lbl_r * zx,
            lbl_r * zy,
            rf"$\zeta_7^{{{a}}}\;({sgn_str}1)$",
            fontsize=8.3,
            color=DARK_TEAL if is_qr else DARK_RED,
            ha="center",
            va="center",
            fontweight="bold",
            bbox=dict(boxstyle="round,pad=0.12", fc="white", ec="none", alpha=0.85),
            zorder=6,
        )

    # 켤레 쌍 (4,3), (1,6), (2,5) 순서로 벡터를 이어 붙여 프레임 내부에서 허수축 적층 시각화
    order = [4, 3, 1, 6, 2, 5]
    pts = [(0.0, 0.0)]
    cx, cy = 0.0, 0.0
    for a in order:
        ang = 2.0 * np.pi * a / 7.0
        vx = chi7[a] * math.cos(ang)
        vy = chi7[a] * math.sin(ang)
        nx, ny = cx + vx, cy + vy
        col = TEAL if chi7[a] == 1 else CORAL
        ax1.annotate(
            "",
            xy=(nx, ny),
            xytext=(cx, cy),
            arrowprops=dict(arrowstyle="-|>", lw=1.9, color=col, mutation_scale=11),
            zorder=7,
        )
        cx, cy = nx, ny
        pts.append((cx, cy))

    sqrt7 = math.sqrt(7.0)
    ax1.scatter([0.0], [sqrt7], s=125, marker="*", color=NAVY, edgecolor="white", linewidth=0.7, zorder=9)
    ax1.annotate(
        r"$G_7 = \sum_{a=1}^{6}\left(\frac{a}{7}\right)\zeta_7^a = i\sqrt{7}$"
        + "\n"
        + r"$\Rightarrow \sqrt{-7} \in \mathbb{Q}(\zeta_7)$ ($K \subset \mathbb{Q}(\zeta_d)$)",
        xy=(0.04, sqrt7),
        xytext=(1.12, 2.32),
        fontsize=8.8,
        color=NAVY,
        ha="center",
        fontweight="bold",
        bbox=dict(boxstyle="round,pad=0.28", fc="#EFF6FF", ec=BLUE, lw=1.1, alpha=0.96),
        arrowprops=dict(arrowstyle="->", color=BLUE, lw=1.25),
        zorder=9,
    )
    ax1.annotate(
        r"켤레 쌍 $(a, 7-a)$ 결합 시"
        + "\n"
        + r"가로(실수부)는 상쇄되고"
        + "\n"
        + r"허수축 위로만 차곡차곡 적층",
        xy=(pts[5][0] - 0.02, pts[5][1]),
        xytext=(-1.16, 1.98),
        fontsize=8.4,
        color=DARK_TEAL,
        ha="center",
        bbox=dict(boxstyle="round,pad=0.26", fc=LIGHT_TEAL, ec=TEAL, lw=1.0, alpha=0.95),
        arrowprops=dict(arrowstyle="->", color=TEAL, lw=1.15),
        zorder=9,
    )

    ax1.set_xlim(-2.05, 2.15)
    ax1.set_ylim(-1.42, 3.05)
    ax1.set_aspect("equal")
    ax1.set_xlabel(r"실수부 $\mathrm{Re}(z)$", fontsize=10.5, color=SLATE)
    ax1.set_ylabel(r"허수부 $\mathrm{Im}(z)$", fontsize=10.5, color=SLATE)
    ax1.set_title(
        r"(a) 이차 가우스 합 $G_7 = i\sqrt{7}$ 의 벡터 합성과 $K \subset \mathbb{Q}(\zeta_d)$"
        + "\n"
        + r"(청록: 이차잉여 $+1$, 산호: 이차비잉여 $-1$ 반전 벡터)",
        fontsize=11.1,
        pad=10,
        color=DARK,
        fontweight="bold",
    )

    # (b) 원분 CM 체 다이아몬드와 무한 자리 Phi 의 유일 K-매장 선택
    ax2.set_xlim(0.0, 10.0)
    ax2.set_ylim(0.0, 10.0)
    ax2.axis("off")

    def draw_node(xc, yc, w, h, text, fc, ec, tc, fs=8.8, bold=True):
        box = FancyBboxPatch(
            (xc - w / 2.0, yc - h / 2.0),
            w,
            h,
            boxstyle="round,pad=0.14,rounding_size=0.22",
            facecolor=fc,
            edgecolor=ec,
            linewidth=1.35,
            zorder=4,
        )
        ax2.add_patch(box)
        ax2.text(
            xc,
            yc,
            text,
            ha="center",
            va="center",
            fontsize=fs,
            color=tc,
            fontweight="bold" if bold else "normal",
            zorder=5,
        )

    # 상단: 체 확장 다이아몬드
    draw_node(
        5.0,
        9.05,
        4.9,
        1.02,
        r"원분 CM 체 $E = K(\zeta_{q_1})$ ($[E:\mathbb{Q}] = 2f$)",
        "#EFF6FF",
        BLUE,
        NAVY,
        fs=9.0,
    )
    draw_node(
        2.15,
        7.05,
        3.5,
        0.96,
        r"허수 이차체 $K = \mathbb{Q}(\sqrt{-d})$" + "\n" + r"($[K:\mathbb{Q}] = 2$)",
        LIGHT_TEAL,
        TEAL,
        DARK_TEAL,
        fs=8.3,
    )
    draw_node(
        7.85,
        7.05,
        3.5,
        0.96,
        r"완전 실수 부분체 $E^+ = E^{\langle c \rangle}$" + "\n" + r"($[E^+:\mathbb{Q}] = f = \varphi(q_1)$)",
        LIGHT_AMBER,
        AMBER,
        DARK_AMBER,
        fs=8.3,
    )
    draw_node(5.0, 5.25, 2.3, 0.72, r"유리수체 $\mathbb{Q}$", LIGHT_GRAY, SLATE, DARK, fs=8.8)

    line_kw = dict(color=SLATE, lw=1.45, zorder=2)
    ax2.plot([5.0, 2.45], [5.63, 6.55], **line_kw)
    ax2.plot([5.0, 7.55], [5.63, 6.55], **line_kw)
    ax2.plot([2.45, 4.35], [7.55, 8.52], color=TEAL, lw=1.65, zorder=2)
    ax2.plot([7.55, 5.65], [7.55, 8.52], color=AMBER, lw=1.65, zorder=2)

    ax2.text(
        2.15,
        8.04,
        r"$\mathrm{Gal}(E/K) \cong (\mathbb{Z}/q_1\mathbb{Z})^\times$",
        fontsize=8.0,
        color=DARK_TEAL,
        ha="center",
        fontweight="bold",
        bbox=dict(boxstyle="round,pad=0.10", fc="white", ec="none", alpha=0.92),
        zorder=6,
    )
    ax2.text(
        7.75,
        8.04,
        r"순허수 $2$차 확장",
        fontsize=8.0,
        color=DARK_AMBER,
        ha="center",
        fontweight="bold",
        bbox=dict(boxstyle="round,pad=0.10", fc="white", ec="none", alpha=0.92),
        zorder=6,
    )

    # 하단: 무한 자리 v in Phi 의 켤레 쌍과 유일한 K-매장 선택
    ax2.plot([0.4, 9.6], [4.52, 4.52], color=SPINE_COL, lw=1.1, ls="--", zorder=1)
    ax2.text(
        5.0,
        4.16,
        r"$2f$개의 복소 매장 $\iota : E \hookrightarrow \mathbb{C}$ 의 켤레 쌍 분할 $\longrightarrow$ 무한 자리 집합 $\Phi$ ($|\Phi|=f$)",
        fontsize=8.4,
        color=DARK,
        ha="center",
        fontweight="bold",
    )

    place_xs = [1.85, 5.0, 8.15]
    place_titles = [r"자리 $v_1 \in \Phi$", r"자리 $v_2 \in \Phi$", r"$\cdots$ 자리 $v_f \in \Phi$"]
    for px, ptitle in zip(place_xs, place_titles):
        outer = FancyBboxPatch(
            (px - 1.32, 1.35),
            2.64,
            2.38,
            boxstyle="round,pad=0.10,rounding_size=0.18",
            facecolor="#F8FAFC",
            edgecolor=SPINE_COL,
            linewidth=1.2,
            zorder=2,
        )
        ax2.add_patch(outer)
        ax2.text(px, 3.48, ptitle, fontsize=8.3, color=NAVY, ha="center", fontweight="bold", zorder=5)
        draw_node(
            px,
            2.76,
            2.30,
            0.66,
            r"$\Phi_v$: $\sqrt{-d} \mapsto +i\sqrt{d}$ (채택)",
            LIGHT_TEAL,
            TEAL,
            DARK_TEAL,
            fs=7.8,
        )
        draw_node(
            px,
            1.82,
            2.30,
            0.64,
            r"$\bar{\Phi}_v$: $\sqrt{-d} \mapsto -i\sqrt{d}$ (배제)",
            "#F1F5F9",
            GRAY,
            SLATE,
            fs=7.7,
            bold=False,
        )

    draw_node(
        5.0,
        0.58,
        9.0,
        0.72,
        r"표준 동형: $\Phi \cong \mathrm{Gal}(E/K) \cong (\mathbb{Z}/q_1\mathbb{Z})^\times$   ($f = \varphi(q_0)T(s),\;\; \prod_{v\in\Phi}\Phi_v(y) = N_{E/K}(y)$)",
        "#EFF6FF",
        BLUE,
        NAVY,
        fs=8.4,
    )

    ax2.set_title(
        r"(b) 원분 CM 체 $E = K(\zeta_{q_1})$ 의 구조와 무한 자리 $\Phi$ 대응"
        + "\n"
        + r"(각 켤레 쌍 $\{\iota, \bar{\iota}\}$ 중 $K$-고정 매장 $\Phi_v$ 가 정확히 하나씩 선택됨)",
        fontsize=11.1,
        pad=10,
        color=DARK,
        fontweight="bold",
    )

    fig.tight_layout(pad=1.5)
    fig.savefig(OUT_DIR / "01_gauss_sum_and_cm_places.png", dpi=220)
    plt.close(fig)


def make_fig2() -> None:
    """02_prime_splitting_and_class_group.png 렌더링."""
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(12.8, 5.8), dpi=220)
    style_axes(ax1)
    style_axes(ax2)

    # (a) O_K = Z[(1 + sqrt(-7))/2] 격자와 소수 2(완전분해), 3(비활성), 7(분기) 의 기하학
    s7 = math.sqrt(7.0)
    wx, wy = 0.5, 0.5 * s7

    ax1.axhline(0.0, color=GRAY, lw=0.85, zorder=1)
    ax1.axvline(0.0, color=GRAY, lw=0.85, zorder=1)

    # 기본 평행사변형 음영
    fund_poly = Polygon(
        [(0.0, 0.0), (1.0, 0.0), (1.0 + wx, wy), (wx, wy)],
        closed=True,
        facecolor=LIGHT_BLUE,
        edgecolor=BLUE,
        lw=1.2,
        alpha=0.45,
        zorder=2,
    )
    ax1.add_patch(fund_poly)

    # 노름 원 |z|^2 = 2, 3, 7
    th = np.linspace(0, 2 * np.pi, 320)
    for norm_v, col, ls_v, lw_v in [
        (2.0, TEAL, "-", 1.9),
        (3.0, CORAL, "--", 1.8),
        (7.0, AMBER, "-.", 1.8),
    ]:
        r = math.sqrt(norm_v)
        ax1.plot(r * np.cos(th), r * np.sin(th), color=col, ls=ls_v, lw=lw_v, zorder=3)

    lat_x, lat_y = [], []
    for m in range(-4, 5):
        for n in range(-3, 4):
            px = m + n * wx
            py = n * wy
            if abs(px) <= 3.1 and abs(py) <= 3.1:
                lat_x.append(px)
                lat_y.append(py)
    ax1.scatter(lat_x, lat_y, s=28, color=SLATE, alpha=0.65, zorder=4)

    # 분해 소수 p = 2 위 격자점: omega, bar(omega), -omega, -bar(omega)
    split_pts = [(wx, wy), (wx, -wy), (-wx, wy), (-wx, -wy)]
    ax1.scatter([p[0] for p in split_pts], [p[1] for p in split_pts], s=80, color=TEAL, edgecolor="white", lw=0.8, zorder=7)
    # 분기 소수 p = 7 위 격자점: +-i sqrt(7)
    ram_pts = [(0.0, s7), (0.0, -s7)]
    ax1.scatter([p[0] for p in ram_pts], [p[1] for p in ram_pts], s=85, marker="D", color=AMBER, edgecolor="white", lw=0.8, zorder=7)

    ax1.annotate(
        r"완전분해 $p=2$ ($\chi_K(2)=+1$)"
        + "\n"
        + r"$2 = \omega\bar{\omega}$ (격자점 통과)",
        xy=(wx, wy),
        xytext=(1.78, 1.92),
        fontsize=8.4,
        color=DARK_TEAL,
        ha="center",
        fontweight="bold",
        bbox=dict(boxstyle="round,pad=0.24", fc="white", ec=TEAL, lw=1.05, alpha=0.96),
        arrowprops=dict(arrowstyle="->", color=TEAL, lw=1.2),
        zorder=8,
    )
    ax1.annotate(
        r"비활성 $p=3$ ($\chi_K(3)=-1$)"
        + "\n"
        + r"$|z|^2=3$ 위 격자점 없음",
        xy=(-math.sqrt(3.0) * 0.72, -math.sqrt(3.0) * 0.69),
        xytext=(-1.72, -2.35),
        fontsize=8.4,
        color=DARK_RED,
        ha="center",
        fontweight="bold",
        bbox=dict(boxstyle="round,pad=0.24", fc="white", ec=CORAL, lw=1.05, alpha=0.96),
        arrowprops=dict(arrowstyle="->", color=CORAL, lw=1.2),
        zorder=8,
    )
    ax1.annotate(
        r"분기 $p=d=7$ ($\chi_K(7)=0$)"
        + "\n"
        + r"$(7) = (\sqrt{-7})^2$ 중근 합체",
        xy=(0.0, s7),
        xytext=(-1.72, 2.38),
        fontsize=8.4,
        color=DARK_AMBER,
        ha="center",
        fontweight="bold",
        bbox=dict(boxstyle="round,pad=0.24", fc="#FFFBEB", ec=AMBER, lw=1.05, alpha=0.96),
        arrowprops=dict(arrowstyle="->", color=AMBER, lw=1.2),
        zorder=8,
    )

    ax1.set_xlim(-3.08, 3.08)
    ax1.set_ylim(-3.08, 3.08)
    ax1.set_aspect("equal")
    ax1.set_xlabel(r"실수부 $\mathrm{Re}(z)$", fontsize=10.5, color=SLATE)
    ax1.set_ylabel(r"허수부 $\mathrm{Im}(z)$", fontsize=10.5, color=SLATE)
    ax1.set_title(
        r"(a) 정수환 격자 $\mathcal{O}_K = \mathbb{Z}\left[\frac{1+\sqrt{-7}}{2}\right]$ 와 소수의 3가지 운명"
        + "\n"
        + r"(노름 원 $|z|^2 = p$ 와 격자점의 만남이 $\chi_K(p) \in \{+1, -1, 0\}$ 을 결정)",
        fontsize=11.1,
        pad=10,
        color=DARK,
        fontweight="bold",
    )

    # (b) 아이디얼 유군 Cl(O_K) 비둘기집 원리와 주레벨 M = p_i p_j = \bar{\pi}_M \pi_M 구성
    ax2.set_xlim(0.0, 10.0)
    ax2.set_ylim(0.0, 10.0)
    ax2.axis("off")

    def box2(x, y, w, h, text, fc, ec, tc, fs=8.6, bold=True):
        b = FancyBboxPatch(
            (x, y),
            w,
            h,
            boxstyle="round,pad=0.14,rounding_size=0.22",
            facecolor=fc,
            edgecolor=ec,
            linewidth=1.35,
            zorder=3,
        )
        ax2.add_patch(b)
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

    box2(
        0.7,
        8.45,
        8.6,
        1.05,
        r"$h_K + 1$개의 서로 다른 완전분해 소수 $p_0, p_1, \dots, p_{h_K} \equiv 1\ (\mathrm{mod}\ q_2^2)$"
        + "\n"
        + r"각 소수 아이디얼 분해: $(p_m) = I_m J_m$ ($J_m = \bar{I}_m \Rightarrow [J_m] = [I_m]^{-1}$)",
        "#EFF6FF",
        BLUE,
        NAVY,
        fs=8.6,
    )

    # 유군 방 3개 (예: h_K = 3, d = 23)
    ax2.text(
        5.0,
        7.82,
        r"유한 아이디얼 유군 $\mathrm{Cl}(\mathcal{O}_K)$ 의 $h_K$개 류 방 (예시: $d=23,\; h_K=3$ 에 비둘기 $4$마리 배치)",
        fontsize=8.3,
        color=SLATE,
        ha="center",
        fontweight="bold",
    )

    box2(
        0.55,
        5.25,
        2.65,
        2.05,
        r"항등원 방 $[1]$"
        + "\n"
        + r"(주 아이디얼 모임)"
        + "\n\n"
        + r"$\bullet\; [I_0]$",
        LIGHT_TEAL,
        TEAL,
        DARK_TEAL,
        fs=8.3,
    )
    box2(
        3.68,
        5.25,
        2.65,
        2.05,
        r"비주 류 방 $c$"
        + "\n"
        + r"(비둘기집 충돌 발생)"
        + "\n\n"
        + r"$\star\; [I_i] = [I_j]$ ($i \neq j$)",
        "#FEF2F2",
        CORAL,
        DARK_RED,
        fs=8.3,
    )
    box2(
        6.80,
        5.25,
        2.65,
        2.05,
        r"켤레 역원 방 $c^{-1}$"
        + "\n"
        + r"($[\bar{I}_j] = [J_j] = c^{-1}$)"
        + "\n\n"
        + r"$\bullet\; [I_k],\; [J_j]$",
        LIGHT_AMBER,
        AMBER,
        DARK_AMBER,
        fs=8.3,
    )

    box2(
        1.1,
        2.75,
        7.8,
        1.55,
        r"같은 방의 $I_i$ 와 켤레 역원 $J_j = \bar{I}_j$ 를 곱하면 유군 비주성이 정확히 상쇄:"
        + "\n"
        + r"$[I_i J_j] = [I_i][J_j] = c \cdot c^{-1} = [1] \;\Longrightarrow\; I_i J_j = (\bar{\pi}_M)$ 는 주 아이디얼",
        "#EFF6FF",
        BLUE,
        NAVY,
        fs=8.6,
    )

    box2(
        0.8,
        0.55,
        8.4,
        1.38,
        r"단일 원소 인수분해 완성 ($d > 64 \Rightarrow \mathcal{O}_K^\times = \{\pm 1\},\; |\bar{\pi}_M|^2 > 0$):"
        + "\n"
        + r"$M := p_i p_j = \bar{\pi}_M \pi_M \in [b^{20}, b^{22}] \qquad (\bar{\pi}_M \in \mathcal{O}_K)$",
        "#ECFDF5",
        TEAL,
        DARK_TEAL,
        fs=8.8,
    )

    arr = dict(arrowstyle="-|>", lw=1.65, mutation_scale=12, color=SLATE)
    ax2.annotate("", xy=(5.0, 7.38), xytext=(5.0, 8.38), arrowprops=arr)
    ax2.annotate("", xy=(4.4, 4.38), xytext=(5.0, 5.18), arrowprops=dict(arrowstyle="-|>", lw=1.7, mutation_scale=12, color=CORAL))
    ax2.annotate("", xy=(5.8, 4.38), xytext=(8.0, 5.18), arrowprops=dict(arrowstyle="-|>", lw=1.7, mutation_scale=12, color=AMBER))
    ax2.annotate("", xy=(5.0, 2.02), xytext=(5.0, 2.68), arrowprops=dict(arrowstyle="-|>", lw=1.9, mutation_scale=13, color=NAVY))

    ax2.set_title(
        r"(b) 유군 $\mathrm{Cl}(\mathcal{O}_K)$ 비둘기집 원리와 주레벨 원소 $\bar{\pi}_M$ 구성"
        + "\n"
        + r"(개별 소 아이디얼은 주 아이디얼이 아니어도 짝을 맞추면 단일 원소로 생성됨)",
        fontsize=11.1,
        pad=10,
        color=DARK,
        fontweight="bold",
    )

    fig.tight_layout(pad=1.5)
    fig.savefig(OUT_DIR / "02_prime_splitting_and_class_group.png", dpi=220)
    plt.close(fig)


def make_fig3() -> None:
    """02_different_and_root_discriminant.png 렌더링."""
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(12.8, 5.8), dpi=220)
    style_axes(ax1)
    style_axes(ax2)

    # (a) 단위원 위 원시 단위근들의 현 곱 |Phi'_n(zeta_n)| = prod_{w != zeta_n} |zeta_n - w|
    n_cyc = 12
    prim_ks = [k for k in range(n_cyc) if math.gcd(k, n_cyc) == 1]  # 1, 5, 7, 11
    th = np.linspace(0, 2 * np.pi, 300)
    ax1.axhline(0.0, color=GRAY, lw=0.85, zorder=1)
    ax1.axvline(0.0, color=GRAY, lw=0.85, zorder=1)
    ax1.plot(np.cos(th), np.sin(th), color=SLATE, lw=1.35, ls="--", zorder=2)

    for k in range(n_cyc):
        ang = 2.0 * np.pi * k / n_cyc
        if k not in prim_ks:
            ax1.scatter([math.cos(ang)], [math.sin(ang)], s=32, color=GRAY, alpha=0.55, zorder=3)

    w0_ang = 2.0 * np.pi * 1 / n_cyc
    w0x, w0y = math.cos(w0_ang), math.sin(w0_ang)

    for k in prim_ks:
        ang = 2.0 * np.pi * k / n_cyc
        wx, wy = math.cos(ang), math.sin(ang)
        if k != 1:
            ax1.plot([w0x, wx], [w0y, wy], color=TEAL, lw=2.1, zorder=5)
            mx, my = 0.5 * (w0x + wx), 0.5 * (w0y + wy)
            dist = math.hypot(w0x - wx, w0y - wy)
            ax1.text(
                mx + (0.14 if k == 11 else -0.10),
                my + (0.12 if k == 5 else -0.10),
                rf"$|\zeta_{{12}}-\zeta_{{12}}^{{{k}}}|={dist:.2f}$",
                fontsize=8.0,
                color=DARK_TEAL,
                ha="center",
                bbox=dict(boxstyle="round,pad=0.14", fc="white", ec=TEAL, lw=0.8, alpha=0.92),
                zorder=7,
            )
        ax1.scatter(
            [wx],
            [wy],
            s=95 if k == 1 else 72,
            color=CORAL if k == 1 else BLUE,
            edgecolor="white",
            lw=0.85,
            zorder=6,
        )
        ax1.text(
            1.21 * wx,
            1.21 * wy,
            rf"$\zeta_{{12}}^{{{k}}}$",
            fontsize=8.8,
            color=DARK_RED if k == 1 else NAVY,
            ha="center",
            va="center",
            fontweight="bold",
        )

    ax1.text(
        0.0,
        -1.50,
        r"$|\Phi'_{12}(\zeta_{12})| = \prod_{w \in \mu_{12}^* \setminus \{\zeta_{12}\}}|\zeta_{12} - w| = 1.00 \times 2.00 \times \sqrt{3} = 2\sqrt{3}$"
        + "\n"
        + r"거듭제곱 치환: $\Phi_{q_1}(X) = \Phi_{q_0}(X^{T(s)}) \;\Rightarrow\; |\Phi'_{q_1}(w)| = T(s)|\Phi'_{q_0}(w^{T(s)})|$",
        fontsize=8.4,
        color=NAVY,
        ha="center",
        bbox=dict(boxstyle="round,pad=0.26", fc="#EFF6FF", ec=BLUE, lw=1.0),
        zorder=8,
    )

    ax1.set_xlim(-1.68, 1.68)
    ax1.set_ylim(-1.82, 1.48)
    ax1.set_aspect("equal")
    ax1.set_xticks([])
    ax1.set_yticks([])
    ax1.set_title(
        r"(a) 상이 아이디얼 생성원 $|\Phi'_n(\zeta_n)|$ 의 현 길이 곱 기하학"
        + "\n"
        + r"($n=12$ 예시: 원시 단위근들 사이의 거리 곱이 판별식을 결정)",
        fontsize=11.1,
        pad=10,
        color=DARK,
        fontweight="bold",
    )

    # (b) q_0 = 120, T(s) 증가 시 모든 자리 tau in Phi 에서 log|tau(delta_E)| 와 log(rd_E) 의 균등 일치
    q0_sim = 120  # 2, 3 | 120
    d_sim = 23    # d = 23 equiv 7 (mod 8)
    prim_q0 = [k for k in range(q0_sim) if math.gcd(k, q0_sim) == 1]
    pts_q0 = [np.exp(2j * np.pi * k / q0_sim) for k in prim_q0]
    log_phi_prime_q0 = []
    for i, z0 in enumerate(pts_q0):
        prod_log = sum(math.log(abs(z0 - z1)) for j, z1 in enumerate(pts_q0) if i != j)
        log_phi_prime_q0.append(prod_log)
    log_phi_prime_q0 = np.array(log_phi_prime_q0)

    T_sim = 36  # 2^2 * 3^2, 모든 소인수 2, 3 이 q0_sim = 120 을 나눔
    # q_1 = q0_sim * T_sim = 4320. 각 w_0 in mu_{q_0}^* 위로 정확히 T_sim 개의 원시 q_1-단위근이 대응
    log_delta_vals = 0.5 * math.log(d_sim) + math.log(T_sim) + np.repeat(log_phi_prime_q0, T_sim)
    log_rd_E = float(np.mean(log_delta_vals))
    max_dev = float(np.max(np.abs(log_delta_vals - log_rd_E)))
    idx_places = np.arange(1, len(log_delta_vals) + 1)

    ax2.axhspan(
        log_rd_E - max_dev - 0.08,
        log_rd_E + max_dev + 0.08,
        facecolor=LIGHT_TEAL,
        alpha=0.65,
        zorder=2,
        label=r"$P$-고정 유계 편차 띠 $\log\mathrm{rd}_E \pm O_P(1)$",
    )
    ax2.axhline(log_rd_E, color=CORAL, lw=2.2, ls="-", zorder=5, label=rf"로그 근판별식 $\log\mathrm{{rd}}_E \approx {log_rd_E:.2f}$")
    ax2.scatter(idx_places[::4], log_delta_vals[::4], s=18, color=NAVY, alpha=0.8, zorder=6, label=r"자리별 $\log|\tau(\delta_E)|$ ($\tau \in \Phi$)")

    ax2.annotate(
        r"$T(s)$ 가 $x^{11}$ 규모로 거대해져도"
        + "\n"
        + r"자리 간 편차 $\log|\Phi'_{q_0}(w_0)|$ 는"
        + "\n"
        + r"오직 고정된 $q_0$ 에만 의존 ($\leq C_0(P)$)",
        xy=(len(log_delta_vals) * 0.43, log_rd_E + max_dev),
        xytext=(len(log_delta_vals) * 0.30, log_rd_E + 2.25),
        fontsize=8.5,
        color=DARK_TEAL,
        ha="center",
        fontweight="bold",
        bbox=dict(boxstyle="round,pad=0.28", fc="white", ec=TEAL, lw=1.05, alpha=0.96),
        arrowprops=dict(arrowstyle="->", color=TEAL, lw=1.2),
        zorder=8,
    )
    ax2.text(
        len(log_delta_vals) * 0.50,
        log_rd_E - 2.45,
        r"산술-기하 일치: $\prod_{\tau \in \Phi}|\tau(\delta_E)|^{2/f} = \mathrm{rd}_E^2$"
        + "\n"
        + r"주증명 범위: $|\tau(\delta_E)|,\; \mathrm{rd}_E \in [x^{10}, x^{12}],\quad \Omega \asymp \mathrm{rd}_E^{-1} \in [x^{-13}, 1]$",
        fontsize=8.4,
        color=NAVY,
        ha="center",
        bbox=dict(boxstyle="round,pad=0.28", fc="#EFF6FF", ec=BLUE, lw=1.0, alpha=0.96),
        zorder=8,
    )

    ax2.set_xlim(0, len(log_delta_vals) + 10)
    ax2.set_ylim(log_rd_E - 3.35, log_rd_E + 3.45)
    ax2.legend(loc="upper right", fontsize=8.1, framealpha=0.94, edgecolor=SPINE_COL)
    ax2.set_xlabel(r"무한 자리 번호 $\tau \in \Phi$ (시뮬레이션: $q_0=120, T=36, f=1152$)", fontsize=10.0, color=SLATE)
    ax2.set_ylabel(r"로그 크기 $\log|\tau(\delta_E)|$", fontsize=10.5, color=SLATE)
    ax2.set_title(
        r"(b) 모든 무한 자리에서 균등한 $|\tau(\delta_E)| \approx \mathrm{rd}_E$ 분포"
        + "\n"
        + r"($C_0(P)$ 안의 합 $\Sigma_{w \in \mu_{q_0}^*}|\log|\Phi'_{q_0}(w)||$ 가 편차를 통제하는 이유)",
        fontsize=11.1,
        pad=10,
        color=DARK,
        fontweight="bold",
    )

    fig.tight_layout(pad=1.5)
    fig.savefig(OUT_DIR / "02_different_and_root_discriminant.png", dpi=220)
    plt.close(fig)


def make_fig4() -> None:
    """03_behrend_orbit_and_siegel_walfisz.png 렌더링."""
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(12.8, 5.8), dpi=220)
    style_axes(ax1)
    style_axes(ax2)

    # (a) 2-진 순환 궤도 T = {u(-1)g^e : e in S} 와 프로베니우스 3점 충돌 차단
    ax1.set_xlim(-1.85, 1.85)
    ax1.set_ylim(-1.85, 1.80)
    ax1.set_aspect("equal")
    ax1.axis("off")

    r_orb = 1.16
    th = np.linspace(0, 2 * np.pi, 320)
    ax1.plot(r_orb * np.cos(th), r_orb * np.sin(th), color=SPINE_COL, lw=2.0, zorder=2)

    n_nodes = 16
    behrend_demo = {0, 1, 4, 9, 11}
    for e in range(n_nodes):
        ang = np.pi / 2.0 - 2.0 * np.pi * e / n_nodes
        px, py = r_orb * math.cos(ang), r_orb * math.sin(ang)
        in_s = e in behrend_demo
        ax1.scatter(
            [px],
            [py],
            s=95 if in_s else 34,
            color=TEAL if in_s else GRAY,
            alpha=1.0 if in_s else 0.45,
            edgecolor="white" if in_s else "none",
            lw=0.9,
            zorder=6 if in_s else 3,
        )

    # 가상의 3점 프로베니우스 충돌 호: e_1 = 1 -> e_2 = 4 -> e_3 = 10 (10 은 S 에 없어서 차단!)
    def node_xy(idx: float, rad: float = r_orb):
        ang = np.pi / 2.0 - 2.0 * np.pi * idx / n_nodes
        return rad * math.cos(ang), rad * math.sin(ang)

    p1 = node_xy(1)
    p2 = node_xy(4)
    p3_ghost = node_xy(10)

    ax1.scatter([p3_ghost[0]], [p3_ghost[1]], s=115, marker="X", color=CORAL, edgecolor="white", lw=0.8, zorder=8)
    ax1.annotate(
        "",
        xy=p2,
        xytext=p1,
        arrowprops=dict(arrowstyle="-|>", connectionstyle="arc3,rad=-0.28", lw=2.0, color=BLUE, mutation_scale=12),
        zorder=7,
    )
    ax1.annotate(
        "",
        xy=p3_ghost,
        xytext=p1,
        arrowprops=dict(arrowstyle="-|>", connectionstyle="arc3,rad=-0.42", lw=2.0, ls="--", color=CORAL, mutation_scale=12),
        zorder=7,
    )

    ax1.text(p1[0] + 0.18, p1[1] + 0.16, r"$\sigma = u(-1)g^{e_1}$", fontsize=8.5, color=DARK_TEAL, fontweight="bold")
    ax1.text(p2[0] + 0.36, p2[1] - 0.02, r"$\tau = u(-1)g^{e_2}$", fontsize=8.5, color=DARK_TEAL, fontweight="bold")
    ax1.text(
        p3_ghost[0] - 0.12,
        p3_ghost[1] - 0.28,
        r"가상의 3번째 점 $\rho \notin \Phi_b$" + "\n" + r"(베렌트 볼록성으로 차단)",
        fontsize=8.3,
        color=DARK_RED,
        ha="center",
        fontweight="bold",
        bbox=dict(boxstyle="round,pad=0.20", fc="#FEF2F2", ec=CORAL, lw=1.0),
        zorder=9,
    )
    tag_bg = dict(boxstyle="round,pad=0.12", fc="white", ec="none", alpha=0.92)
    ax1.text(1.06, 0.72, r"$\times \varepsilon \ell^i$", fontsize=8.6, color=BLUE, ha="center", fontweight="bold", bbox=tag_bg, zorder=8)
    ax1.text(0.16, -0.22, r"$\times \varepsilon' \ell^j$", fontsize=8.6, color=DARK_RED, ha="center", fontweight="bold", bbox=tag_bg, zorder=8)

    ax1.text(
        0.0,
        1.58,
        r"잉여류 $\pi_{q_0}^{-1}(-1) \subset \Phi$ 내부의 위수 $2^s$ 궤도 $\{u(-1)g^e\}$",
        fontsize=8.7,
        color=NAVY,
        ha="center",
        fontweight="bold",
        bbox=dict(boxstyle="round,pad=0.22", fc="#EFF6FF", ec=BLUE, lw=1.0),
    )
    ax1.text(
        0.0,
        -1.64,
        r"충돌 가정 시: $2j(e_2 - e_1) \equiv 2i(e_3 - e_1)\ (\mathrm{mod}\ 2^s)$"
        + "\n"
        + r"$\Rightarrow$ 베렌트 회피로 $e_1=e_2=e_3 \Rightarrow 2^s \leq 2l_0(s)(L+1)$ 모순",
        fontsize=8.2,
        color=DARK,
        ha="center",
        bbox=dict(boxstyle="round,pad=0.24", fc=LIGHT_AMBER, ec=AMBER, lw=1.0),
    )

    ax1.set_title(
        r"(a) 베렌트 궤도 $\Phi_b$ 와 $L$-희소성 조건 $\mathrm{Sparse}(s, kt, \Phi_b)$"
        + "\n"
        + r"(작은 소수 $\ell \leq kt$ 프로베니우스 걸음에서 3회 연속 적중 원천 차단)",
        fontsize=11.1,
        pad=10,
        color=DARK,
        fontweight="bold",
    )

    # (b) 초지수 척도 격차와 지겔-발피시 서로소 로그 창 배치
    ax2.set_xlim(0.0, 10.5)
    ax2.set_ylim(0.0, 10.0)
    ax2.axis("off")

    # 상단: 거대 로그 축 [W, W^{n+7}] 다이어그램
    y_axis = 7.35
    ax2.annotate(
        "",
        xy=(10.1, y_axis),
        xytext=(0.4, y_axis),
        arrowprops=dict(arrowstyle="-|>", lw=2.0, color=NAVY, mutation_scale=13),
        zorder=3,
    )
    ax2.text(5.25, 9.25, r"로그 척도 수직선 $\log p \in [W,\; W^{n+7}]$   ($W = x^{\varepsilon/6},\;\; q_2^2 \leq W^n \leq (\log p)^n$)", fontsize=8.7, color=NAVY, ha="center", fontweight="bold", bbox=dict(boxstyle="round,pad=0.24", fc="#EFF6FF", ec=BLUE, lw=1.05))

    ticks = [
        (1.05, r"$W = x^{\varepsilon/6}$" + "\n" + r"($\approx \log x_1$)"),
        (3.85, r"$10\log b$" + "\n" + r"($\log b \approx W^6$)"),
        (6.05, r"$11\log b$"),
        (7.75, r"$\log N_-$" + "\n" + r"($\asymp m\log b$)"),
        (9.55, r"$W^{n+7}$"),
    ]
    for tx, tlbl in ticks:
        ax2.plot([tx, tx], [y_axis - 0.18, y_axis + 0.18], color=NAVY, lw=1.6, zorder=4)
        ax2.text(tx, y_axis - 0.62, tlbl, fontsize=7.9, color=DARK, ha="center", va="top", fontweight="bold")

    # 구간 강조 띠
    ax2.add_patch(Rectangle((3.85, y_axis - 0.14), 2.20, 0.28, facecolor=LIGHT_TEAL, edgecolor=TEAL, lw=1.4, zorder=3))
    ax2.add_patch(Rectangle((7.75, y_axis - 0.14), 0.72, 0.28, facecolor=LIGHT_CORAL, edgecolor=CORAL, lw=1.4, zorder=3))
    ax2.text(4.95, y_axis + 0.42, r"주레벨 소수 구간", fontsize=8.1, color=DARK_TEAL, ha="center", fontweight="bold")
    ax2.text(8.11, y_axis + 0.42, r"레벨 소수 $N$ 창", fontsize=8.1, color=DARK_RED, ha="center", fontweight="bold")

    # 하단 좌측 확대: [10 log b, 11 log b] 내부의 h_K + 1 개 서로소 창
    zoom1 = FancyBboxPatch(
        (0.45, 1.05),
        4.65,
        4.15,
        boxstyle="round,pad=0.14,rounding_size=0.22",
        facecolor="#F0FDFA",
        edgecolor=TEAL,
        lw=1.35,
        zorder=2,
    )
    ax2.add_patch(zoom1)
    ax2.text(
        2.77,
        4.82,
        r"[확대 1] $h_K + 1$개의 서로소 폭-$W$ 창",
        fontsize=8.5,
        color=DARK_TEAL,
        ha="center",
        fontweight="bold",
    )
    win_xs = [(0.78, 1.58, r"$p_0$"), (1.98, 2.78, r"$p_1$"), (3.78, 4.58, r"$p_{h_K}$")]
    ax2.plot([0.68, 4.88], [3.35, 3.35], color=SLATE, lw=1.2, zorder=3)
    for wx0, wx1, plbl in win_xs:
        ax2.add_patch(Rectangle((wx0, 3.12), wx1 - wx0, 0.46, facecolor="white", edgecolor=TEAL, lw=1.35, zorder=4))
        ax2.scatter([0.5 * (wx0 + wx1)], [3.35], s=48, color=TEAL, zorder=5)
        ax2.text(0.5 * (wx0 + wx1), 3.82, plbl, fontsize=8.5, color=DARK_TEAL, ha="center", fontweight="bold")
    ax2.text(3.28, 3.35, r"$\cdots$", fontsize=11.0, color=SLATE, ha="center", va="center")
    ax2.text(
        2.77,
        1.98,
        r"간격 $2iW \Rightarrow p_i$ 들은 모두 서로 다른 소수"
        + "\n"
        + r"$p_i \equiv 1\ (\mathrm{mod}\ q_2^2) \Rightarrow \chi_K(p_i) = +1$"
        + "\n"
        + r"$\Rightarrow$ 유군 비둘기집으로 $M = p_i p_j = \bar{\pi}_M \pi_M$",
        fontsize=7.9,
        color=DARK,
        ha="center",
    )

    # 하단 우측 확대: [log N_-, log N_- + W] 창과 페르마 두 제곱수 분해
    zoom2 = FancyBboxPatch(
        (5.40, 1.05),
        4.65,
        4.15,
        boxstyle="round,pad=0.14,rounding_size=0.22",
        facecolor="#FEF2F2",
        edgecolor=CORAL,
        lw=1.35,
        zorder=2,
    )
    ax2.add_patch(zoom2)
    ax2.text(
        7.72,
        4.82,
        r"[확대 2] 정밀 조율된 레벨 소수 $N$ 창",
        fontsize=8.5,
        color=DARK_RED,
        ha="center",
        fontweight="bold",
    )
    ax2.plot([5.75, 9.70], [3.35, 3.35], color=SLATE, lw=1.2, zorder=3)
    ax2.add_patch(Rectangle((6.15, 3.12), 1.75, 0.46, facecolor="white", edgecolor=CORAL, lw=1.4, zorder=4))
    ax2.plot([9.25, 9.25], [3.12, 3.58], color=NAVY, lw=1.4, ls="--", zorder=4)
    ax2.scatter([7.10], [3.35], s=60, marker="*", color=CORAL, zorder=5)
    ax2.text(6.15, 2.86, r"$\log N_-$", fontsize=7.8, color=DARK_RED, ha="center")
    ax2.text(7.90, 2.86, r"$+W$", fontsize=7.8, color=DARK_RED, ha="center")
    ax2.text(9.25, 2.86, r"$+\sqrt{\log b}$", fontsize=7.8, color=NAVY, ha="center")
    ax2.text(7.10, 3.82, r"소수 $N$", fontsize=8.4, color=DARK_RED, ha="center", fontweight="bold")
    ax2.text(
        7.72,
        1.86,
        r"$W \leq \sqrt{\log b} \Rightarrow \log N \in [\log N_-,\; \log N_- + \sqrt{\log b}]$"
        + "\n"
        + r"$N \equiv 1\ (\mathrm{mod}\ 4) \Rightarrow N = a_0^2 + b_0^2$"
        + "\n"
        + r"$4 \mid q_1 \Rightarrow \sqrt{-1}\in\mathcal{O}_E \Rightarrow \pi_N = a_0 + b_0\sqrt{-1}$",
        fontsize=7.85,
        color=DARK,
        ha="center",
    )

    ax2.annotate("", xy=(2.77, 5.26), xytext=(4.95, 6.22), arrowprops=dict(arrowstyle="->", lw=1.35, ls="--", color=TEAL))
    ax2.annotate("", xy=(7.72, 5.26), xytext=(8.11, 5.95), arrowprops=dict(arrowstyle="->", lw=1.35, ls="--", color=CORAL))

    ax2.set_title(
        r"(b) 짧은 구간 지겔-발피시 정리와 주레벨 $M$ · 레벨 소수 $N$ 조립"
        + "\n"
        + r"(초지수 격차 $q_2^2 \leq W^n \ll e^U$ 덕분에 모든 폭-$W$ 로그 창에 합동 소수 존재)",
        fontsize=11.1,
        pad=10,
        color=DARK,
        fontweight="bold",
    )

    fig.tight_layout(pad=1.5)
    fig.savefig(OUT_DIR / "03_behrend_orbit_and_siegel_walfisz.png", dpi=220)
    plt.close(fig)


def main() -> None:
    make_fig1()
    make_fig2()
    make_fig3()
    make_fig4()
    print(f"Generated 4 figures in {OUT_DIR}")


if __name__ == "__main__":
    main()
