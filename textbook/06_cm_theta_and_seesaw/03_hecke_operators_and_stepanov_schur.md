# 03. 유한체 슈어-바일 쌍대성, 스테파노프 보조정리, 헤케 연산자 초등인자

> **상태**: 초안 설계 (Draft Blueprint) — 추후 본문 집필 시 아래 절별 구성을 바탕으로 동기·직관적 비유·수식 전개를 완전히 서술한다.
> **상위 목차**: [`textbook/06_cm_theta_and_seesaw/`](./README.md) | **이전 단원**: [`02_weil_representation_and_seesaw.md`](./02_weil_representation_and_seesaw.md) | **다음 파트**: [`07_spectral_and_large_sieve/`](../07_spectral_and_large_sieve/README.md)

## 단원 개요

이 단원에서는 제5장의 마지막 두 고비인 **예외적 소수에서의 헤케 초등인자 제어(5.3절)** 와 **아르키메데스 주 높이 상쇄(5.4절)** 를 넘어 **정리 A 전체의 증명을 완결한다.** 작은 비분해 소수에서 자리 이동 $(-p^e)$가 다시 $\Phi_a$로 충돌해 들어올 때 생기는 가분성 손실을 척도화된 헤케 연산자 $Y^m$이 어떻게 메워 주는지, 그리고 레벨 소수 크기 조건 $N \ge N_-$이 어떻게 거대 지수항을 지워 주는지 살펴본다.

---

## 1. 예외적 소수와 스테파노프-슈어-피에리 초등인자 정리(정리 5.4 ~ 5.5)

- **도입 동기 및 직관**: [`01`단원](./01_cm_elliptic_curves_and_formal_groups.md)의 제트 가분성 공식 $(a_\tau / p^e - a_{(-p^e)\tau})_+$에서 만약 $(-p^e)\tau$가 다시 큰 가중치 집합 $\Phi_a$로 떨어지면 음수 항 $-a_{(-p^e)\tau}$ 때문에 이득이 깎인다. 특히 $-p \bmod q_0$의 위수 $o_0(p)$가 홀수이고 작은 **예외적 소수에서는** 이런 충돌이 반복될 수 있는데, 미리 원천 공간에 적분 척도화 헤케 연산자 $Y^m$을 걸어 높은 결함(High-defect) 방향들을 청소해 두면 공길이 손실은 아주 작게 유지한 채 가분성 이득 $\gamma_p$를 온전히 회수할 수 있다.
- **설명할 핵심 개념**:
  - **예외적 소수(Exceptional primes)** 조건($\chi_K(p) = -1$, $p \not\equiv \pm 1 \pmod m$, 홀수 위수 $o_0(p) \le \lceil \log_p m \rceil$)과 표시된 소 아이디얼 집합 $\Lambda$, 척도화 헤케 연산자 $Y_{\mathfrak{l}} = p^{A_{\mathfrak{l}}} T_{\mathfrak{l}, \mathfrak{r}}$
  - 유한체 다변수 동차다항식 공간 위의 결함 가중치(Defect weight), 슈어 대수(Schur algebra) 평균 연산자 $Av$, 교대 **피에리 원뿔(Pieri cone)** $\Omega$
- **다룰 정리 및 보조정리**:
  - **스테파노프 보조정리(Stepanov's lemma)** (Stepanov 1969, Bombieri 1973 — [`appendix/02`](../../appendix/02_algebra_and_geometry_theorems/README.md) 연계): 유한체 $\mathbb{F}_q$ 위에서 $0$ 아닌 일변수 다항식 $\Phi(X)$가 모든 $x \in \mathbb{F}_q$에 대해 $X^E \mid \Phi(X + x)$를 만족하면 반드시 $Eq \le \deg\Phi$이다. (유한체 위 리만 가설의 초등적 증명을 낳은 전설적인 미분 보조정리)
  - 표수 $p$ 슈어-바일 쌍대성(Green 1980, Benson–Doty 2009)과 피에리 원뿔 부피 분율 공식, 나카야마 보조정리([`appendix/02`](../../appendix/02_algebra_and_geometry_theorems/README.md) 연계)를 결합한 **초등인자 정리(정리 5.4(1)–(2))**, 레벨 소수 $p = N$에서의 직선 리프트 변환 $\mathrm{Up}^{m/2}$ 추정(정리 5.4(3)), 그리고 모든 소수 $\ell$을 통합한 **합성 리프트 주 국소 가분성 정리(정리 5.5)** ($\sum_{\ell \in U} \mathrm{err}(\ell)\log \ell \le \mathcal{E}$).
- **이 절을 마치면 이해 가능한 `main_proof` 범위**:
  - [`main_proof` 제5장](../../main_proof/README.md) **5.3절 전체(정리 5.4 ~ 정리 5.5 증명 끝까지)** 를 이해할 수 있다.

---

## 2. 짧은 분기 기저, $N \ge N_-$ 주항 상쇄, 그리고 정리 A의 완결

- **도입 동기 및 직관**: 이제 제5.4절에서는 아르키메데스(복소수) 크기를 계산한다. $m$번 리프트하는 동안 팩토리얼 $\log(a!)$과 주기 $\log(M/\Omega)$ 때문에 노름이 어마어마하게 불어나지만, 종착역 $X_m \to Y_m$ 제한 연산자에 붙어 있는 $\bar{\pi}_N^{-n_\tau}$ 인자가 정확히 $-a\log N$만큼 노름을 깎아 내린다. 제3.1절에서 레벨 소수 $N$의 하한 $\log N_-$을 바로 이 불어난 양에 맞춰 설계해 두었기 때문에 거대 지수항이 통째로 소거된다.
- **설명할 핵심 개념**:
  - 단원 원소 $z_w$ (위수 $N - 1$)들의 곱 $\prod_{w \mid \pi_N}(1 - z_w)$에 의한 분기 공간 표현 $V_X^{\mathrm{ram}} = \operatorname{im}\prod(1 - z_w)$
  - 단일 단계 제트 로그 크기 $s_\infty(a) = \log(a!) + a\log(M/\Omega)$와 기댓값 주항 $s_{\mathrm{main}} = a(\log a - \bar{\kappa}_{\log} + c_1)$의 비교
- **다룰 정리 및 보조정리**:
  - **스털링 상계(Stirling's bound)** $\log(a!) \le a\log a - a + 1 + \frac{1}{2}\log a$ ([`appendix/01`](../../appendix/01_analytic_theorems/README.md) 연계)와 주기 로그 $\log\Omega = -1 - c_1 + \log(2\pi / \mathrm{rd}_E)$의 마법 같은 결합:
    $$
    s_\infty(a) - s_{\mathrm{main}} \le \big(a\log a - a + a\log M + a + ac_1 - a\log(2\pi/\mathrm{rd}_E)\big) - \big(a\log a - a\bar{\kappa}_{\log} + ac_1\big) + \cdots
    $$
    에서 **$a\log a$, 선형항 $\pm a$, 해석적 상수 $\pm ac_1$이 한꺼번에 정확히 상쇄되고**, 남은 $ma\bar{\kappa}_{\log} + (m-1)a\log(M\mathrm{rd}_E / 2\pi)$마저 $-a\log N$ ($\log N \ge \log N_-$)과 상쇄되어 $32 fa\log b$ 이하의 작은 꼬리만 남는다(명제 5.6(2)).
  - 소수 합 재배열 항등식과 역이득 인자 $\log(c_B^2) \le -2\sum \gamma_p\log p + 2\mathcal{E} + 2b$를 결합해 $2\sum \gamma_p\log p$까지 지워 내고 **정리 A(1)(짧은 적분 생성)** 과 **정리 A(2)(작은 지표 상계)** 를 최종 완결하는 증명 추적.
- **이 절을 마치면 이해 가능한 `main_proof` 범위**:
  - **🏛️ 첫 번째 기둥(정리 A) 완전 정복** [`main_proof` 제5장 전체(`05_proof_of_theorem_A.md`: 명제 5.1 ~ 정리 A 완결 증명까지 전 과정)](../../main_proof/README.md)을 처음부터 끝까지 완전히 읽고 이해할 수 있다.
