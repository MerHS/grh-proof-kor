"""본문 시각 자료 렌더링을 위한 공통 Matplotlib 스타일 및 색상 팔레트 모듈."""

from __future__ import annotations

import os
import tempfile
from pathlib import Path

REPO_ROOT = Path(__file__).resolve().parent.parent
IMG_ROOT = REPO_ROOT / "img"

# 공통 색상 팔레트
NAVY = "#1E3A8A"
BLUE = "#2563EB"
LIGHT_BLUE = "#DBEAFE"
CORAL = "#DC2626"
LIGHT_CORAL = "#FEE2E2"
TEAL = "#0D9488"
LIGHT_TEAL = "#CCFBF1"
AMBER = "#D97706"
LIGHT_AMBER = "#FEF3C7"
SLATE = "#475569"
GRAY = "#94A3B8"
LIGHT_GRAY = "#F1F5F9"
DARK = "#0F172A"


def configure_matplotlib() -> None:
    """한국어 산세리프 폰트, Computer Modern 수식 폰트, 불투명 흰색 배경을 설정한다."""
    default_mpl_dir = Path.home() / ".matplotlib"
    if "MPLCONFIGDIR" not in os.environ and not os.access(default_mpl_dir, os.W_OK):
        fallback_dir = Path(tempfile.gettempdir()) / "mplconfig"
        fallback_dir.mkdir(parents=True, exist_ok=True)
        os.environ["MPLCONFIGDIR"] = str(fallback_dir)

    import matplotlib
    matplotlib.use("Agg")
    import matplotlib.pyplot as plt

    plt.rcParams["font.sans-serif"] = [
        "Apple SD Gothic Neo",
        "Nanum Gothic",
        "Malgun Gothic",
        "Noto Sans CJK KR",
        "AppleGothic",
        "DejaVu Sans",
    ]
    plt.rcParams["axes.unicode_minus"] = False
    plt.rcParams["mathtext.fontset"] = "cm"
    plt.rcParams["figure.facecolor"] = "white"
    plt.rcParams["axes.facecolor"] = "#FAFBFD"
    plt.rcParams["savefig.facecolor"] = "white"


def style_axes(ax) -> None:
    """축 테두리와 눈금 색상을 교양서 톤으로 정돈한다."""
    for spine in ax.spines.values():
        spine.set_color("#CBD5E1")
        spine.set_linewidth(1.0)
    ax.tick_params(colors=SLATE, labelsize=9.5)
