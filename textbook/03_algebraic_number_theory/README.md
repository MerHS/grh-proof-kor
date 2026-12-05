# 03. 대수적 정수론과 원분 CM 체 (`textbook/03_algebraic_number_theory/`)

## 왜 이 파트를 배우는가?

제2장까지는 유리수 $\mathbb{Q}$와 복소평면 $\mathbb{C}$만으로 충분했다. 하지만 제3장부터 시작되는 산술적 상계·하계 엔진을 돌리려면, 더 정교한 대칭성과 기하학적 구조를 지닌 확장된 수의 세계가 필요하다. 본 증명은 허수 이차체 $K = \mathbb{Q}(\sqrt{-d})$에 $q_1$차 단위근 $\zeta_{q_1} = e^{2\pi i / q_1}$을 덧붙여 만든 **원분 CM 체(Cyclotomic CM field)** $E = K(\zeta_{q_1})$를 무대로 삼는다.

이 수체 위에서는 소수 $p$가 어떤 조건에서 두 개로 쪼개지고(완전분해, Split) 어떤 조건에서 쪼개지지 않고 남는지(비활성, Inert)가 이차 지표 $\chi_K(p)$에 의해 결정된다. 이 성질을 바탕으로 제5장에서 비분해 소수들만 골라내어 $p$-진 가분성 이득 $\gamma_p$를 얻어 내며, 그것이 제2장의 가중치 $\Lambda(n)(1 - \chi_K(n))$과 정확히 맞물리게 된다. 이 파트를 마치면 **주증명 제3.1절(허용 데이터 설계도)과 제3.2절(정리 3.1: 허용 데이터의 존재성 증명) 전체를 자력으로 완독할 수 있다.**

---

## 연결 관계

- **선수 지식**: [`00_bridge/`](../00_bridge/README.md) ([`01`단원](../00_bridge/01_complex_plane_and_euler.md), [`02`단원](../00_bridge/02_modular_arithmetic_and_primes.md), [`03`단원](../00_bridge/03_sets_groups_rings_fields.md)), [`02_analytic_number_theory/`](../02_analytic_number_theory/README.md)
- **다음 단계**: [`04_padic_and_adelic_heights/`](../04_padic_and_adelic_heights/README.md)
- **직결되는 주증명**: [`main_proof` 제3장 (3.1~3.2절)](../../main_proof/03_admissible_data_and_lattice_heights.md)
- **연계 부록**: [`appendix/01_analytic_theorems/`](../../appendix/01_analytic_theorems/README.md) ([지겔-발피시 정리](../../appendix/01_analytic_theorems/siegel_walfisz_theorem.md)), [`appendix/02_algebra_and_geometry_theorems/`](../../appendix/02_algebra_and_geometry_theorems/README.md) ([이차상호법칙·두 제곱수 합](../../appendix/02_algebra_and_geometry_theorems/quadratic_reciprocity_and_two_squares.md), [데데킨트 정역·유군의 유한성](../../appendix/02_algebra_and_geometry_theorems/dedekind_domains_and_class_group_finiteness.md), [베렌트 구면 집합](../../appendix/02_algebra_and_geometry_theorems/behrend_ap_free_construction.md))

---

## 세부 단원 목록

- [x] [`01_quadratic_and_cyclotomic_cm_fields.md`](./01_quadratic_and_cyclotomic_cm_fields.md) — **허수 이차체, 원분 다항식, 원분 CM 체 $E = K(\zeta_{q_1})$와 갈루아 군**
  - 유리수에 $\sqrt{-d}$를 덧붙인 허수 이차체 $K = \mathbb{Q}(\sqrt{-d})$의 확장 차수 $[K : \mathbb{Q}] = 2$와 상대 노름, 이차 가우스 합의 제곱 계산($G_d^2 = -d$)을 통한 포함 관계 $K \subset \mathbb{Q}(\zeta_d)$, 소인수 공유 배수의 원분 다항식 치환 항등식 $\Phi_{q_1}(X) = \Phi_{q_0}(X^{T(s)})$, 완전 실수 부분체 $E^+$ 위의 순허수 이차 확장인 **원분 CM 체** $E = K(\zeta_{q_1})$([`appendix/02` 원분 다항식·데데킨트 정역 문서](../../appendix/02_algebra_and_geometry_theorems/dedekind_domains_and_class_group_finiteness.md) 연계), 그리고 기준 $K$-매장 아래 무한 자리 집합 $\Phi$가 $\mathrm{Gal}(E/K) \cong (\mathbb{Z}/q_1\mathbb{Z})^\times$와 일대일로 대응하며 $N_{E/K}(y) = \prod_{v \in \Phi} \Phi_v(y)$를 만드는 제3.1절(2)의 구조를 해설한다.

- [x] [`02_ideals_splitting_and_class_group.md`](./02_ideals_splitting_and_class_group.md) — **대수적 정수환, 소수 분해 법칙, 아이디얼 유군과 근판별식**
  - 대수적 정수환 $\mathcal{O}_K = \mathbb{Z}\left[\frac{1 + \sqrt{-d}}{2}\right]$와 $\mathcal{O}_E = \mathcal{O}_K[\zeta_{q_1}]$, 원소 소인수분해 실패($d = 23$ 예시)를 복구하는 데데킨트 아이디얼 소인수분해, 유리 소수 $p$의 3가지 분해 법칙(완전분해 $\chi_K(p) = +1$, 비활성 $\chi_K(p) = -1$, 분기 $p = d$)과 페르마의 두 제곱수 합 정리($N = \pi_N \bar{\pi}_N$, [`appendix/02` 두 제곱수 합 문서](../../appendix/02_algebra_and_geometry_theorems/quadratic_reciprocity_and_two_squares.md) 연계)를 다룬다. 이어서 유한 아벨군인 **아이디얼 유군** $\mathrm{Cl}(\mathcal{O}_K)$ 위의 비둘기집 원리로 주레벨 원소 $M = p_0 p_1 = \bar{\pi}_M \pi_M$을 빚어내고, 상대 상이 아이디얼 $\Phi'_{q_1}(\zeta_{q_1})$으로부터 근판별식 $\mathrm{rd}_E \in [x^{10}, x^{12}]$, 순허수 생성원 $\delta_E$, 주기 상수 $\Omega \in [x^{-13}, 1]$을 도출한다.

- [x] [`03_behrend_sets_and_siegel_walfisz.md`](./03_behrend_sets_and_siegel_walfisz.md) — **허용 데이터 구성의 두 도구: 구면 베렌트 집합과 지겔-발피시 정리**
  - 고차원 구면의 엄격 볼록성으로 가중 3항 관계식을 차단하는 구면 베렌트 구성([`appendix/02` 베렌트 구면 집합 문서](../../appendix/02_algebra_and_geometry_theorems/behrend_ap_free_construction.md) 연계)을 위수 $2^s$ 원분 궤도 $T = \{u(-1)g^e : e \in S\} \subset \Phi$에 이식하여, 밀도 하계 $|\Phi_b| \ge T(s)/\log b$와 $L$-희소성 $\mathrm{Sparse}(s, kt, \Phi_b)$를 동시에 확립하고 5대 척도 부등식을 검산한다. 이어서 초지수 척도 격차 $q_2^2 \le W^n \ll e^U$를 바탕으로 짧은 로그 창의 **지겔-발피시 정리** ([`appendix/01` 지겔-발피시 정리 문서](../../appendix/01_analytic_theorems/siegel_walfisz_theorem.md) 연계)를 호출해 주증명 정리 3.1(허용 데이터의 존재성) 증명 전 과정을 완결한다.
