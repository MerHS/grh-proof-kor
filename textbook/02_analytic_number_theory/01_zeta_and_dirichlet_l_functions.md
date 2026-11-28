# 01. 리만 제타 함수, 디리클레 지표와 $L$-함수, 함수방정식

> **상태**: 초안 설계 (Draft Blueprint) — 추후 본문 집필 시 아래 절별 구성을 바탕으로 동기·직관적 비유·수식 전개를 완전히 서술한다.
> **상위 목차**: [`textbook/02_analytic_number_theory/`](./README.md) | **선수 단원**: [`00_bridge/02`단원](../00_bridge/02_modular_arithmetic_and_primes.md), [`01_complex_analysis/`](../01_complex_analysis/README.md) | **다음 단원**: [`02_von_mangoldt_and_abel_summation.md`](./02_von_mangoldt_and_abel_summation.md)

## 단원 개요

이 단원에서는 일반화 리만 가설의 주인공인 리만 제타 함수 $\zeta(s)$와 디리클레 $L$-함수 $L(s, \chi)$를 정식으로 정의하고, 소인수분해의 유일성이 어떻게 오일러 곱으로 바뀌는지, 그리고 디리클레 지표의 직교성이 어떻게 원하는 나머지 칸($n \equiv 1 \pmod q$)의 소수들만 정밀 타격하여 골라내는지 배운다. **이 단원을 마치면 주증명 제1장 전체를 완독할 수 있다.**

---

## 1. 오일러 곱과 리만 제타 함수 $\zeta(s)$

- **도입 동기 및 직관**: $(1 + 2^{-s} + 4^{-s} + \cdots)(1 + 3^{-s} + 9^{-s} + \cdots)(1 + 5^{-s} + \cdots)$의 괄호를 전개할 때, 모든 자연수 $n = 2^a 3^b 5^c \cdots$가 단 한 번씩만 빠짐없이 만들어지는 장면을 보여 주며, 오일러 곱이 곧 '산술의 기본 정리의 해석학적 초상화'임을 각인시킨다.
- **설명할 핵심 개념**:
  - $\operatorname{Re}(s) > 1$에서의 리만 제타 급수 수렴성(적분 판정법 $\int_1^\infty x^{-\sigma}\,dx = \frac{1}{\sigma - 1}$ 비교)과 **오일러 곱(Euler product)** 항등식
  - $s = 1$ 근처에서의 극점 거동과 **오일러-마스케로니 상수(Euler–Mascheroni constant)** $\gamma := \lim_{N \to \infty}\left(\sum_{n=1}^N \frac{1}{n} - \log N\right) \approx 0.5772$
  - 전해석 보정 함수 $E_1(s) := (s - 1)\zeta(s)$의 $s = 1$ 테일러 전개: $E_1(1) = 1$, $E_1'(1) = \gamma \implies \frac{E_1'}{E_1}(1) = \gamma$
- **다룰 정리 및 보조정리**:
  - 오일러 곱 수렴 및 $\operatorname{Re}(s) > 1$ 무영점성: $\operatorname{Re}(s) > 1$에서 무한 곱이 $0$ 아닌 값으로 수렴하므로 $\zeta(s) \neq 0$이다
- **이 절을 마치면 이해 가능한 `main_proof` 범위**:
  - [`main_proof` 제2장](../../main_proof/README.md) 2.1절에서 $q = 1$일 때 $\frac{E_1'}{E_1}(1) = \gamma$를 대입하여 상수 $c_1 = -1 - \left(\gamma - \operatorname{Re}\frac{L'}{L}(1, \chi_K)\right)$를 유도하는 식(이후 제3~5장에서 주기 상수 $\Omega$와 정확히 상쇄되는 상수)을 완전히 이해할 수 있다.

---

## 2. 디리클레 지표(Dirichlet Character)와 지표 직교성

- **도입 동기 및 직관**: 라디오 다이얼을 맞춰 여러 방송 전파 중 원하는 주파수 하나만 깨끗하게 수신하듯, 디리클레는 [`00_bridge/02`단원](../00_bridge/02_modular_arithmetic_and_primes.md)의 유한 아벨군 $(\mathbb{Z}/q\mathbb{Z})^\times$ 위에 복소수 위상 지표들을 걸어 더함으로써 $n \equiv 1 \pmod q$가 아닌 모든 나머지들을 상쇄 간섭으로 지워 버렸다.
- **설명할 핵심 개념**:
  - 법 $q$에 대한 **디리클레 지표(Dirichlet character)** $\chi : \mathbb{Z} \to \mathbb{C}$ (주기 $q$, 완전 곱셈성 $\chi(mn) = \chi(m)\chi(n)$, $\gcd(n, q) > 1 \iff \chi(n) = 0$)
  - **주지표(Principal character)** $\chi = 1$ ($\gcd(n, q) = 1$일 때 $1$), **원시 지표(Primitive character)**, 그리고 배수 법 $q_0$ ($q \mid q_0$)로 올린 **유도 지표(Induced character)** $\tilde{\chi}$
  - 디리클레 $L$-함수 $L(s, \chi) = \sum_{n=1}^\infty \chi(n)n^{-s}$ 및 전해석 보정 함수 $E_\psi(s)$ ($\psi = 1$일 때 $(s-1)L(s, \psi)$, $\psi \neq 1$일 때 $L(s, \psi)$)
- **다룰 정리 및 보조정리**:
  - **지표 직교성(Orthogonality of characters)**: 법 $q$에 대한 $\varphi(q)$개의 모든 디리클레 지표에 대하여
    $$
    \frac{1}{\varphi(q)}\sum_{\psi \bmod q} \psi(n) = \mathbf{1}_{n \equiv 1 \pmod q}
    $$
    가 성립한다 (유한 아벨군 지표 합에서 비자명 원소를 곱해도 합이 불변임을 이용해 직접 증명)
  - 유도 지표의 오일러 곱 변환 공식: $q \mid q_0$일 때 추가된 소인수 $p \mid q_0, p \nmid q$에서의 오일러 인자만 빠지므로 $\operatorname{Re}(s) > 0$ 전체(유리형 연속 후)에서 $L(s, \tilde{\chi}) = L(s, \chi)\prod_{p \mid q_0, p \nmid q}(1 - \chi(p)p^{-s})$가 성립한다
  - 이차 비틀림 비주지표 보조정리: 홀수 소수 $d \neq 2$와 $\gcd(q, d) = 1$에 대해 $\psi \bmod q$와 르장드르 지표 $\chi_K = (\cdot / d)$의 곱 $\psi\chi_K$는 법 $qd$에서 **절대 주지표가 될 수 없다** (중국인의 나머지 정리로 $n \equiv 1 \pmod q$이고 $\chi_K(n) = -1$인 $n$을 잡아 직접 증명)
- **이 절을 마치면 이해 가능한 `main_proof` 범위**:
  - [`main_proof` 제2장](../../main_proof/README.md) 2.1절 정리 2.1(1) 증명에서 지표 직교성으로 $\lambda_{d,q}(n)$을 펼치고 왜 $\psi = 1$만 극점 항을 주는지 이해할 수 있으며, [`main_proof` 제4장](../../main_proof/README.md) 4.3절 최종 완결 증명의 유도 지표 $\tilde{\chi}$ 환원 논리를 완벽히 이해할 수 있다.

---

## 3. 완비 $L$-함수와 함수방정식(Functional Equation)

- **도입 동기 및 직관**: 유한 소수들의 오일러 곱 $\prod_p (1 - \chi(p)p^{-s})^{-1}$에 '무한 소수(실수 자리)'에 해당하는 감마 인자 [`01_complex_analysis/03`단원](../01_complex_analysis/03_gamma_and_laplace_mellin.md)의 $\gamma_\chi(s) = \Gamma_{\mathbb{R}}(s + \delta_\chi)$까지 마저 곱해 주면, 비로소 모든 자리가 평등해지면서 $s \leftrightarrow 1 - s$ 거울 대칭이 나타난다.
- **설명할 핵심 개념**:
  - 완비 리만 제타 함수 $\Lambda(s) = \Gamma_{\mathbb{R}}(s)\zeta(s)$ 및 완비 디리클레 $L$-함수
  - 지수의 홀짝성 매개변수 $\delta_\chi \in \{0, 1\}$ ($\chi(-1) = (-1)^{\delta_\chi}$)
- **다룰 정리 및 보조정리**:
  - **리만 $\zeta$-함수 및 디리클레 $L$-함수의 해석적 연속과 함수방정식** (Riemann 1859, Hurwitz 1882 — 구체적 포아송 합·세타 함수 증명은 [`appendix/01`](../../appendix/01_analytic_theorems/README.md) 연계):
    1. $\Lambda(s) = \Lambda(1 - s)$는 $s = 0, 1$에서의 단순극점을 제외하면 전해석이며, $\zeta(0) = -\frac{1}{2} \neq 0$이다.
    2. 임의의 법 $N$의 디리클레 지표 $\chi$와 $\operatorname{Re}(s) \neq 0, s \neq 1$인 $s$에 대해, $L(s, \chi) = 0$이면 $\gamma_\chi(s) = 0$이거나 $L(1 - s, \chi^{-1}) = 0$이다(비원시 지표의 유한 오일러 인자 비율은 허수축 $\operatorname{Re}(s) = 0$ 밖에서 영점도 극점도 없음).
- **이 절을 마치면 이해 가능한 `main_proof` 범위**:
  - **🎯 [`main_proof` 제1장 전체(`01_introduction_and_main_results.md`: 정리 1.1, 정리 1.2, 명제 1.3의 증명 처음부터 마지막 줄까지)]를 100% 자력으로 읽고 이해할 수 있다.**
