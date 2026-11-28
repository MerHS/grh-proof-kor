# 02. 해석적 정수론 (`textbook/02_analytic_number_theory/`)

## 왜 이 파트를 배우는가?

소수 $2, 3, 5, 7, 11, \dots$은 징검다리처럼 불규칙하게 흩어져 있는 이산적인(Discrete) 대상이고, 미적분과 복소해석학은 매끄럽게 이어진 연속적인(Continuous) 대상을 다룬다. **해석적 정수론(Analytic Number Theory)은** 오일러 곱(Euler product)이라는 다리를 통해 소수들의 곱셈 정보를 복소함수 $L(s, \chi)$의 영점과 극점 정보로 번역하는 학문이다.

특히 이 파트를 마치면 **주증명 제1장과 제2장 전체를 막힘없이 읽을 수 있다.** 왜 리만 가설을 증명하기 위해 소수 오차항의 양쪽 크기 $|R_q(y)|$를 모두 잡을 필요가 없고, 오직 **위쪽 천장(단측 상계)** $R_{q_0}(y) \le y^{\beta-1}$만 눌러주면 충분한지 그 정교한 메커니즘을 이해하게 된다.

---

## 연결 관계

- **선수 지식**: [`00_bridge/02`단원](../00_bridge/02_modular_arithmetic_and_primes.md), [`01_complex_analysis/`](../01_complex_analysis/README.md)
- **다음 단계**: **중간 기착지 1** — [`main_proof` 제1장·제2장](../../main_proof/README.md) 완독 후 [`03_algebraic_number_theory/`](../03_algebraic_number_theory/README.md)로 이동
- **연계 부록**: [`appendix/01_analytic_theorems/`](../../appendix/01_analytic_theorems/README.md)

---

## 세부 단원 목록 (초안 작성 완료 · 본문 집필 예정)

- [ ] [`01_zeta_and_dirichlet_l_functions.md`](./01_zeta_and_dirichlet_l_functions.md) — **리만 제타 함수, 디리클레 지표와 $L$-함수, 함수방정식**
  - 리만 제타 함수 $\zeta(s) = \sum_{n=1}^\infty n^{-s}$와 소인수분해의 유일성을 담은 오일러 곱 공식, 등차수열 $n \equiv 1 \pmod q$ 속의 소수만 골라내기 위해 푸리에 분석처럼 작동하는 디리클레 지표(Dirichlet character) $\chi$와 지표 직교성(Orthogonality of characters), 그리고 $s$와 $1-s$를 거울처럼 대칭시키는 완비 함수방정식(Functional equation, [`appendix/01`](../../appendix/01_analytic_theorems/README.md) 연계)을 해설한다.

- [ ] [`02_von_mangoldt_and_abel_summation.md`](./02_von_mangoldt_and_abel_summation.md) — **폰 망골트 함수 $\Lambda(n)$, 메르텐스 추정, 아벨 부분합**
  - 오일러 곱에 로그 미분 $-L'/L$을 취할 때 자연스럽게 튀어나오는 폰 망골트 함수(von Mangoldt function) $\Lambda(n)$의 정체, 초등적인 팩토리얼 추정 $\log(N!)$으로부터 체비쇼프·메르텐스 부등식 $\sum_{n \le N} \frac{\Lambda(n)}{n} \le 2\log N$을 이끌어내는 방법, 그리고 부분합 수열과 적분을 자유자재로 오가는 아벨 부분합 공식(Abel summation by parts)을 다룬다.

- [ ] [`03_zero_free_region_and_tauberian.md`](./03_zero_free_region_and_tauberian.md) — **고전적 무영점 영역과 정량적 타우버 정리**
  - 1896년 아다마르(Hadamard)와 드 라 발레푸생(de la Vallée Poussin)이 소수 정리를 증명하며 확립한 경계선 $\operatorname{Re}(s) \ge 1$ 위의 무영점 정리와 좁은 무영점 영역 $\operatorname{Re}(s) \ge 1 - l^{-26}$에서의 로그 도함수 크기 경계([`appendix/01`](../../appendix/01_analytic_theorems/README.md) 연계)를 소개한다. 이어서 라플라스 변환된 함수 $F(s)$의 테일러 계수 성장률과 립시츠 완만 변화(Lipschitz slow variation)로부터 원래 나머지항의 다중로그 감쇠 $|R_q(y)| \le (\log y)^{-B}$를 뽑아내는 정량적 타우버 정리(Tauberian theorem, 정리 2.5)의 원리를 설명한다.

- [ ] [`04_landau_lemma_and_quadratic_twists.md`](./04_landau_lemma_and_quadratic_twists.md) — **단측 란다우 보조정리와 이차 비틀림 극점 분리**
  - 피적분함수 $h(v) \ge 0$의 부호가 변하지 않으면 수렴횡좌표 $\sigma_c$라는 실수 점 위에 반드시 특이점이 막혀 있어야 한다는 **란다우 보조정리(Landau's lemma)의** 아름다운 증명을 따라간다. 여기에 큰 체 영점 밀도 추정(Large-sieve zero-density estimate, [`appendix/01`](../../appendix/01_analytic_theorems/README.md) 연계)으로 이차 비틀림 $E_{\chi\chi_K}$의 영점을 직사각형 밖으로 치워버림으로써, 단측 상계 $R_{q_0}(y) \le y^{\beta-1}$만으로 $L(\rho, \psi) \neq 0$을 얻는 제2장의 핵심 설계를 완성한다.
