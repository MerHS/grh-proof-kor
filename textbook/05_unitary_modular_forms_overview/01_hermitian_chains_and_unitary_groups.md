# 01. 에르미트 공간 사슬($X_j, Y_j$)과 유니타리 군, 합동 레벨

> **상태**: 초안 설계 (Draft Blueprint) — 추후 본문 집필 시 아래 절별 구성을 바탕으로 동기·직관적 비유·수식 전개를 완전히 서술한다.
> **상위 목차**: [`textbook/05_unitary_modular_forms_overview/`](./README.md) | **선수 단원**: [`00_bridge/04`단원](../00_bridge/04_linear_algebra_and_hermitian_spaces.md), [`03_algebraic_number_theory/`](../03_algebraic_number_theory/README.md) | **다음 단원**: [`02_algebraic_modular_forms_and_poincare.md`](./02_algebraic_modular_forms_and_poincare.md)

## 단원 개요

제3.1절 후반부에는 $X_0 \to \dots \to X_m$, $Y_0 \to \dots \to Y_m$, $W_j$, $V_j$라는 네 종류의 에르미트 공간들과 유니타리 군 $U(X_0), U(Y_0)$가 등장한다. 처음 보면 복잡해 보이는 이 공간들은 사실 **부정부호 공간에서 출발해 한 계단씩 쌍곡 평면을 깎아내며 정부호 공간으로 착륙하는 사다리 구조이다.** 본 단원에서는 이 기하학적 사다리의 구조와 합동 레벨 조건($M, N$)의 역할을 명쾌하게 시각화한다.

---

## 1. 에르미트 공간과 쌍곡 평면, 평행하는 두 사슬($X_j$와 $Y_j$)

- **도입 동기 및 직관**: 구면(완전 정부호 공간) 위의 함수는 유한차원 벡터처럼 다루기 아주 쉽지만, 스펙트럼 큰 체와 갈루아 표현의 다리를 놓으려면 쌍곡 공간(부정부호 공간)을 거쳐야만 한다. 그래서 증명에서는 위쪽에는 다루기 쉬운 **완전 정부호 사슬** $X_0 \to \dots \to X_m$을 깔고, 아래쪽에는 **부정부호에서 출발해 마지막 $m$번째 칸에서 완전 정부호 $Y_m \subset X_m$으로 합류하는 사슬** $Y_0 \to \dots \to Y_m$을 나란히 놓아 두 사슬을 시소처럼 연결한다.
- **설명할 핵심 개념**:
  - CM 확장 $E / E^+$ 위의 에르미트 공간과 대칭군인 **유니타리 군(Unitary group)** $U(V) = \{g \in GL(V) : \langle gv, gw \rangle = \langle v, w \rangle\}$
  - 부호수 $(1, 1)$을 갖는 기본 블록인 **쌍곡 평면(Hyperbolic plane)** $H$ (그람 행렬 $\begin{pmatrix} 0 & 1 \\ 1 & 0 \end{pmatrix}$ 또는 $\operatorname{diag}(1, -1)$)
  - 네 공간 가족의 계수(Rank)와 부호수 지도(Table 3.1 연계):
    - 상단 완전 정부호 사슬 $X_0 \to \dots \to X_m$: $\operatorname{rk} X_j = n_j = k + j(t + 1)$
    - 하단 목표 사슬 $Y_0 \to \dots \to Y_m$: $\operatorname{rk} Y_j = r + jt$, 여기서 $Y_0 = X_0 \perp H^{\oplus (m-2)/2} \perp \langle -N \rangle$로 출발하여 매 단계 부정부호 차원을 하나씩 줄여 종착역 $Y_m \subset X_m$에서는 완전 정부호가 됨.
    - 보조 대각 공간 $W_j$ (계수 $r$) 및 단일 단계 완전 정부호 목표 공간 $V_j$ (계수 $r + t = 6r$)
- **다룰 정리 및 보조정리**:
  - 매개변수 호환성 확인: $m = 2^{e_1+1}$ (짝수), $r = 3^{e_2+1}$ (홀수), $k = r + 1 - m$ (짝수), $t = 5r$ (홀수)일 때 $\operatorname{rk} Y_0 = k + (m - 2) + 1 = r$ 및 $\operatorname{rk} X_m - \operatorname{rk} Y_m = (k + mt + m) - (r + mt) = 1$ (종착역에서 정확히 여차원 $1$ 부분공간 제한 $X_m \to Y_m$이 일어남)
- **이 절을 마치면 이해 가능한 `main_proof` 범위**:
  - [`main_proof` 제3장](../../main_proof/README.md) **3.1절(3)의 에르미트 공간 사슬 정의와 Table 3.1 전체**, 그리고 [`main_proof` 제5장](../../main_proof/README.md) 5.2절 도입부의 사슬 계수 관계($s_j = m - 1 - j$, $s_m = 0$)를 명확히 이해할 수 있다.

---

## 2. 아델 몫공간, 주레벨 $M$의 자유 작용, 레벨 소수 $N$의 분기 역할

- **도입 동기 및 직관**: 정수 격자의 대칭군에는 $-1$이나 단위근 $\zeta_{q_1}$처럼 격자를 제자리에 고정시키는 유한 개의 회전 대칭(안정자군)이 있다. 하지만 소수 $p_0, p_1 \ge b^{10}$에 대해 '법 $M = p_0 p_1$으로 항등행렬과 합동인 행렬만 허용한다(주레벨 합동 부분군)'는 제약을 걸면, $1 \neq \zeta \equiv 1 \pmod{p_0}$가 불가능해져 모든 비자명 안정자군이 사라지고 격자 동치류들이 아무런 분모 방해 없이 깨끗하게 분리된다.
- **설명할 핵심 개념**:
  - 유한 자리와 무한 자리를 묶은 아델 군의 이중 잉여류(Double coset) 몫공간 개념 소개
  - 주레벨 $M = p_0 p_1$에서의 합동 부분군 $J_M$과 유한 몫군 $\mathfrak{G} = K_0 / J_M$
  - 레벨 소수 $\pi_N$ ($\pi_N \bar{\pi}_N = N$)에서의 합동 조건(마지막 행 $\equiv (0, \dots, 0, 1) \pmod{\pi_N}$)과 **분기 부분공간(Ramified subspace)** $V_X^{\mathrm{ram}} \subset V_X$ ($\pi_N$ 위의 자리들에서 팽창 평균이 $0$이 되는 형식들 — 제5.2절 시소 항등식에서 비콤팩트 적분이 유한 합으로 붕괴하게 만드는 안전장치)
- **다룰 정리 및 보조정리**:
  - **자유 레벨(Free level) 안정자 소멸 보조정리**: 유한 차수 단위근 $\zeta \in \mu(E) = \langle \zeta_{q_1} \rangle$이 주레벨 소수 $p_0 > q_1 + 1$ 위에서 $\zeta \equiv 1 \pmod{\mathfrak{p}_0}$을 만족하면, 원분 다항식 판별식 성질(또는 노름 크기 $|N(\zeta - 1)| < p_0$)에 의해 반드시 $\zeta = 1$이다. 따라서 주레벨 합동 부분군은 완전 정부호 격자 류들 위에 자유롭게(Trivial stabilizer) 작용한다.
- **이 절을 마치면 이해 가능한 `main_proof` 범위**:
  - [`main_proof` 제3장](../../main_proof/README.md) 3.1절(3)의 $V_X, V_X^{\mathrm{ram}}, \mathfrak{G}$ 정의와, [`main_proof` 제4장](../../main_proof/README.md) 4.1절 말미에서 왜 $U(Y_m)$ 위의 주레벨 부분군이 모든 이중 잉여류 안정자군을 자명하게 만들어 적분 내적 공리를 자동 충족하는지 이해할 수 있다.
