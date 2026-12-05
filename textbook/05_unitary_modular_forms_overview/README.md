# 05. 유니타리 보형 형식과 세타 리프트의 큰 그림 (`textbook/05_unitary_modular_forms_overview/`)

## 왜 이 파트를 배우는가?

제3.3절에서 만든 추상적인 '비틀린 격자 곱 공식'이라는 엔진에 실제로 어떤 수학적 공간을 집어넣어야 소수 나머지항 $R_{q_0}(x)$가 튀어나올까? 증명에서 선택한 공간이 바로 원분 CM 체 $E$ 위의 유니타리 군(Unitary group)에서 정의된 **대수적 보형 형식(Algebraic modular forms)** 공간 $V_X$와 $V_Y$이며, 격자를 비트는 선형사상이 **반복 세타 리프트(Iterated theta lift)** $\Theta_\vartheta$이다.

이 파트의 목표는 제5~7장의 방대한 세부 계산으로 들어가기 전에, **제3장과 제4장을 완전히 이해하는 데 필요한 모든 객체의 정체와 역할을** 명확한 개념 지도로 그려 주는 것이다. 이 파트를 마치고 주증명 제3~4장을 읽으면, 일반화 리만 가설이 증명되는 전체 논리의 정상에 **1차로 도달하게** 된다.

---

## 연결 관계

- **선수 지식**: [`03_algebraic_number_theory/`](../03_algebraic_number_theory/README.md), [`04_padic_and_adelic_heights/`](../04_padic_and_adelic_heights/README.md)
- **다음 단계**: **중간 기착지 2 (1차 완주)** — [`main_proof` 제3장](../../main_proof/03_admissible_data_and_lattice_heights.md)·[제4장](../../main_proof/04_core_theorems_and_closure.md) 완독 후, 3부 심화 과정(`06`, `07`, `08`) 중 원하는 기둥으로 진입
- **연계 부록**: [`appendix/03_automorphic_and_theta_theorems/`](../../appendix/03_automorphic_and_theta_theorems/README.md)

---

## 세부 단원 목록 (초안 작성 완료 · 본문 집필 예정)

- [ ] [`01_hermitian_chains_and_unitary_groups.md`](./01_hermitian_chains_and_unitary_groups.md) — **에르미트 공간 사슬($X_j, Y_j$)과 유니타리 군, 합동 레벨**
  - 에르미트 내적을 보존하는 대칭군인 유니타리 군 $U(V)$의 구조, 쌍곡 평면(Hyperbolic plane)이 섞인 부정부호(Indefinite) 공간 사슬 $Y_0 \to Y_1 \to \dots \to Y_m$과 순수하게 양정부호인 완전 정부호(Totally definite) 공간 사슬 $X_0 \to X_1 \to \dots \to X_m$이 나란히 달리는 사다리 구조를 시각화한다. 또한 주레벨 $M = p_0 p_1$에서의 유한 몫군 $\mathfrak{G}$와 레벨 소수 $N$에서의 분기 조건이 뜻하는 기하학적 의미를 설명한다.

- [ ] [`02_algebraic_modular_forms_and_poincare.md`](./02_algebraic_modular_forms_and_poincare.md) — **대수적 보형 형식($V_X, V_Y$), 바일 가중치, 푸앵카레 급수 연산자 $\mathcal{P}_s$**
  - 완전 정부호 유니타리 군 위에서는 보형 형식이 복잡한 미분방정식 해가 아니라 **유한 개의 이중 잉여류(Double cosets) 위에 값을 갖는 유한차원 벡터로** 단순화된다는 그로스(Gross, 1999)의 대수적 보형 형식 개념을 소개한다. 무한 자리 가중치 $\kappa(\tau)$를 담는 바일 가군(Weyl module), 원천 공간 $V_X^{\mathrm{ram}}$의 형식을 목표 공간 $V_Y$로 쏘아 보내는 푸앵카레 사상(Poincaré map) $\mathcal{P}_s$, 그리고 나쁜 스펙트럼 성분을 걸러내는 좋은 형식 멱등원(Good-form central idempotent) $e_0$를 다룬다.

- [ ] [`03_theta_lifts_and_master_cancellation.md`](./03_theta_lifts_and_master_cancellation.md) — **세타 리프트 $\Theta_\vartheta$, 반원분 비틀림, 그리고 거대 높이항 $\mathcal{M}$의 상쇄 조감도**
  - 두 유니타리 군 사이에서 보형 형식을 옮겨 주는 **세타 리프트(Theta lift)와** $m$-중 반원분 비틀림($m$-fold anticyclotomic twist) $\vartheta$가 어떻게 $V_Y$ 위에 비틀린 격자를 부여하는지 설명한다. 마지막으로 정리 A(상계: $\mathcal{M} - m\cdot\mathrm{rem} + \mathcal{L}$), 정리 B(차원 덮개: $(1 - 4/b^2)d_T$), 정리 C(하계: $\mathcal{M} - 3\mathcal{L}$)가 제4장에서 합쳐질 때 왜 주 높이항 $d_T\mathcal{M}$이 정확히 사라지고 $m\cdot\mathrm{rem} \le fa\log^5 b$만 남는지 전체 청사진을 정리한다.
