# 02. 해석적 정수론 (`textbook/02_analytic_number_theory/`)

## 왜 이 파트를 배우는가?

소수 $2, 3, 5, 7, 11, \dots$은 징검다리처럼 불규칙하게 흩어져 있는 이산적인(Discrete) 대상이고, 미적분과 복소해석학은 매끄럽게 이어진 연속적인(Continuous) 대상을 다룬다. **해석적 정수론(Analytic Number Theory)은** 오일러 곱(Euler product)이라는 다리를 통해 소수들의 곱셈 정보를 복소함수 $L(s, \chi)$의 영점과 극점 정보로 번역하는 학문이다.

특히 이 파트를 마치면 **주증명 제1장과 제2장 전체를 막힘없이 읽을 수 있다.** 왜 리만 가설을 증명하기 위해 소수 오차항의 양쪽 크기 $|R_q(y)|$를 모두 잡을 필요가 없고, 오직 **위쪽 천장(단측 상계)** $R_{q_0}(y) \le y^{\beta-1}$만 눌러주면 충분한지 그 정교한 메커니즘을 이해하게 된다.

---

## 연결 관계

- **선수 지식**: [`00_bridge/02`단원](../00_bridge/02_modular_arithmetic_and_primes.md), [`01_complex_analysis/`](../01_complex_analysis/README.md)
- **다음 단계**: **중간 기착지 1** — [`main_proof` 제1장](../../main_proof/01_introduction_and_main_results.md) · [제2장](../../main_proof/02_analytic_reduction.md) 완독 후 [`03_algebraic_number_theory/`](../03_algebraic_number_theory/README.md)로 이동
- **연계 부록**: [`appendix/01_analytic_theorems/`](../../appendix/01_analytic_theorems/README.md) ([함수방정식](../../appendix/01_analytic_theorems/functional_equation_of_l_functions.md), [고전적 무영점 영역·타우버 정리](../../appendix/01_analytic_theorems/classical_zero_free_region.md), [이차 비틀림 영점 밀도](../../appendix/01_analytic_theorems/quadratic_twist_zero_density.md), [토넬리 정리](../../appendix/01_analytic_theorems/tonelli_and_stirling_bounds.md))

---

## 세부 단원 목록

- [x] [`01_zeta_and_dirichlet_l_functions.md`](./01_zeta_and_dirichlet_l_functions.md) — **리만 제타 함수, 디리클레 지표와 $L$-함수, 함수방정식**
  - 리만 제타 함수 $\zeta(s) = \sum_{n=1}^\infty n^{-s}$와 소인수분해의 유일성을 담은 오일러 곱 공식, $s = 1$ 극점 근방에서 오일러-마스케로니 상수 $\gamma = \frac{E_1'}{E_1}(1)$의 유도, 등차수열 $n \equiv 1 \pmod q$ 속의 소수만 골라내는 디리클레 지표(Dirichlet character) $\chi$와 지표 직교성(Orthogonality of characters), 이차 비틀림 $\psi\chi_K$의 비주지표성, 그리고 $s$와 $1 - s$를 거울처럼 대칭시키는 완비 함수방정식([`appendix/01` 함수방정식 문서](../../appendix/01_analytic_theorems/functional_equation_of_l_functions.md) 연계) 및 명제 1.3 환원 논리를 해설한다.

- [x] [`02_von_mangoldt_and_abel_summation.md`](./02_von_mangoldt_and_abel_summation.md) — **폰 망골트 함수 $\Lambda(n)$, 메르텐스 추정, 아벨 부분합**
  - 오일러 곱에 로그 미분 $-L'/L$을 취할 때 자연스럽게 튀어나오는 폰 망골트 함수(von Mangoldt function) $\Lambda(n)$과 약수·팩토리얼 합 항등식, 초등적인 팩토리얼 추정으로부터 메르텐스 상계 $\sum_{n \le N} \frac{\Lambda(n)}{n} \le 2\log N$을 이끌어내는 방법, 체비쇼프 상계([`appendix/01` 체비쇼프·무영점 영역 문서](../../appendix/01_analytic_theorems/classical_zero_free_region.md) 연계), 그리고 부분합 수열과 적분을 자유자재로 오가는 아벨 부분합 공식(Abel summation by parts)을 통해 정리 2.1(1)과 명제 2.4(1)의 립시츠 완만 변화를 증명한다.

- [x] [`03_zero_free_region_and_tauberian.md`](./03_zero_free_region_and_tauberian.md) — **고전적 무영점 영역과 정량적 타우버 정리**
  - 1896년 아다마르와 드 라 발레푸생이 소수 정리를 증명하며 확립한 경계선 $\mathrm{Re}(s) \ge 1$ 위의 무영점 정리와 고전적 무영점 영역 $\mathrm{Re}(s) \ge 1 - l^{-26}$에서의 로그 도함수 상계 $\left|\frac{G_q(s)}{s}\right| \le l^{26}$(명제 2.4(2))를 다룬다. 이어서 복소 선적분 대신 테일러 계수 추정과 립시츠 완만 변화를 결합해 임의 다중로그 감쇠 $|R_q(y)| \le (\log y)^{-B}$를 뽑아내는 정량적 타우버 정리(정리 2.5, [`appendix/01` 정량적 타우버 정리 문서](../../appendix/01_analytic_theorems/classical_zero_free_region.md) 연계)와 거대 보조 척도 $x_1$에서의 역할을 설명한다.

- [x] [`04_landau_lemma_and_quadratic_twists.md`](./04_landau_lemma_and_quadratic_twists.md) — **단측 란다우 보조정리와 이차 비틀림 극점 분리**
  - 단측 상계를 비음수 함수 $h(v) = e^{(\beta-1)v} - f(v) \ge 0$으로 뒤집어 수렴횡좌표 $\sigma_c$ 위의 실수 점 특이점과 유수 부호 충돌을 이끌어내는 **단측 란다우 보조정리(보조정리 2.2(2))를** 토넬리 정리로 완전히 증명한다. 여기에 큰 체 영점 밀도 추정([`appendix/01` 이차 비틀림 영점 밀도 문서](../../appendix/01_analytic_theorems/quadratic_twist_zero_density.md) 연계)으로 유한 직사각형 안에서 방해꾼 $E_{\chi\chi_K}$의 영점을 치워 버리는 보조정리 2.2(1)을 결합하여, 단측 상계 $R_{q_0}(y) \le y^{\beta-1}$만으로 $L(\rho, \psi) \neq 0$을 얻는 제2장의 핵심 판정법(정리 2.3)을 완성한다.
