# 03. 대수적 정수론과 원분 CM 체 (`textbook/03_algebraic_number_theory/`)

## 왜 이 파트를 배우는가?

제2장까지는 유리수 $\mathbb{Q}$와 복소평면 $\mathbb{C}$만으로 충분했다. 하지만 제3장부터 시작되는 산술적 상계·하계 엔진을 돌리려면, 더 정교한 대칭성과 기하학적 구조를 지닌 확장된 수의 세계가 필요하다. 본 증명은 허수 이차체 $K = \mathbb{Q}(\sqrt{-d})$에 $q_1$차 단위근 $\zeta_{q_1} = e^{2\pi i / q_1}$을 덧붙여 만든 **원분 CM 체(Cyclotomic CM field)** $E = K(\zeta_{q_1})$를 무대로 삼는다.

이 수체 위에서는 소수 $p$가 어떤 조건에서 두 개로 쪼개지고(완전분해, Split) 어떤 조건에서 쪼개지지 않고 버티는지(비활성, Inert)가 정확히 이차 지표 $\chi_K(p)$에 의해 통제된다. 바로 이 성질 덕분에 제5장에서 비분해 소수들만 골라내어 $p$-진 가분성 이득 $\gamma_p$를 뽑아낼 수 있으며, 그것이 제2장의 가중치 $\Lambda(n)(1 - \chi_K(n))$과 한 치의 오차도 없이 맞물리게 된다.

---

## 연결 관계

- **선수 지식**: [`00_bridge/`](../00_bridge/README.md) ([`02`단원](../00_bridge/02_modular_arithmetic_and_primes.md), [`03`단원](../00_bridge/03_sets_groups_rings_fields.md)), [`02_analytic_number_theory/`](../02_analytic_number_theory/README.md)
- **다음 단계**: [`04_padic_and_adelic_heights/`](../04_padic_and_adelic_heights/README.md)
- **직결되는 주증명**: [`main_proof` 제3장 (3.1~3.2절)](../../main_proof/README.md)
- **연계 부록**: [`appendix/01_analytic_theorems/`](../../appendix/01_analytic_theorems/README.md), [`appendix/02_algebra_and_geometry_theorems/`](../../appendix/02_algebra_and_geometry_theorems/README.md)

---

## 세부 단원 목록 (초안 작성 완료 · 본문 집필 예정)

- [ ] [`01_quadratic_and_cyclotomic_cm_fields.md`](./01_quadratic_and_cyclotomic_cm_fields.md) — **허수 이차체, 원분 다항식, 원분 CM 체 $E = K(\zeta_{q_1})$와 갈루아 군**
  - 유리수에 대수적 수를 덧붙인 수체(Number field)의 차수 $[E:\mathbb{Q}]$, 실수 매장 없이 오직 켤레 복소 매장만 갖는 완전 허수 체이자 완전 실수 부분체 위의 이차 확장인 **CM 체(CM field)의** 개념을 소개한다. 갈루아 군(Galois group) $\operatorname{Gal}(E/K) \cong (\mathbb{Z}/q_1\mathbb{Z})^\times$가 무한 자리 집합 $\Phi$와 일대일로 대응하며 노름 $N_{E/K}(y) = \prod_{v \in \Phi} \Phi_v(y)$를 만드는 제3.1절의 구조를 해설한다.

- [ ] [`02_ideals_splitting_and_class_group.md`](./02_ideals_splitting_and_class_group.md) — **대수적 정수환, 소수 분해 법칙, 아이디얼 유군과 근판별식**
  - 수체 속의 '정수'인 대수적 정수환 $\mathcal{O}_K, \mathcal{O}_E$에서 유일 소인수분해가 깨지는 현상과 이를 복구하는 아이디얼(Ideal), 유일 소인수분해로부터 벗어난 정도를 재는 유한군인 **아이디얼 유군(Ideal class group)** $\operatorname{Cl}(\mathcal{O}_K)$와 유수 $h_K$를 다룬다. 소수 $p$의 분해(완전분해 $\chi_K(p)=1$, 비활성 $\chi_K(p)=-1$, 분기 $p=d$), 페르마의 두 제곱수 합 정리($N = \pi_N \bar{\pi}_N$), 그리고 격자 부피의 기하학적 척도인 판별식·근판별식(Root discriminant) $\mathrm{rd}_E$와 상이 아이디얼(Different ideal)을 설명한다.

- [ ] [`03_behrend_sets_and_siegel_walfisz.md`](./03_behrend_sets_and_siegel_walfisz.md) — **허용 데이터 구성의 두 도구: 구면 베렌트 집합과 지겔-발피시 정리**
  - 정리 3.1에서 허용 데이터(Admissible data)의 존재성을 증명할 때 쓰이는 두 가지 핵심 도구를 배운다. 첫째, 고차원 격자 구면 위에 비둘기집 원리를 적용해 3항 등차수열(Three-term arithmetic progression)을 전혀 포함하지 않으면서도 밀도가 높은 집합을 만드는 **베렌트 구성(Behrend construction, 1946)과** 희소성 조건 $\mathrm{Sparse}(s, L, \Phi_b)$의 의미를 다룬다. 둘째, 짧은 구간 안에서 합동 조건 $p \equiv 1 \pmod{q_2^2}$을 만족하는 소수를 찾아 유군 비둘기집 원리로 주레벨 $M = p_0 p_1$과 레벨 소수 $N$을 뽑아내는 지겔-발피시 정리(Siegel–Walfisz theorem, [`appendix/01`](../../appendix/01_analytic_theorems/README.md) 연계)를 살펴본다.
