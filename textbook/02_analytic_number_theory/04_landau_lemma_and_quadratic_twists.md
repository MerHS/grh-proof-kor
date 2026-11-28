# 04. 단측 란다우 보조정리와 이차 비틀림 극점 분리

> **상태**: 초안 설계 (Draft Blueprint) — 추후 본문 집필 시 아래 절별 구성을 바탕으로 동기·직관적 비유·수식 전개를 완전히 서술한다.
> **상위 목차**: [`textbook/02_analytic_number_theory/`](./README.md) | **이전 단원**: [`03_zero_free_region_and_tauberian.md`](./03_zero_free_region_and_tauberian.md) | **다음 파트**: [`03_algebraic_number_theory/`](../03_algebraic_number_theory/README.md)

## 단원 개요

이 단원은 주증명 제2장의 하이라이트이자, 제3~7장의 산술 기하학이 리만 가설과 만나는 접점인 **단측 무영점 판정법(정리 2.3)을** 완성한다. 왜 소수 나머지항 $R_{q_0}(y)$가 아래로 얼마나 크게 요동치든 상관없이 **오직 위쪽 천장 $R_{q_0}(y) \le y^{\beta-1}$만 막아 주면** 복소평면 전체의 허수 높이 $\operatorname{Im}(\rho)$에 있는 영점까지 모조리 사라지는지, 그 정교한 2단 잠금장치(란다우 보조정리 + 이차 비틀림 분리)를 해부한다.

---

## 1. 단측 란다우 보조정리(One-Sided Landau's Lemma): 양수 적분의 실수축 장벽

- **도입 동기 및 직관**: 교대로 부호가 바뀌는 급수 $\sum (-1)^n n^{-s}$는 실수축 위($s = 0$)에서 아무 특이점이 없어도 수렴이 멈출 수 있지만, **모든 항이 양수인 급수나 적분은** 허수 방향의 회전($e^{-itv}$)이 오히려 크기를 줄여 줄 뿐 발산을 만들지 못하므로, 수렴이 깨지는 경계선 $\sigma = \sigma_c$의 **바로 실수축 점 $s = \sigma_c$ 위에** 반드시 진짜 장벽(특이점)이 박혀 있어야 한다.
- **설명할 핵심 개념**:
  - 단측 상계 $f(v) \le e^{(\beta-1)v}$ ($v \ge v_0$)를 비음수 함수 $h(v) := e^{(\beta-1)v} - f(v) \ge 0$으로 뒤집는 발상 전환.
  - 변환된 함수 $H(s) := \int_{v_0}^\infty h(v)e^{(1-s)v}\,dv = \frac{e^{(\beta-s)v_0}}{s - \beta} - g(s) + \int_0^{v_0} f(v)e^{(1-s)v}\,dv$와 수렴횡좌표 $\sigma_c$
- **다룰 정리 및 보조정리**:
  - **란다우 특이점 원리 및 단측 란다우 보조정리(보조정리 2.2(2))**:
    1. *실수축 특이점 존재성*: 만약 $\sigma_c > \beta$인데 $H(s)$가 실수 점 $s = \sigma_c$에서 정칙이라면, $\sigma_1 > \sigma_c$를 $\sigma_c$에 충분히 가깝게 잡아 테일러 수렴원판이 어떤 $\sigma_2 \in (\beta, \sigma_c)$를 품게 만들 수 있다. 이때 $H^{(n)}(\sigma_1)(\sigma_2 - \sigma_1)^n / n! = \frac{(\sigma_1 - \sigma_2)^n}{n!}\int_{v_0}^\infty v^n h(v)e^{(1-\sigma_1)v}\,dv \ge 0$으로 모든 항이 음이 아니므로, [`01_complex_analysis/03`단원](../01_complex_analysis/03_gamma_and_laplace_mellin.md)의 토넬리 정리에 의해 $\int_{v_0}^\infty h(v)e^{(1-\sigma_2)v}\,dv = H(\sigma_2) < \infty$가 되어 $\sigma_c$의 최소성에 모순된다.
    2. *유수 부호 충돌*: 따라서 $\sigma_c > \beta$이면 $g(s)$가 $s = \sigma_c$에서 단순극점을 가져야 하는데, 실수 $s > \sigma_c$에서 $H(s) \ge 0$이므로 극한 $\lim_{s \to \sigma_c^+}(s - \sigma_c)H(s) = -r(\sigma_c) \ge 0 \implies r(\sigma_c) \le 0$이 된다. 여기에 가정 $\operatorname{Re} r(\sigma_c) \ge 0$을 합치면 $r(\sigma_c) = 0$이 되어 특이점이 제거되어 버리므로 또다시 모순이다. 결론적으로 $\sigma_c \le \beta$이며, $g(s)$는 **허수 높이에 관계없이 반평면 $\operatorname{Re}(s) > \beta$ 전체에서 정칙이다.**
- **이 절을 마치면 이해 가능한 `main_proof` 범위**:
  - [`main_proof` 제2장](../../main_proof/README.md) **2.2절 보조정리 2.2(2)의 증명 전문을** 토씨 하나 빠짐없이 완벽하게 이해할 수 있다.

---

## 2. 이차 비틀림 극점 분리와 단측 무영점 판정법(정리 2.3) 완성

- **도입 동기 및 직관**: 앞 절의 단측 란다우 보조정리를 $f(v) = R_{q_0}(e^v)$에 쓰려면 두 가지 잠재적 함정을 피해야 한다: 첫째, 목표 점 $\rho$에서 원래 영점 $\operatorname{ord}_\rho E_\psi$가 이차 비틀림 영점 $\operatorname{ord}_\rho E_{\psi\chi_K}$와 똑같아 유수가 $0$으로 지워지면 어쩌나? 둘째, 실수축 $x \in (\beta, 1)$ 위에서 $\operatorname{ord}_x E_{\psi\chi_K} > 0$ 때문에 유수 $r(x)$가 음수가 되면 어쩌나? 해답은 놀랍게도 **"보조 소수 $d$를 아주 많고 자유롭게 고를 수 있으므로, $\rho$와 실수축을 모두 덮는 직사각형 안에서 $E_{\chi\chi_K}$의 영점이 아예 $0$개인 깨끗한 소수 $d$를 하나 집어 오면 된다"** 이라는 것이다.
- **설명할 핵심 개념**:
  - 고정된 목표 영점 후보 $\rho$ ($\operatorname{Re}(\rho) > \beta > \frac{1}{2}$)에 맞춘 유한 높이 절단 $T := |\operatorname{Im}(\rho)|$와 유한 직사각형 $[\beta, 1] \times [-T, T]$ (실수축 구간 $(\beta, 1)$은 허수부가 $0 \le T$이므로 자동으로 이 직사각형 안에 포함됨)
- **다룰 정리 및 보조정리**:
  - **이차 비틀림 영점 밀도 추정을 통한 극점 분리(보조정리 2.2(1))** (Heath-Brown 1995 등 큰 체 영점 밀도 정리 — 세부 증명은 [`appendix/01`](../../appendix/01_analytic_theorems/README.md) 연계): $D$ 이하의 소수 $d \equiv d_0 \pmod{q_0}$의 개수는 소수 정리에 의해 $\gg D / \log D$인 반면, $\beta > \frac{1}{2}$인 유한 직사각형 $[\beta, 1] \times [-T, T]$ 안에 떨어지는 모든 이차 비틀림 $E_{\chi\chi_K}$ ($d \le D$)의 총 영점 개수는 큰 체 영점 밀도 추정에 의해 기껏해야 $O(D^{1-\delta})$ ($\delta > 0$)개뿐이다. 충분히 큰 $D$에서 비둘기집 원리에 의해 영점이 단 하나도 없는 소수 $d \equiv d_0 \pmod{q_0}$가 반드시 존재한다.
  - **단측 무영점 판정법(정리 2.3)**: 모든 소수 $d \equiv d_0 \pmod{q_0}$에 대해 단측 상계 $R_{q_0}(y) \le y^{\beta-1}$이 성립한다고 가정하자. 임의의 $\psi \bmod q_0$와 $\rho \neq 1$ ($\operatorname{Re}(\rho) > \beta$)이 주어질 때마다 그 $\rho$에 맞춰 보조정리 2.2(1)이 준 깨끗한 소수 $d$를 고르면, 직사각형 안에서 유수가 $r(s) = \frac{\sum_\chi \operatorname{ord}_s E_\chi}{\varphi(q_0)s(1-s)}$로 단순화되어 실수 $x \in (\beta, 1)$에서 $x(1-x) > 0 \implies r(x) \ge 0$이 자동 성립하고, 보조정리 2.2(2)에 의해 $r(\rho) = 0 \implies L(\rho, \psi) \neq 0$이 도출된다.
- **이 절을 마치면 이해 가능한 `main_proof` 범위**:
  - **🎯 중간 기착지 1 달성** [`main_proof` 제1장](../../main_proof/README.md)과 [`main_proof` 제2장](../../main_proof/README.md)(`02_analytic_reduction.md`: 정의부터 정리 2.1, 보조정리 2.2, 정리 2.3, 명제 2.4, 정리 2.5까지 전 과정)을 **처음부터 끝까지 한 줄도 빠짐없이 완독하고 완전히 이해할 수 있다.**
