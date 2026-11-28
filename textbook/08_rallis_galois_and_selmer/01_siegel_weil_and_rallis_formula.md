# 01. 지겔-바일 교환 공식, 랄리스 내적 공식, 가짜 리프트와 비교 연산자

> **상태**: 초안 설계 (Draft Blueprint) — 추후 본문 집필 시 아래 절별 구성을 바탕으로 동기·직관적 비유·수식 전개를 완전히 서술한다.
> **상위 목차**: [`textbook/08_rallis_galois_and_selmer/`](./README.md) | **선수 단원**: [`05_unitary_modular_forms_overview/03`단원](../05_unitary_modular_forms_overview/03_theta_lifts_and_master_cancellation.md), [`06_cm_theta_and_seesaw/01`단원](../06_cm_theta_and_seesaw/01_cm_elliptic_curves_and_formal_groups.md) | **다음 단원**: [`02_galois_representations_and_congruences.md`](./02_galois_representations_and_congruences.md)

## 단원 개요

제7장(정리 C)은 비틀린 격자 곱 공식(정리 3.4)에 넣을 **사슬 부피 비의 아델 높이 상계** $\mathrm{ht}(Z_{\mathrm{ch}}(1)/Z_{\mathrm{ch}}(\theta\iota)) \le d_T(b + \mathcal{L} - \mathcal{M})$을 증명한다(여기서 $-\mathcal{M}$이라는 거대한 음수 높이가 바로 제4장의 하계 $+\mathcal{M}$으로 뒤집혀 나오는 원천이다). 본 단원에서는 7.1~7.2절에 해당하는 보형 쪽 기계 장치 — $m$단계 사슬 부피를 $1$단계 부피들의 곱으로 쪼개는 **지겔-바일 교환 공식과**, 가짜 리프트를 걸러내고 $-\mathrm{dir}$을 주입하는 **비교 연산자와 랄리스 공식을** 다룬다.

---

## 1. 지겔-바일 교환 정사각형 항등식과 사슬 행렬식 인수분해(정리 7.1)

- **도입 동기 및 직관**: $m$번 합성한 선형사상 $\Theta_\vartheta = \Theta_m \circ \dots \circ \Theta_1$은 중간 공간들이 정사각 동형이 아니라 차원이 계속 커지는 직사각 단사 사상들이기 때문에, 원래는 $\det(\Theta_\vartheta^* \Theta_\vartheta)$가 각 단계 행렬식의 곱으로 그냥 쪼개지지 않는다. 그러나 **지겔-바일 교환 정사각형 항등식을** 쓰면 두 단계의 순서를 바꿀 때마다 $L$-함수 비율 스칼라 $R_{i,j}(\vartheta)$만 톡 튀어나오면서 삼각 배열 전체가 단일 단계 행렬식 $Z_j(\vartheta)$들의 곱으로 기적처럼 인수분해된다.
- **설명할 핵심 개념**:
  - **정칙화 지겔-바일 공식(Regularized Siegel–Weil formula)** 및 **랄리스 내적 공식(Rallis inner-product formula)** (Weil 1965, Rallis 1984, Kudla–Rallis 1994, Gan–Qiu–Takeda 2014 — [`appendix/03`](../../appendix/03_automorphic_and_theta_theorems/README.md) 연계): 세타 리프트된 형식의 내적이 기저 공간 위의 랄리스 연산자 $\mathcal{R}$과 헤케 $L$-함수 특수값의 곱으로 주어지는 원리
  - 직합 공간 $W = U_1 \oplus U_2$ 위에서 위쪽 경로 $U_1 \to A \to U_2$와 아래쪽 경로 $U_1 \to A' \to U_2$를 잇는 법-매칭 교환 정사각형 항등식(정리 7.1(1))
- **다룰 정리 및 보조정리**:
  - **사슬 행렬식 곱셈 인수분해(정리 7.1(2))**: 절대 바일 수렴 영역($6r > 2r$)에서 $Z_j(\vartheta) = (A_j c_Q)^{d_T}\det(\mathcal{R}_{\mathrm{good}}(Y_0, \vartheta^j, j))$를 확보한 뒤, 삼각 배열에서 교차 전치 리프트들을 교환 정사각형으로 첫째 열까지 밀어내면 $\Theta_\vartheta^* \Theta_\vartheta = (c(\vartheta)c_Q^m)\prod_{j=1}^m \mathcal{R}_{\mathrm{good}}(Y_0, \vartheta^j, j)$가 되어 랄리스 행렬식과 $c_Q^{m d_T}$가 통째로 약분되고
    $$
    \frac{Z_{\mathrm{ch}}(1)}{Z_{\mathrm{ch}}(\vartheta)} = \left(\mathrm{Nm}(\vartheta)^{e/2}\prod_{1 \le i < j \le m} R_{i,j}(\vartheta)\right)^{-d_T} \prod_{j=1}^m \frac{Z_j(1)}{Z_j(\vartheta)}
    $$
    로 인수분해된다.
  - **보조 완비 기저의 존재성(정리 7.1(3))**: 깊은 합동 레벨 $J(\pi_M^{\lfloor b \rfloor})$을 가진 대칭공간에서 출발해 $m \times m$ 격자의 단조 경로를 따라 주기를 교환 이동시킴으로써, 정리 C 완결 시 부족한 $n' = d_T - n \le \frac{4}{b^2}d_T$개의 축을 메워 줄 짧은 보조 기저 $z$들이 $V_Y$ 전체를 생성함을 보인다.
- **이 절을 마치면 이해 가능한 `main_proof` 범위**:
  - [`main_proof` 제7장](../../main_proof/README.md) **7.1절 전체(정리 7.1 진술과 증명 끝까지)** 를 이해할 수 있다.

---

## 2. 단일 단계 비교 연산자 $U_\vartheta$, 가짜 리프트 소거, $-\mathrm{dir}$ 주입(정리 7.2)

- **도입 동기 및 직관**: 1단계 목표 공간 $V_j$ 안에는 진짜 세타 리프트 이미지 밖에도 같은 헤케 다항식에 의해 소멸하는 **가짜 리프트(False lifts)** 가 도사리고 있다. 만약 비교 연산자 $U_\vartheta$가 참 리프트를 가짜 리프트 쪽으로 섞어 버리면 행렬식 공식이 깨지는데, 깊은 레벨 부분공간 $V^\circ$와의 접착 사상으로 만든 $U_\vartheta = n_{\mathrm{Aut}}\mathrm{hk}^2 \mathcal{G}_j(\vartheta)\mathcal{G}_j(\vartheta)^*$는 쌍곡 평면 강하 소멸 덕분에 참 리프트 위에서 **가짜 리프트와 자동으로 수직($0$ 내적)** 이 된다.
- **설명할 핵심 개념**:
  - 직합 분해 $V_j = V'' \oplus V^\circ$, 훅 길이 곱(Hook-length product) $\mathrm{hk}$와 자기동형 배수 $n_{\mathrm{Aut}}$, **비교 연산자(Comparison operator)** $U_\vartheta$와 **가짜 리프트(False lifts)** 정의
  - 단일 방향 주 차이 $\mathrm{dir} := \sum_{\tau \in \Phi}(s_\infty(\kappa(\tau)) - s_{\mathrm{fin}}(\kappa(\tau), \tau))$ ($\mathcal{M} = mk\cdot\mathrm{dir}$) 및 분모 예산 $\mathcal{B}_{\mathrm{den}} := \frac{\mathcal{E}}{mk}$
- **다룰 정리 및 보조정리**:
  - **가짜 리프트 직교 소거 및 단일 단계 높이 상계(정리 7.2)**:
    1. 바일 가군 조밀 프레임 전개로 $U_\vartheta$의 $\ell$-진 적분성($\ell \nmid \mathrm{Nm}(\vartheta)$)과 $U_1$ 노름 증폭 상계 확보(정리 7.2(1)).
    2. 쌍곡 평면 귀납 상승과 등방 영-모드 소거로 모든 가짜 리프트의 $U(V^\circ)$ 주기가 소멸하여 참 리프트 상 $U_\vartheta z$와 직교함 증명(정리 7.2(2)).
    3. 교환 공식 3회 적용으로 항등식 $\frac{Z_j(1)}{Z_j(\vartheta)} = \frac{\det(\operatorname{pr} U_\vartheta)}{\det(\operatorname{pr} U_1)} \cdot \left(\frac{\mathcal{L}_j(\vartheta)}{\mathcal{L}_j(1)}\right)^{-d_T}$ 도출(정리 7.2(3)).
    4. 임계 $L$-값 곱을 $k/2$개 주 쌍과 $5m$개 분기 쌍으로 쪼개고, 각 주 쌍마다 계수 $1$ 세타 리프트 $\varphi_\vartheta$의 랄리스 4인자 분해를 적용하면 첫째 인자 $\|\varphi_1\|^2$에서 $-\sum s_\infty$가, 넷째 인자(12-복사본 정밀 시험 형식 [`06_cm_theta_and_seesaw/01`단원](../06_cm_theta_and_seesaw/01_cm_elliptic_curves_and_formal_groups.md))에서 $+\sum s_{\mathrm{fin}}$이 나와 **정확히 $-k\cdot\mathrm{dir}$이 높이에 박히는 과정(정리 7.2(4))**.
- **이 절을 마치면 이해 가능한 `main_proof` 범위**:
  - [`main_proof` 제7장](../../main_proof/README.md) **7.2절 전체(정리 7.2 진술과 증명 끝까지)** 를 완벽히 이해할 수 있다.
