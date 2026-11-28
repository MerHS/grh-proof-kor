# 02. 폰 망골트 함수 $\Lambda(n)$, 메르텐스 추정, 아벨 부분합

> **상태**: 초안 설계 (Draft Blueprint) — 추후 본문 집필 시 아래 절별 구성을 바탕으로 동기·직관적 비유·수식 전개를 완전히 서술한다.
> **상위 목차**: [`textbook/02_analytic_number_theory/`](./README.md) | **이전 단원**: [`01_zeta_and_dirichlet_l_functions.md`](./01_zeta_and_dirichlet_l_functions.md) | **다음 단원**: [`03_zero_free_region_and_tauberian.md`](./03_zero_free_region_and_tauberian.md)

## 단원 개요

소수의 개수를 직접 세는 계단함수 $\pi(x)$ 대신, 해석적 정수론자들은 언제나 소수 $p$와 그 거듭제곱 $p^k$에 가중치 $\log p$를 준 **폰 망골트 함수** $\Lambda(n)$을 사용한다. 왜 하필 이런 가중치를 쓰는 것일까? 오일러 곱에 로그 미분을 취해 보면 그 대답이 단 세 줄의 계산으로 드러난다. 아울러 이산 합과 연속 적분 사이를 오가는 **아벨 부분합을** 익혀 제2.1절의 나머지 함수 $R_q(y)$를 해부한다.

---

## 1. 폰 망골트 함수 $\Lambda(n)$과 $-L'/L$의 디리클레 급수 전개

- **도입 동기 및 직관**: 앞 단원 [`01_zeta_and_dirichlet_l_functions.md`](./01_zeta_and_dirichlet_l_functions.md)의 오일러 곱 $\prod_p (1 - \chi(p)p^{-s})^{-1}$에 로그를 취하고 미분하면, 각 소수 인자가 등비급수 $\sum_{k=1}^\infty (\log p)\chi(p^k)p^{-ks}$로 풀려 나오면서 자연스럽게 $\Lambda(n)$이 탄생하는 과정을 직접 보여 준다.
- **설명할 핵심 개념**:
  - **폰 망골트 함수(von Mangoldt function)** 정의(단, $p$는 소수):
    $$
    \Lambda(n) := \begin{cases} \log p, & n = p^k \;(k \ge 1), \\ 0, & \text{otherwise}. \end{cases}
    $$
  - 이차 비틀림 가중치 $\Lambda_K(n) := \Lambda(n)(1 - \chi_K(n))$ 및 합동 가중치 $\lambda_{d,q}(n) := \Lambda_K(n)\mathbf{1}_{n \equiv 1 \pmod q}$ ($0 \le \lambda_{d,q}(n) \le 2\Lambda(n) \le 2\log n$)
- **다룰 정리 및 보조정리**:
  - 로그 도함수의 디리클레 급수 공식($\operatorname{Re}(s) > 1$):
    $$
    -\frac{L'}{L}(s, \chi) = \sum_{n=1}^{\infty} \Lambda(n)\chi(n)n^{-s} = \frac{\mathbf{1}_{\chi = 1}}{s - 1} - \frac{E_\chi'}{E_\chi}(s)
    $$
    (오일러 곱의 로그 미분과 $E_1(s) = (s-1)L(s, 1)$의 곱 미분법으로 직접 유도)
  - 약수 합 항등식 $\sum_{d \mid n} \Lambda(d) = \log n$ 및 르장드르 팩토리얼 합 공식 $\sum_{n=1}^N \Lambda(n)\lfloor N / n \rfloor = \log(N!)$ ($1$부터 $N$까지 곱한 $N!$의 로그 $\sum_{m=1}^N \log m$에서 약수 순서를 바꾸어 직접 증명)
- **이 절을 마치면 이해 가능한 `main_proof` 범위**:
  - [`main_proof` 제2장](../../main_proof/README.md) **2.1절 정리 2.1(1)의 첫 번째 등식** $\sum_{n=1}^\infty \lambda_{d,q}(n)n^{-s} = \frac{s}{\varphi(q)(s-1)} + G_q(s)$ 유도 과정 전체를 완전히 이해할 수 있다.

---

## 2. 초등적 체비쇼프·메르텐스 추정과 아벨 부분합 공식

- **도입 동기 및 직관**: 계단처럼 뚝뚝 끊어지는 부분합 $\sum_{k \le t} a_k$를 미적분학의 부분적분처럼 다룰 수는 없을까? 직사각형 막대들의 넓이 합을 가로줄로 다시 잘라 세는 그림 하나로 **아벨 부분합 공식이** 즉시 유도된다.
- **설명할 핵심 개념**:
  - 양의 부분 함수 $(u)_+ := \max(u, 0)$와 두 가지 표현이 일치하는 나머지 함수 $R_q(z)$:
    $$
    R_q(z) = S_0(z) - S_1(z) - \frac{\log z}{\varphi(q)} - c_q = \sum_{n=1}^{A} \lambda_{d,q}(n)\left(\frac{1}{n} - \frac{1}{z}\right)_+ - \frac{\log z}{\varphi(q)} - c_q \qquad (A \ge \lfloor z \rfloor)
    $$
  - 오차 계수 함수 $\mathcal{E}_q(t) := \sum_{n=1}^{\lfloor t \rfloor} \lambda_{d,q}(n) - \frac{t}{\varphi(q)}$
- **다룰 정리 및 보조정리**:
  - 초등적 메르텐스 상계: $1 \le n \le N$일 때 $\frac{N}{n} \le 2\left\lfloor \frac{N}{n} \right\rfloor$임을 앞 절의 $\log(N!) \le N\log N$에 결합하여 단 두 줄 만에 $\sum_{n=1}^N \frac{\Lambda(n)}{n} \le 2\log N$을 직접 증명한다.
  - **체비쇼프 소수 합 상계(Chebyshev bound)** (Chebyshev, 1852 — [`appendix/01`](../../appendix/01_analytic_theorems/README.md) 연계): 모든 $t \ge 0$에 대해 $\sum_{n \le t} \Lambda(n) \le (\log 4 + 4)t \le 6t$ (이항계수 $\binom{2m}{m} \le 4^m$의 소인수분해 아이디어 소개)
  - **아벨 부분합 공식(Abel summation by parts)**: 매끄러운 함수 $\phi$와 누적합 $A(t) = \sum_{k \le t} a_k$에 대하여 유한 및 무한 구간에서 다음 변환이 성립한다:
    $$
    \sum_{1 \le n \le y} a_n \phi(n) = A(y)\phi(y) - \int_1^y A(t)\phi'(t)\,dt, \qquad \sum_{n=1}^{\infty} a_n n^{-s} = s \int_1^{\infty} A(t)t^{-s-1}\,dt
    $$
- **이 절을 마치면 이해 가능한 `main_proof` 범위**:
  - [`main_proof` 제2장](../../main_proof/README.md) **2.1절 도입부 전체**($|R_q(e^v)| \le (|c_q|+5)e^v$ 포함), **정리 2.1(1)의 두 번째 등식(이동 멜린 표현) 증명 완료**, **2.3절 명제 2.4(1)(립시츠 완만 변화 $|R_q(z) - R_q(y)| \le \frac{13}{y}(z-y)$ 및 $|R_q(e^v) - R_q(e^u)| \le 26(v-u)$) 증명 완료**, 그리고 [`main_proof` 제4장](../../main_proof/README.md) **4.1절 명제 4.1(1)~(2)의 유한 소수 합 추정까지** 모두 이해할 수 있다.
