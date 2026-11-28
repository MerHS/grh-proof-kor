# 01. 그린 커스피달 지표와 단순 아서-셀베르그 대각합 공식

> **상태**: 초안 설계 (Draft Blueprint) — 추후 본문 집필 시 아래 절별 구성을 바탕으로 동기·직관적 비유·수식 전개를 완전히 서술한다.
> **상위 목차**: [`textbook/07_spectral_and_large_sieve/`](./README.md) | **선수 단원**: [`00_bridge/04`단원](../00_bridge/04_linear_algebra_and_hermitian_spaces.md), [`05_unitary_modular_forms_overview/`](../05_unitary_modular_forms_overview/README.md) | **다음 단원**: [`02_discrete_series_and_bessel_periods.md`](./02_discrete_series_and_bessel_periods.md)

## 단원 개요

제6장(정리 B)의 첫걸음은 비콤팩트 부정부호 공간 $Y_0$ 위에 정의된 목표 공간 $V_Y$의 차원 $d_T$가 얼마나 큰지 상계를 잡는 일이다. 비콤팩트 공간의 차원을 직접 세는 것은 어렵지만, **단순 아서-셀베르그 대각합 공식을** 다리로 삼으면 $V_Y$가 콤팩트한 완전 정부호 공간 $W_m$ 위의 좋은 형식 공간과 **차원과 헤케 고유값이 완전히 똑같은 쌍둥이 공간임이** 밝혀진다.

---

## 1. 유한 일반선형군 $GL_r(\mathbb{F}_q)$의 그린 커스피달 지표와 나쁜 타입의 희귀성

- **도입 동기 및 직관**: 주레벨 소수 $p_0, p_1$은 $K$에서 완전분해되므로 그 위의 국소 대칭군은 우리에게 친숙한 유한체 행렬군 $GL_r(\mathbb{F}_q)$가 된다. 행렬의 특성다항식이 더 작은 차수로 인수분해되지 않는 '원시 기약 다항식'에 대응하는 표현들만 골라내는 스위치($e_0$)를 켜면, 포물선 부분군에서 유도된 지저분한 퇴화 스펙트럼이 원천 차단된다.
- **설명할 핵심 개념**:
  - 유한체 행렬군 $GL_r(\mathbb{F}_q)$의 켤레류와 특성다항식 분류, **그린 커스피달 지표(Green's cuspidal character)** (Green 1955 — [`appendix/03`](../../appendix/03_automorphic_and_theta_theorems/README.md) 연계) 및 중심 멱등원 $e_0 = \sum_c e_c$
  - 주레벨 밖의 분해 자리들이 생성하는 **구면 헤케 대수(Spherical Hecke algebra)** 의 가환 작용
- **다룰 정리 및 보조정리**:
  - **나쁜 타입의 희귀성 부등식(정리 6.5(3))**: $\mathbb{F}_q$ 위 차수 $r$인 일계수 다항식 $q^r$개 중 비-허용 다항식은 기껏해야 $(1 + q_2 + r)q^{r-1}$개뿐이고 원시 기약 다항식은 최소 $\varphi(q^r - 1)/r$개 존재하므로, 그린 중심 멱등원의 항등원 계수 합집합 경계를 통해 $p_i \ge b^{10}$에서 $\operatorname{Re}((1 - e_{p_i})(1)) \le \frac{1}{2b^8}$이 성립함을 보인다(대부분의 스펙트럼이 '좋은 형식'임).
- **이 절을 마치면 이해 가능한 `main_proof` 범위**:
  - [`main_proof` 제6장](../../main_proof/README.md) 6.1절 명제 6.1 증명(1)~(2) 도입부와 **6.4절 정리 6.5(3)의 증명 전체를** 이해할 수 있다.

---

## 2. 단순 아서-셀베르그 대각합 공식과 목표 차원 상계(명제 6.1)

- **도입 동기 및 직관**: 북의 모양(기하학: 닫힌 측지선·타원 궤도들의 부피)을 알면 북이 내는 고유 진동수들(스펙트럼: 보형 표현들의 대각합)을 알 수 있다는 원리가 **셀베르그 대각합 공식이다.** 특히 두 자리($p_0, p_1$ 위)에서 초커스피달 멱등원 $e_c$를 끼워 넣고 무한 자리 가중치 간극 $\Delta = 2r^8$을 크게 벌려 두면, 골치 아픈 연속 스펙트럼과 비-타원 항들이 모두 $0$으로 소멸하여 부정부호 공간 $Y_0$과 정부호 공간 $W_m$의 대각합 공식이 토씨 하나 안 틀리고 일치한다.
- **설명할 핵심 개념**:
  - 초커스피달 시험함수에 대한 **단순 아서-셀베르그 대각합 공식(Simple Arthur–Selberg trace formula)** 비교 원리(타원 궤도 적분과 부호수 무관 안정 이산 계열 지표 일치)
  - 완전 정부호 공간 $W_m$ 위의 격자 **종 질량(Genus mass)** $\mathrm{mass}_r$과 무한 자리 바일 차원 곱 $\mathrm{deg} := \prod_{v \in \Phi} d(w_v)$
- **다룰 정리 및 보조정리**:
  - **좋은 형식 공간 중복도 일치 및 차원 상계(명제 6.1)** (Arthur–Clozel 1989, Labesse 2011 — [`appendix/03`](../../appendix/03_automorphic_and_theta_theorems/README.md) 연계): 모든 교차 헤케 연산자 $T$에 대해 $\operatorname{Tr}(T \mid V_{\mathrm{good}}(Y_0)) = \operatorname{Tr}(T \mid V_{\mathrm{good}}(W_m))$이므로 뉴턴 항등식(거듭제곱 대각합이 특성다항식 계수를 결정함)과 라그랑주 보간 사영에 의해 두 공간은 동형이며, [`05_unitary_modular_forms_overview/01`단원](../05_unitary_modular_forms_overview/01_hermitian_chains_and_unitary_groups.md)의 자유 레벨 성질에 의해
    $$
    d_T = \dim_{\mathbb{C}} V_{\mathrm{good}}(W_m) \le \dim_{\mathbb{C}} V_{\mathrm{prin}}(W_m) = |\mathfrak{G}| \cdot \mathrm{deg} \cdot \mathrm{mass}_r
    $$
    가 성립한다.
- **이 절을 마치면 이해 가능한 `main_proof` 범위**:
  - [`main_proof` 제6장](../../main_proof/README.md) **6.1절 전체(명제 6.1 진술과 증명 끝까지)** 를 완전히 이해할 수 있다.
