# 03. 허용 데이터 구성의 두 도구: 구면 베렌트 집합과 지겔-발피시 정리

> **상태**: 초안 설계 (Draft Blueprint) — 추후 본문 집필 시 아래 절별 구성을 바탕으로 동기·직관적 비유·수식 전개를 완전히 서술한다.
> **상위 목차**: [`textbook/03_algebraic_number_theory/`](./README.md) | **이전 단원**: [`02_ideals_splitting_and_class_group.md`](./02_ideals_splitting_and_class_group.md) | **다음 파트**: [`04_padic_and_adelic_heights/`](../04_padic_and_adelic_heights/README.md)

## 단원 개요

제3.1절이 설계도라면, 제3.2절의 **정리 3.1(허용 데이터의 존재성)은** 그 까다로운 조건들을 모두 만족하는 부품들이 실제로 모든 큰 $x$마다 존재함을 조립해 보이는 건설 현장이다. 여기서 가장 기발한 두 가지 부품이 바로 **베렌트(Behrend)의 3항 등차수열 회피 구면 집합으로** 만든 희소 무한 자리 집합 $\Phi_b$와, **지겔-발피시 정리로** 뽑아낸 레벨 소수들이다. 이 단원을 마치면 제3.1~3.2절 전체를 완독할 수 있다.

---

## 1. 구면 베렌트 구성(Behrend Construction)과 $L$-희소 집합 $\Phi_b$

- **도입 동기 및 직관**: 수직선이나 원 위에서 원소를 빽빽하게 고르면 보통 세 원소가 일정한 간격(등차수열)을 이루는 충돌이 일어난다. 그런데 베렌트(1946)는 놀라운 기하학적 트릭을 발견했다: **고차원 구면 껍질은 둥글게 휘어 있어서 직선 위의 세 점을 한 줄로 품을 수 없다.** 따라서 고차원 구면 위의 격자점들을 진법 전개로 일렬로 펴 놓으면, 밀도가 아주 높으면서도 세 점의 가중 평균 충돌이 절대 일어나지 않는 마법의 집합이 탄생한다.
- **설명할 핵심 개념**:
  - 가중 3항 관계식 $(\alpha + \alpha')e_2 = \alpha e_1 + \alpha' e_3$ ($\alpha, \alpha' > 0$, $\alpha + \alpha' \le L$) 회피 성질
  - 제3.1절(3)의 **$L$-희소성 조건(Sparsity condition)** $\mathrm{Sparse}(s, L, T)$: 소수 $\ell \le L$에 대해 $q_1$에서 $\ell$-거듭제곱 인자를 뺀 $q_{1,\ell'}$로의 축소 사상을 $\varphi_\ell : \Phi \twoheadrightarrow (\mathbb{Z}/q_{1,\ell'}\mathbb{Z})^\times$라 할 때, $0 < i < j < l_0(s)$와 부호 $\varepsilon, \varepsilon' \in \{\pm 1\}$에 대해 $\varphi_\ell(\tau/\sigma) = \varepsilon \ell^i$와 $\varphi_\ell(\rho/\sigma) = \varepsilon' \ell^j$를 동시에 만족하는 $\sigma, \tau, \rho \in T$가 존재하지 않는다는 조건(프로베니우스 궤도를 따라 $T$의 원소가 세 번 연속 가깝게 부딪히는 현상을 원천 차단함)
- **다룰 정리 및 보조정리**:
  - **구면 베렌트 보조정리** (Behrend 1946 — [`appendix/02`](../../appendix/02_algebra_and_geometry_theorems/README.md) 연계 및 본문 완결 증명): [`00_bridge/03`단원](../00_bridge/03_sets_groups_rings_fields.md)의 구면 비둘기집 원리와 $LH$-진법 전개를 결합하고, 구면 조건 $\sum u_l^2 = \sum v_l^2 = \sum w_l^2$ 아래 항등식
    $$
    \sum_l \alpha\alpha'(u_l - w_l)^2 = (\alpha + \alpha')\sum_l (\alpha u_l^2 + \alpha' w_l^2) - \sum_l \big((\alpha + \alpha')v_l\big)^2 = 0
    $$
    을 적용하면 즉시 $u = v = w \implies e_1 = e_2 = e_3$을 얻는다.
  - 생성원 $g = u(1 + 2^v \cdot 3l_0(s)u_0)$의 거듭제곱 궤도 $T = \{u(-1)g^e : e \in S\}$ 위에서 $\ell = 2$인 경우(법 $3^{\lfloor\log_3 s\rfloor+5}$에서 $4$의 위수 $l_0(s)$ 모순)와 홀수 소수 $\ell > 2$인 경우(법 $2^{s+v}$에서 $(e_2 - e_1)(2j) = (e_3 - e_1)(2i)$를 가중 3항 관계로 바꾸어 $e_1 = e_2 = e_3$ 강제)를 나누어 $\mathrm{Sparse}(s, kt, \Phi_b)$와 밀도 $|\Phi_b| \ge T(s)/\log b$를 증명하는 과정 전체 추적
- **이 절을 마치면 이해 가능한 `main_proof` 범위**:
  - [`main_proof` 제3장](../../main_proof/README.md) **3.1절(3)의 $\Phi_b, \kappa(\tau)$ 정의** 및 **3.2절 정리 3.1 증명(1)과 (2) 전체**(다섯 가지 척도 부등식 $10^{12}C_0(P) \le \log\log b$, $(\log b)^{100} \le x \ll x_1 \ll b$ 검산 포함)를 완벽히 이해할 수 있다.

---

## 2. 짧은 구간의 지겔-발피시 정리와 허용 데이터 조립 완료

- **도입 동기 및 직관**: 주레벨 $M = p_0 p_1$과 레벨 소수 $N$을 만들려면, 법 $q_2^2 = (q_0 d)^{2(s+6)}$으로 나누어 $1$이 남는 소수가 정확히 우리가 지정한 좁은 크기 구간($[b^{10}, b^{11}]$ 및 $\log N \in [\log N_-, \log N_- + \sqrt{\log b}]$) 안에 들어 있어야 한다. 법 $q_2^2$도 $x$와 함께 커지는데 과연 이런 소수가 항상 존재할까? $q_2^2$의 크기에 비해 목표 수 $\exp(W^6) \approx b$가 **이중 지수적으로 훨씬 거대하게** 설계되어 있기 때문에 지겔-발피시 정리가 여유롭게 작동한다.
- **설명할 핵심 개념**:
  - 3단계 척도 $x \ll x_1 \approx \exp(x^{\varepsilon/6}) \ll b \approx \exp(x^\varepsilon)$ 사이의 압도적인 격차가 왜 법 $q_2^2 \le W^n = (\log b)^{n/6}$을 구간 위치의 로그 척도 $U$에 대한 다항식 범위 안에 가두어 주는지 척도 감각 해설
- **다룰 정리 및 보조정리**:
  - **짧은 구간에서의 지겔-발피시 정리(Siegel–Walfisz theorem)** (Siegel 1935, Walfisz 1936 — [`appendix/01`](../../appendix/01_analytic_theorems/README.md) 연계): 고정된 지수 $n$에 대하여 충분히 큰 $W$에서 로그 척도 구간 $[U, U + W] \subset [W, W^{n+7}]$마다 법 $q_2^2 \le W^n$에 대해 $p \equiv 1 \pmod{q_2^2}$ ($\log p \in [U, U + W]$)인 소수 $p$가 존재한다
- **이 절을 마치면 이해 가능한 `main_proof` 범위**:
  - [`main_proof` 제3장](../../main_proof/README.md) **3.2절 정리 3.1(허용 데이터의 존재성) 증명(1)~(3) 전 과정을** 처음부터 끝까지 완전히 읽고 이해할 수 있다.
