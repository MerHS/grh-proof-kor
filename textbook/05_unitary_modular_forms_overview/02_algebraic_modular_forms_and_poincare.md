# 02. 대수적 보형 형식($V_X, V_Y$), 바일 가중치, 푸앵카레 급수 연산자 $\mathcal{P}_s$

> **상태**: 초안 설계 (Draft Blueprint) — 추후 본문 집필 시 아래 절별 구성을 바탕으로 동기·직관적 비유·수식 전개를 완전히 서술한다.
> **상위 목차**: [`textbook/05_unitary_modular_forms_overview/`](./README.md) | **이전 단원**: [`01_hermitian_chains_and_unitary_groups.md`](./01_hermitian_chains_and_unitary_groups.md) | **다음 단원**: [`03_theta_lifts_and_master_cancellation.md`](./03_theta_lifts_and_master_cancellation.md)

## 단원 개요

'보형 형식(Modular form)'이라는 말을 들으면 흔히 복소 상반평면 위의 난해한 미분방정식과 푸리에 급수를 떠올린다. 그러나 베네딕트 그로스(Benedict Gross, 1999)가 정립한 **완전 정부호 군 위의 대수적 보형 형식은** 유한 개의 격자 대표원마다 다항식(바일 가군) 벡터를 하나씩 적어 놓은 **유한차원 복소 벡터에** 불과하다. 본 단원에서는 원천 공간 $V_X$와 목표 공간 $V_Y$, 그리고 둘을 잇는 다리인 푸앵카레 사상 $\mathcal{P}_s$를 소개한다.

---

## 1. 그로스(Gross)의 대수적 보형 형식과 바일 가군 좌표계

- **도입 동기 및 직관**: 구면처럼 유계이고 콤팩트한 대칭군 $U(X_0)(\mathbb{R})$을 유한 지수의 산술 격자로 나누면 **유한 개의 점(이중 잉여류 집합 $\mathcal{C}$)** 만 남는다. 따라서 그 위의 보형 형식은 무한 급수가 아니라 유한 개의 방 $c \in \mathcal{C}$마다 유한차원 표현 공간 $W_\kappa$의 벡터 $\varphi(c)$를 담아 놓은 유한 길이 배열이다.
- **설명할 핵심 개념**:
  - **대수적 보형 형식(Algebraic modular forms)** (Gross 1999 — [`appendix/03`](../../appendix/03_automorphic_and_theta_theorems/README.md) 연계): 유한 이중 잉여류 대표원 위의 함수 공간과 유리수 양정부호 그람 행렬 $G_0$에 의한 에르미트 내적 $\langle \varphi, \varphi' \rangle = \sum_{c \in \mathcal{C}} \frac{1}{|\Gamma_c|} \langle \varphi(c), \varphi'(c) \rangle_{W_\kappa}$ ([`01`단원](./01_hermitian_chains_and_unitary_groups.md)의 자유 레벨에서는 분모 $|\Gamma_c| = 1$)
  - 무한 자리 $\tau \in \Phi$에서의 최고 가중치 표현인 **바일 가군(Weyl module)** 과 가중치 설정($V_X$는 $\tau \in \Phi_a$에서 가중치 $(a, 0, \dots, 0)$, 그 외 자리에서 $0$; 리프트 지표는 자리별 가중치 $\kappa(\tau) \in \{b, a/x_1\}$와 간극 $\Delta = 2r^8$ 이동을 가짐)
  - 모든 $\ell$-진 매장 $\iota \mid \ell$에서 바일 좌표가 $\mathcal{O}_\iota$에 속하는 **적분 원천 형식(Integral source forms)** $V_X^{\mathrm{int}} \subset V_X^{\mathrm{ram}}$
- **다룰 정리 및 보조정리**:
  - 바일 좌표 유리수 내적과 복소 자기동형사상 $\sigma \in \operatorname{Aut}(\mathbb{C})$ 켤레 작용: 바일 기저에서 내적 행렬 $G_0 \in M_{d_0}(\mathbb{Q})$가 유리수 성분이므로 $\sigma \in \operatorname{Aut}(\mathbb{C})$를 취해도 $G_0$는 변하지 않고 좌표에만 $\sigma$가 걸려 제3.3절의 켤레 노름 제곱 $\|\Theta_1 v\|_\sigma^2$ 공리를 정확히 만족한다.
- **이 절을 마치면 이해 가능한 `main_proof` 범위**:
  - [`main_proof` 제4장](../../main_proof/README.md) 4.1절 마지막 문단의 바일 값 좌표(Weyl-value coordinates) 내적 구조와 4.2절의 적분 부분집합 $V_X^{\mathrm{int}}$ 정의를 완전히 이해할 수 있다.

---

## 2. 푸앵카레 급수 연산자 $\mathcal{P}_s$, 좋은 형식 공간 $V_Y$, 역이득 인자 $c_B$

- **도입 동기 및 직관**: 원천 공간 $V_X^{\mathrm{ram}}$은 작은 정부호 공간 위에 살아서 다루기 쉽고 짧은 적분 기저가 풍부하지만, 목표 공간 $V_Y$는 큰 부정부호 공간 $U(Y_0)$ 위에 살고 있다. 작은 공간의 함수에 부분군 밖의 방향들로 빠르게 감쇠하는 파동 패킷(베셀 커널)을 붙여 전체 격자군으로 평균 낸 **푸앵카레 급수** $\mathcal{P}$가 원천 벡터들을 목표 공간 $V_Y$ 한복판으로 투사해 준다.
- **설명할 핵심 개념**:
  - **푸앵카레 급수 연산자(Poincaré series operator)** $\mathcal{P} : V_X \to \mathcal{A}(U(Y_0))$, 유한 몫군 원소 $s \in \mathfrak{G}$에 의한 평행이동, 그리고 좋은 형식 중심 멱등원 $e_0 \in \mathbb{C}[\mathfrak{G}]$를 곱해 잘라낸 **목표 좋은 형식 공간(Target space of good forms)** $V_Y$ ($d_T := \dim_{\mathbb{C}} V_Y$)
  - 소수 $l$에서의 **국소 $l$-진 리프팅 이득(Local $l$-adic lifting gain)** $\gamma_l \ge 0$ (제4.2절 식):
    $$
    \gamma_l := \frac{m}{2\log l}\left(\sum_{\tau \in \Phi_a}\sum_{e \ge 1}\Lambda_K(l^e)\left(\frac{a}{l^e} - \kappa(-l^e\tau)\right)_+ + k\sum_{\sigma \in \Phi}\sum_{e \ge 1}\Lambda_K(l^e)\left(\frac{\kappa(\sigma)}{l^e} - \kappa(-l^e\sigma)\right)_+\right)
    $$
  - 정수 지수 $g_\ell := \lfloor \gamma_\ell - \mathrm{err}(\ell) \rfloor$로 만든 유리수 스칼라 **역이득 인자(Inverse gain factor)** $c_B := \prod_{\ell \in \mathcal{S}_{\mathrm{ns}} \cup \{N\}} \ell^{-g_\ell} \in \mathbb{Q}_{>0}$와 정규화된 푸앵카레 사상 $\mathcal{P}_s(\varphi) := c_B |\mathfrak{G}| e_0 s(\mathcal{P}(c_{\mathrm{ss}}^{-1}\varphi))$
- **다룰 정리 및 보조정리**:
  - 큰 소수에서의 이득 소멸 확인: $\chi_K(l) = 1$이면 $\Lambda_K(l^e) = 0$이고, $l \ge x_1$이면 모든 $e \ge 1$에서 $a/l^e \le a/x_1 \le \kappa(\cdot)$ 및 $\kappa(\sigma)/l^e \le b/x_1 < a/x_1 \le \kappa(\cdot)$이므로 양의 부분 $(\cdot)_+$가 모두 $0$이 되어 $\gamma_l = 0$이다. 특히 척도 부등식 $N \ge b^{101} > x_1$에 의해 레벨 소수에서 무조건 $\gamma_N = 0$이다.
  - 왜 유리수 $c_B \approx \prod \ell^{-\gamma_\ell} < 1$을 곱하는가?: 제5장에서 리프트된 벡터의 $\ell$-진 노름이 $\ell^{-\gamma_\ell}$만큼 작아지므로(즉 $\ell^{\gamma_\ell}$로 나누어떨어지므로), 분수 $c_B$를 곱해 그 $\ell^{\gamma_\ell}$ 인자를 나누어 내어도 여전히 $\ell$-진 적분성($\le 1$)은 깨지지 않으면서, **아르키메데스(복소수) 크기 제곱은 $c_B^2 \approx \exp(-2\sum \gamma_p \log p)$배만큼 확 줄어드는 마법이** 일어난다.
- **이 절을 마치면 이해 가능한 `main_proof` 범위**:
  - [`main_proof` 제4장](../../main_proof/README.md) **4.2절 도입부 전체**($\mathcal{E}, \mathcal{L}, I_0, \gamma_l, c_B, \mathcal{P}_s^{(0)}, \mathcal{P}_s$의 정의와 $\gamma_N = 0$ 확인, 그리고 왜 $c_B$ 정규화가 복소 노름 감소와 $\ell$-진 적분성 보존을 동시에 달성하는지)를 완벽히 이해할 수 있다.
