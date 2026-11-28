# 02. 바일 표현과 쿠들라의 반복 시소 항등식(Iterated Seesaw Identity)

> **상태**: 초안 설계 (Draft Blueprint) — 추후 본문 집필 시 아래 절별 구성을 바탕으로 동기·직관적 비유·수식 전개를 완전히 서술한다.
> **상위 목차**: [`textbook/06_cm_theta_and_seesaw/`](./README.md) | **이전 단원**: [`01_cm_elliptic_curves_and_formal_groups.md`](./01_cm_elliptic_curves_and_formal_groups.md) | **선수 단원**: [`05_unitary_modular_forms_overview/01`단원](../05_unitary_modular_forms_overview/01_hermitian_chains_and_unitary_groups.md) | **다음 단원**: [`03_hecke_operators_and_stepanov_schur.md`](./03_hecke_operators_and_stepanov_schur.md)

## 단원 개요

원천 형식 $\varphi \in V_X^{\mathrm{ram}}$에 푸앵카레 급수 $\mathcal{P}$를 씌워 부정부호 군 $U(Y_0)$로 보낸 뒤, 하단 사슬 $Y_0 \to \dots \to Y_m$을 따라 $m$번 세타 리프트한 결과 $\Theta_\vartheta(\mathcal{P}\varphi)$는 중간 단계들이 전부 비콤팩트 부정부호 공간이라 직접 $p$-진 가분성을 재기가 매우 까다롭다. 제5.2절의 **반복 시소 항등식(정리 5.3)은** 적분 순서를 $m$번 연속으로 뒤집어, 이 복잡한 결과를 **처음부터 끝까지 완전 정부호 사슬 $X_0 \to \dots \to X_m$만 따라간 유한 합 리프트** $\widetilde{\Theta}_{\vartheta, \Psi}(\varphi)$와 정확히 일치시킨다.

---

## 1. 바일 표현(Weil Representation)과 단일모듈러 접착 격자 기저

- **도입 동기 및 직관**: 가우스 함수 $e^{-\pi x^2}$이 푸리에 변환 아래 자기 모습을 유지하듯, 슈바르츠 함수 공간 위에는 대칭군 쌍(이중 환원 쌍, Dual reductive pair)이 서로 통하며 작용하는 양자역학적 대칭인 **바일 표현이** 존재한다. 직합 공간 위에서 세타 함수가 텐서곱으로 쪼개지는 성질이 모든 시소 교환의 출발점이다.
- **설명할 핵심 개념**:
  - 하이젠베르크 군과 **바일 표현(Weil representation)** 의 기본 연산 규칙(선형 치환, 푸리에 변환, 이차 위상 곱)
  - 레벨 소수 분해 $N = \pi_N \bar{\pi}_N$에서의 등급 단일모듈러 접착 격자 기저(Graded unimodular gluing lattice bases — 현 길이 $s_j = m - 1 - j$의 홀짝성에 따른 기저 구성)와 2단계 상수항(Two-step constant terms) 추출
- **다룰 정리 및 보조정리**:
  - 접착 격자 그람 행렬의 단일모듈러 가역성 및 합동 레벨 매장(정리 5.3 증명(1))과, 연속 두 단계 $Y_{2i} \to Y_{2i+1} \to Y_{2i+2}$에서 등방 반공간 평균을 취하면 실수 포크(Fock) 평행이동을 걷어 낸 유한 부분이 $\pi_N$-극점을 가진 완전 정부호 2중 리프트 커널과 정확히 일치한다는 항등식(정리 5.3 증명(2))
- **이 절을 마치면 이해 가능한 `main_proof` 범위**:
  - [`main_proof` 제5장](../../main_proof/README.md) 5.2절 도입부의 상단 사슬 리프트 $\widetilde{\Theta}_{\vartheta, \Psi}$ 정의와 정리 5.3 증명(1)~(2)를 이해할 수 있다.

---

## 2. 쿠들라 시소 쌍대성과 $m$단계 이산 절단점 붕괴(정리 5.3)

- **도입 동기 및 직관**: 두 개의 이중 환원 쌍 $(G, H')$와 $(G', H)$ ($G \subset G'$, $H \subset H'$)를 엇갈려 연결한 다이어그램을 시소(Seesaw)라고 부른다. 똑같은 이변수 세타 커널을 두고 $G$-적분과 $H$-적분의 순서만 푸비니 정리로 맞바꾸면, '작은 군에서 유도해 큰 군으로 리프트하기'가 '큰 군으로 먼저 리프트한 뒤 작은 군으로 제한하기'로 마법처럼 뒤집힌다.
- **설명할 핵심 개념**:
  - **시소 쌍대성(Seesaw duality)** (Kudla 1984 — [`appendix/03`](../../appendix/03_automorphic_and_theta_theorems/README.md) 연계) 다이어그램과 수반 하강 연산자(Adjoint downward operator) 전치
  - 유한 절단점 집합(Cut-points) $\Omega_0 \times \dots \times \Omega_{m-1}$과 허용 사슬 데이터(Chain data) $\Psi$ ($\mathrm{Nm}(\vartheta)$ 밖에서 분모 $1$, $\vartheta = 1$에서 계수 절댓값 합 $\le M^{3f m n_m^2}$)
- **다룰 정리 및 보조정리**:
  - **반복 시소 항등식(정리 5.3)**: 종착역 $U(Y_m)$에서의 몫 적분 내적 표현으로부터 단일 단계 리프트 $\Theta_{\vartheta, j}$를 한 층씩 수반 전치하여 바닥까지 내리면 $\mathcal{P}$의 베셀 주기가 흡수되고, 원천 형식이 분기 조건 $\varphi \in V_X^{\mathrm{ram}}$을 만족하기 때문에 비콤팩트 바깥 변수들이 유계 격자 궤도 위에서만 살아남아 **전체 적분이 유한 집합 $\Omega_0 \times \dots \times \Omega_{m-1}$ 위의 가중 합으로 붕괴한다.** 이를 사슬 데이터 $\Psi$로 묶어 비영 상수 $c_{\mathrm{ss}} \in \mathbb{C}^\times$ ($\vartheta, \varphi$에 무관)에 대한 항등식
    $$
    \Theta_\vartheta(\mathcal{P}\varphi) = c_{\mathrm{ss}} \widetilde{\Theta}_{\vartheta, \Psi}(\varphi)
    $$
    를 확립한다.
- **이 절을 마치면 이해 가능한 `main_proof` 범위**:
  - [`main_proof` 제5장](../../main_proof/README.md) **5.2절 전체(정리 5.3의 진술과 증명 끝까지)** 를 완벽히 이해할 수 있다.
