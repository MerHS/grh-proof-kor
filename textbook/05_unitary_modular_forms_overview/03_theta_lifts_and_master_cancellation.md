# 03. 세타 리프트 $\Theta_\vartheta$, 반원분 비틀림, 그리고 거대 높이항 $\mathcal{M}$의 상쇄 조감도

> **상태**: 초안 설계 (Draft Blueprint) — 추후 본문 집필 시 아래 절별 구성을 바탕으로 동기·직관적 비유·수식 전개를 완전히 서술한다.
> **상위 목차**: [`textbook/05_unitary_modular_forms_overview/`](./README.md) | **이전 단원**: [`02_algebraic_modular_forms_and_poincare.md`](./02_algebraic_modular_forms_and_poincare.md) | **선수 단원**: [`04_padic_and_adelic_heights/03`단원](../04_padic_and_adelic_heights/03_adelic_heights_and_twisted_lattices.md) | **다음 단계**: **중간 기착지 2 ([`main_proof` 3~4장](../../main_proof/README.md) 완독)** 후 3부(`06`~`08`) 진입

## 단원 개요

이 단원은 **1차 등반(주증명 1장~4장 완주)의 마지막 관문이다.** 두 유니타리 군 사이에서 보형 형식을 옮기는 **세타 리프트** $\Theta_\vartheta$가 어떻게 목표 공간 $V_Y$ 위에 [`04_padic_and_adelic_heights/03`단원](../04_padic_and_adelic_heights/03_adelic_heights_and_twisted_lattices.md)에서 배운 비틀린 격자를 장착시키는지 살펴보고, 정리 A·B·C가 제4.3절에서 맞물릴 때 왜 거대 높이항 $d_T\mathcal{M}$이 한 치의 오차도 없이 상쇄되어 일반화 리만 가설이 증명되는지 모든 수식 조각을 맞춰 본다.

---

## 1. 반복 세타 리프트 $\Theta_\vartheta$와 $m$-중 반원분 비틀림($m$-fold Anticyclotomic Twists)

- **도입 동기 및 직관**: 푸리에 변환이 함수에 $e^{-2\pi i xy}$라는 이변수 핵을 곱해 적분함으로써 시간 영역 함수를 주파수 영역 함수로 옮기듯, **세타 리프트는** 두 유니타리 군의 곱 $U(Y_{j-1}) \times U(Y_j)$ 위에 정의된 세타 함수 핵을 곱해 적분함으로써 작은 군의 보형 형식을 큰 군의 보형 형식으로 한 계단씩 들어 올린다.
- **설명할 핵심 개념**:
  - 하단 사슬 $U(Y_0) \to U(Y_1) \to \dots \to U(Y_m)$을 따라 $m$번 연속으로 들어 올리는 **반복 세타 리프트(Iterated theta lift)** $\Theta_\vartheta : V_Y \hookrightarrow S(\vartheta)$ (종착역 $U(Y_m)$은 완전 정부호 군이므로 앞 단원 [`02`단원](./02_algebraic_modular_forms_and_poincare.md)의 유한차원 대수적 보형 형식 공간)
  - 완만 지표(Tame character)와 **$m$-중 반원분 비틀림($m$-fold anticyclotomic twist)** $\vartheta \in T$: $E$의 유한 개 완전분해 자리 집합 $Q$ ($Q \cap \bar{Q} = \varnothing$, 노름 $\mathrm{Nm}(\vartheta) = \mathrm{Nm}(Q) = \prod_{w \in Q} q_w$가 $MN$과 서로소)에 받쳐진 가중치 $0$의 $U(1)(\mathbb{A}_E)$ 보형 지표로서 각 자리 성분의 $1, \dots, m$제곱이 자명하지 않은 지표
  - 소수 $\ell$에서의 허용 조건(Admissibility): $\gcd(\ell, \mathrm{Nm}(\vartheta)) = 1$일 때 그리고 그때에만 $\vartheta$가 $\ell$에서 허용됨
- **다룰 정리 및 보조정리**:
  - 단사성과 비틀린 부피 양수성(제7.1절에서 증명될 성질의 개념적 확인): 모든 $\vartheta \in T$에 대해 $\Theta_\vartheta$는 $V_Y$ 위에서 단사(Injective)이므로 $Z(\vartheta) = \det(\Theta_\vartheta^* \Theta_\vartheta) > 0$이며, 주레벨 자유 작용에 의해 $V_Y$ 위의 목표 비틀린 격자가 제3.3절의 모든 공리를 만족한다
- **이 절을 마치면 이해 가능한 `main_proof` 범위**:
  - [`main_proof` 제3장](../../main_proof/README.md) 3.1절(3)의 마지막 단락과 [`main_proof` 제4장](../../main_proof/README.md) 4.1절의 목표 비틀린 격자 설정 전체를 이해할 수 있다.

---

## 2. 주 높이항 $\mathcal{M}$, 총 나머지 $\mathrm{rem}$, 그리고 주 부등식 $(*)$의 상쇄 완결

- **도입 동기 및 직관**: 수백억 단위의 거대한 산의 높이를 지면에서부터 자로 직접 재어 꼭대기의 $1\text{cm}$ 돌출부($\mathrm{rem}$)를 알아내는 것은 불가능해 보인다. 하지만 **위에서 내려온 레이저 측정값**($\mathcal{M} - m\cdot\mathrm{rem} + \mathcal{L}$)과 **아래에서 올라온 기압계 기준값**($\mathcal{M} - 3\mathcal{L}$)이 정확히 똑같은 기준 높이 $\mathcal{M}$을 공유하도록 설계되어 있다면, 두 식을 빼는 순간 거대한 산의 몸통 $\mathcal{M}$이 통째로 날아가고 꼭대기의 돌출부 $m\cdot\mathrm{rem}$만 손바닥 위에 남는다.
- **설명할 핵심 개념**:
  - 제4.1절의 다섯 핵심 양의 정확한 의미와 크기 위계:
    - 유한 소수 합 $s_{\mathrm{fin}}(y, \sigma) = \sum_{\nu=1}^a \Lambda_K(\nu)\left(\frac{y}{\nu} - \kappa(-\nu\sigma)\right)_+$ 및 아르키메데스 제트 크기 $s_\infty(j) = \log(j!) + j\log(M/\Omega)$
    - **주 높이항(Main height term)** $\mathcal{M} := mk\sum_{\sigma \in \Phi}\big(s_\infty(\kappa(\sigma)) - s_{\mathrm{fin}}(\kappa(\sigma), \sigma)\big) \ge x^4 f a \ge 0$ (강한 양수성)
    - 기댓값 주항 $s_{\mathrm{main}}$과 **총 나머지(Total remainder)** $\mathrm{rem} := \sum_{\tau \in \Phi_a}(s_{\mathrm{fin}}(a, \tau) - s_{\mathrm{main}})$
  - 정리 A(짧은 생성과 작은 지표), 정리 B($(1 - 4/b^2)d_T$ 차원 덮개와 $|S|$ 개수 상계), 정리 C(긴 기저 공부피 하계)의 입출력 인터페이스 대조표
- **다룰 정리 및 보조정리**:
  - **총 나머지 분해 공식(명제 4.1(2))**: [`00_bridge/03`단원](../00_bridge/03_sets_groups_rings_fields.md)의 군 준동형 계산과 [`02_analytic_number_theory/02`단원](../02_analytic_number_theory/02_von_mangoldt_and_abel_summation.md)의 $R_q(z)$ 항등식을 결합하면 상수 $c_{q_0}$가 상쇄되며
    $$
    \mathrm{rem} = a\Big(|\Phi_b|\big(R_{q_0}(x) - R_{q_0}(x_1)\big) + |\Phi_a| R_1(x_1)\Big)
    $$
    으로 정확히 분해된다.
  - **주 부등식 $(*)$ 및 GRH·RH 완결 논증 점검(정리 4.2 ~ 정리 4.3)**:
    1. 왜 $n \le d_T$인데도 부등호 방향이 유지되는가?: 명제 4.1(1)이 보증한 양수성 $\mathcal{M} + \mathcal{L} \ge 0$ 덕분에 $n(\mathcal{M} + \mathcal{L}) \le d_T(\mathcal{M} + \mathcal{L})$이 되어 상계를 $d_T(\mathcal{M} + \mathcal{L}) - n(m\cdot\mathrm{rem}) + 2d_T I_0$로 늘릴 수 있고, 비로소 좌변의 $d_T\mathcal{M}$과 계수까지 똑같아져 완벽히 소거된다.
    2. 양변을 $n \ge \frac{1}{2}d_T > 0$으로 나누어 $m\cdot\mathrm{rem} \le fa\log^5 b$를 얻고, $m \ge \sqrt{x}$와 $\log b \approx x^\delta$, 그리고 정리 2.5의 $|R_q(x_1)| \le x^{-2}$을 결합해 $R_{q_0}(y) \le y^{-1/2+\varepsilon}$과 GRH·RH에 도달하는 전 과정을 점검한다.
- **이 절을 마치면 이해 가능한 `main_proof` 범위**:
  - **🏆 중간 기착지 2 (1차 완주) 달성** 이제 독자는 [`main_proof` 제1장~제4장 전체](../../main_proof/README.md)(`01`장, `02`장, `03`장, `04`장 마지막 마침표까지 모두)를 완전히 읽고 소화할 수 있다. 정리 A, B, C 세 기둥이 어떻게 맞물려 리만 가설을 함락시키는지 전체 증명의 뼈대와 피날레가 완벽히 손안에 들어온다.
