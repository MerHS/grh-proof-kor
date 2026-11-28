# 01. CM 타원곡선, 형식군 프로베니우스 합동, 차울라-셀베르그 주기 $\Omega$

> **상태**: 초안 설계 (Draft Blueprint) — 추후 본문 집필 시 아래 절별 구성을 바탕으로 동기·직관적 비유·수식 전개를 완전히 서술한다.
> **상위 목차**: [`textbook/06_cm_theta_and_seesaw/`](./README.md) | **선수 단원**: [`03_algebraic_number_theory/02`단원](../03_algebraic_number_theory/02_ideals_splitting_and_class_group.md), [`04_padic_and_adelic_heights/01`단원](../04_padic_and_adelic_heights/01_padic_numbers_and_valuations.md) | **다음 단원**: [`02_weil_representation_and_seesaw.md`](./02_weil_representation_and_seesaw.md)

## 단원 개요

제5장(정리 A)과 제7장(정리 C) 양쪽 모두에 소수 거듭제곱 합 $s_{\mathrm{fin}}$과 감마·로그 도함수 상수 $s_\infty$를 동시에 공급하는 원천 발전소가 바로 **복소곱셈(CM) 타원곡선 위의 세타 함수이다.** 왜 비분해 소수 $p$ ($\chi_K(p) \neq 1$)에서만 세타 함수의 고계 미분 계수들이 높은 거듭제곱의 $p$로 저절로 나누어떨어지는지, 그 형식군 합동 원리와 12-복사본 정밀성을 해부한다.

---

## 1. CM 타원곡선과 형식군 프로베니우스 합동, 테일러 제트 가분성

- **도입 동기 및 직관**: 보통의 매끄러운 함수 $f(z)$를 $n$번 미분한 계수 $n![z^n]f$는 기껏해야 $n!$만큼의 소인수만 갖는다. 그러나 허수 이차체 $K$의 복소곱셈 대칭을 지닌 타원곡선의 세타 함수는 비분해 소수 $p$에서 **프로베니우스 거듭제곱 합동** $\theta(\pi_p z) \equiv \theta(z)^{q_p} \pmod{\pi_p}$라는 대수적 공명을 일으켜, 고차 도함수들이 $n!$을 훨씬 뛰어넘는 추가적인 $p$-진 가분성 이득을 쏟아낸다.
- **설명할 핵심 개념**:
  - 복소 평면 격자 도넛으로서의 **타원곡선(Elliptic curve)**, 평행이동된 바이어슈트라스 좌표 $x(z) = \wp(z + t) - \wp(t)$ (형식군 매개변수 $T(z)$와 구별되는 좌표계)
  - $\mathcal{O}_K$-작용을 갖는 **복소곱셈(Complex Multiplication, CM)** 과 원점 근방의 멱급수 군 법칙인 **형식군(Formal group)**
  - 비분해 소수 $p \nmid q_1$ ($\chi_K(p) \neq 1$)에서의 프로베니우스 합동 $\theta(\pi_p z) \equiv \theta(z)^{q_p} \pmod{\pi_p}$, 국소 척도 $\varpi$ 아래 평탄 저차항을 벗겨 낸 결합 정규형 $F(\varpi z) = W(z)\exp(c_\varpi \Xi(z))$ ($c_\varpi := \varpi^{p+1}/p$, 이차 쌍 결합 $\Gamma_e(\tau; z) = \sum_i z_{\tau,i}^{p^e} z_{(-p^e)\tau, i}$)
  - 목표 영 다이어그램(Young diagram)의 높이 $1$ 열 개수 $a_\tau$, 나머지 낮은 열 상자 수 $l_\tau$, 그리고 예측 가분성 차수 $\mathrm{div}_p(a, l, a')$
- **다룰 정리 및 보조정리**:
  - **CM 형식군 합동 정규형과 슈어 제트 가분성 경계(명제 5.1)** (Shimura 1976, Katz 1978/1981, Bannai–Kobayashi 2010 — [`appendix/03`](../../appendix/03_automorphic_and_theta_theorems/README.md) 연계):
    1. 비활성 소수($\chi_K(p) = -1$, 초특이 환원)에서 3항 선형 점화식을 통한 단원 성질 $\|[z^{p-1}]x(z)\|_p = 1$ 및 홀수 $e \ge 1$만 살아남는 차분 방정식 구조(분기 소수 $p = d$에서는 모든 $e \ge 0$ 흡수).
    2. 파르세발 직교 분해에 의해 독립 변수 거듭제곱 합이 $\tau$와 $(-p^e)\tau$ 사이의 교차 결합 $\Gamma_e(\tau; z)$로 재편되는 다변수 정규형.
    3. [`04_padic_and_adelic_heights/02`단원](../04_padic_and_adelic_heights/02_modules_colength_and_smith_form.md)의 유계 분모 소거와 [`04_padic_and_adelic_heights/01`단원](../04_padic_and_adelic_heights/01_padic_numbers_and_valuations.md)의 르장드르 팩토리얼 부치 $\|m!\|_p \approx p^{-m/(p-1)}$ 균형을 맞춰 모든 슈어 행렬 성분의 $p$-진 크기를 $p^{-\mathrm{div}_p(a,l,a') + f N_0^3(1 + \log_p\max(B,1))}$ 이하로 제한하는 증명 스케치.
- **이 절을 마치면 이해 가능한 `main_proof` 범위**:
  - [`main_proof` 제5장](../../main_proof/README.md) **5.1절 도입부 및 명제 5.1 전체를** 이해할 수 있다.

---

## 2. 조밀 프레임, 차울라-셀베르그 진공 데이터 $\theta^\circ$, 12-복사본 부치 정밀성

- **도입 동기 및 직관**: 앞 절이 "$p$-진 가분성이 최소한 이만큼은 나온다(상계)"를 주었다면, 제7장의 하계를 만들려면 거꾸로 "가분성이 그보다 더 많이 나오지는 않는다(하계/정밀성)"는 보장도 함께 필요하다. 라그랑주의 네 제곱수 정리로 만든 $6$개 벡터로 이차 교차 간섭을 지우고, **베렌트 희소성으로** 자리 충돌을 최대 한 쌍으로 묶어 $12$개 복사본 위에서 정확한 등호급 하계를 달성한다.
- **설명할 핵심 개념**:
  - 분수 아이디얼 격자 $\mathfrak{a}_0$ 안의 총길이 $M = p_0 p_1$인 **조밀 프레임(Tight frame)** 과 동시 단원 선형형식 조건
  - 주기 상수 $\Omega = \exp\left(\gamma - \operatorname{Re}\frac{L'}{L}(1, \chi_K)\right)\frac{2\pi}{\mathrm{rd}_E}$로 정규화한 대역 적분 진공 데이터 $\theta^\circ$
  - 총 이론적 부치 합 $S_p = \sum_{\sigma \in \Phi} v(\pi_p)\sum_{e \in I_p^+}\left(\frac{\kappa(\sigma)}{p^e} - \kappa(-p^e\sigma)\right)_+$와 12-복사본 최소 테일러 부치 $v_{12}(\ell)$
- **다룰 정리 및 보조정리**:
  - **차울라-셀베르그 주기 공식(Chowla–Selberg formula)** 과 진공 데이터 적분성(명제 5.2(1)–(2)) (Selberg–Chowla 1967 — [`appendix/03`](../../appendix/03_automorphic_and_theta_theorems/README.md) 연계): 왜 허수 이차체 타원곡선의 실수 주기가 정확히 $\gamma - \operatorname{Re}\frac{L'}{L}(1, \chi_K)$(제2.1절의 상수 $-1 - c_1$)를 품고 있어서 나중에 제5.4절에서 해석적 상수 $c_1$을 감쪽같이 지워 주는지 그 산술적 기원을 설명한다.
  - **카츠 미분 가분성 극한 및 12-복사본 정밀성(명제 5.2(3))**: 페케테 보조정리(열가법 수열의 극한), $\mathbb{Z}_p$ 위 네 제곱수 합을 이용한 $\sum_{c=0}^5 \delta_c^2 = 0$ ($\delta_0 = 1$) 치환, 그리고 [`03_algebraic_number_theory/03`단원](../03_algebraic_number_theory/03_behrend_sets_and_siegel_walfisz.md)의 $\Phi_b$ 베렌트 희소성(각 자리가 최대 하나의 수반 자리 $(-p^e)\tau$와만 가깝게 만날 수 있음)을 결합하여 $v_p(\ell!) + v_{12}(\ell) \le S_p + 2\sum_\tau v_p(B_\tau)$를 달성하는 명시적 시험 데이터의 존재성을 보인다.
- **이 절을 마치면 이해 가능한 `main_proof` 범위**:
  - [`main_proof` 제5장](../../main_proof/README.md) **5.1절 전체(명제 5.1 ~ 명제 5.2 증명 끝까지)** 와, [`main_proof` 제7장](../../main_proof/README.md) 7.2절 정리 7.2(4) 증명에서 12-복사본 정밀 하계가 $+\sum_\sigma s_{\mathrm{fin}}(\kappa(\sigma), \sigma)$를 높이에 주입하는 원리를 이해할 수 있다.
