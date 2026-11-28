# 03. 감마함수와 라플라스·멜린 변환

> **상태**: 초안 설계 (Draft Blueprint) — 추후 본문 집필 시 아래 절별 구성을 바탕으로 동기·직관적 비유·수식 전개를 완전히 서술한다.
> **상위 목차**: [`textbook/01_complex_analysis/`](./README.md) | **이전 단원**: [`02_residues_and_log_derivative.md`](./02_residues_and_log_derivative.md) | **다음 파트**: [`02_analytic_number_theory/`](../02_analytic_number_theory/README.md)

## 단원 개요

제1장과 제2장에는 두 개의 중요한 특수 적분이 등장한다. 하나는 제타 함수의 대칭성을 완성하기 위해 무한 자리($\mathbb{R}$)에서 곱해 주는 **감마함수** $\Gamma(s)$이고, 다른 하나는 수직선 위의 소수 나머지 함수 $R_q(y)$를 복소평면의 유리형 함수 $g(s)$로 들어 올리는 **이동 라플라스 변환(멜린 변환)이다.** 본 단원에서는 이 두 적분 도구의 성질을 정리한다.

---

## 1. 감마함수 $\Gamma(s)$와 완비 인자 $\Gamma_{\mathbb{R}}(s)$의 영점·극점 지도

- **도입 동기 및 직관**: 자연수의 팩토리얼 $n! = 1 \cdot 2 \cdots n$ 사이를 매끄러운 곡선으로 이으면 어떻게 될까? 오일러의 감마 적분은 이 질문을 복소평면 전체로 확장하며, $0, -1, -2, \dots$에서 솟구치는 극점들이 바로 리만 제타 함수의 '자명한 영점($-2, -4, \dots$)'을 만들어 내는 원인임을 보여 준다.
- **설명할 핵심 개념**:
  - **감마함수(Gamma function)** 정의($\operatorname{Re}(z) > 0$):
    $$
    \Gamma(z) := \int_0^{\infty} t^{z-1} e^{-t}\,dt
    $$
  - 부분적분으로 얻는 점화식 $\Gamma(z + 1) = z\Gamma(z)$를 이용해 $\operatorname{Re}(z) \le 0$으로 한 칸씩 내려가는 해석적 연속: $\Gamma(z) = \frac{\Gamma(z + k)}{z(z + 1)\cdots(z + k - 1)}$
  - 리만 완비 감마 인자 $\Gamma_{\mathbb{R}}(z) := \pi^{-z/2}\Gamma(z/2)$ 및 지표 인자 $\gamma_\chi(s) := \Gamma_{\mathbb{R}}(s + \delta_\chi)$ ($\delta_\chi \in \{0, 1\}$)
- **다룰 정리 및 보조정리**:
  - 감마함수의 무영점성과 극점 구조(오일러·바이어슈트라스 고전 정리 — [`appendix/01`](../../appendix/01_analytic_theorems/README.md) 연계):
    1. $\Gamma(z)$는 $\mathbb{C}$ 전체에서 유리형이며 **어디에서도 $0$이 되지 않는다** ($\Gamma(z) \neq 0$).
    2. $\Gamma(z)$의 극점은 오직 양이 아닌 정수 $z \in \{0, -1, -2, \dots\}$에서의 단순극점뿐이다.
    3. 따라서 $\Gamma_{\mathbb{R}}(z)$는 $\operatorname{Re}(z) > 0$에서 영점도 극점도 없으며, 극점은 오직 $z \in \{0, -2, -4, \dots\}$에서만 발생한다.
- **이 절을 마치면 이해 가능한 `main_proof` 범위**:
  - [`main_proof` 제1장](../../main_proof/README.md) **1.2절 명제 1.3 증명의 감마 인자 논증 전체** — 왜 $0 < \operatorname{Re}(s) < 1$에서 $\gamma_\chi(s) \neq 0$인지, 그리고 왜 $\zeta(s) = \Lambda(s)/\Gamma_{\mathbb{R}}(s)$에서 자명한 영점 $\{-2, -4, \dots\}$을 제외하면 $\Gamma_{\mathbb{R}}(s)$가 극점을 갖지 않아 $\zeta(s) = 0 \implies \Lambda(s) = 0 \implies \Lambda(1-s) = 0 \implies \zeta(1-s) = 0$이 성립하는지 완벽히 이해할 수 있다.

---

## 2. 이동 라플라스 변환(멜린 변환)과 수렴횡좌표

- **도입 동기 및 직관**: 소리에 마이크를 대고 주파수 스펙트럼 분석기를 켜면 어떤 음이 섞여 있는지 극점처럼 솟아오르듯, 실수 함수 $R_q(e^v)$에 지수 가중치 $e^{(1-s)v}$를 곱해 적분하면 함수 속에 숨어 있던 진동 지수 $\rho$(즉 $L$-함수의 영점)가 복소함수 $g(s)$의 극점 위치로 고스란히 드러난다.
- **설명할 핵심 개념**:
  - 변수 변환 $y = e^v$ ($v = \log y$, $dy/y = dv$)를 통한 **멜린 변환(Mellin transform)과** **이동 라플라스 변환(Shifted Laplace transform)의** 연결:
    $$
    \int_1^{\infty} R_q(y) y^{-s}\,dy = \int_0^{\infty} R_q(e^v) e^{(1-s)v}\,dv
    $$
  - 기본 라플라스 적분 공식($\operatorname{Re}(s) > 1$): 부분적분으로 유도하는 $\int_0^{\infty} e^{(1-s)v}\,dv = \frac{1}{s - 1}$ 및 $\int_0^{\infty} v e^{(1-s)v}\,dv = \frac{1}{(s - 1)^2}$
  - 비음수 가측함수 $h(v) \ge 0$에 대한 **수렴횡좌표(Abscissa of convergence)**:
    $$
    \sigma_c := \inf\left\{\sigma \in \mathbb{R} : \int_{v_0}^{\infty} h(v)e^{(1-\sigma)v}\,dv < \infty\right\}
    $$
- **다룰 정리 및 보조정리**:
  - 지수 성장 함수의 라플라스 정칙성: 가측함수 $f : [0, \infty) \to \mathbb{R}$가 $|f(v)| \le C e^v$를 만족하면, $\operatorname{Re}(s) > 2$에서 $|f(v)e^{(1-s)v}| \le C e^{(2 - \operatorname{Re}(s))v}$가 적분가능하므로 $g(s) = \int_0^\infty f(v)e^{(1-s)v}\,dv$는 $\operatorname{Re}(s) > 2$에서 정칙이고 $k$계 도함수가 적분 기호 안쪽 미분 $\int_0^\infty (-v)^k f(v)e^{(1-s)v}\,dv$로 주어진다
  - **토넬리 정리(Tonelli's theorem)** (Tonelli, 1909 — [`appendix/01`](../../appendix/01_analytic_theorems/README.md) 연계): 모든 항이 음이 아닌 급수와 적분은 유한·무한 여부에 관계없이 항상 순서를 맞바꿀 수 있다: $\sum_{n=0}^\infty \int_{v_0}^\infty u_n(v)\,dv = \int_{v_0}^\infty \left(\sum_{n=0}^\infty u_n(v)\right)dv$ ($u_n(v) \ge 0$)
- **이 절을 마치면 이해 가능한 `main_proof` 범위**:
  - [`main_proof` 제2장](../../main_proof/README.md) **2.1절 정리 2.1(1) 증명 마지막 부분의** 라플라스 적분 대수 정리를 직접 수행할 수 있으며, **2.2절 보조정리 2.2(2)(단측 란다우 보조정리) 증명에서** 유한 구간 적분 $\int_0^{v_0} f(v)e^{(1-s)v}\,dv$가 전해석함수인 이유와 토넬리 정리로 테일러 급수와 적분을 교환하는 핵심 논증을 이해할 준비가 완료된다.
