# 제1장. 서론 및 주정리 (Introduction and Main Results)

> **상위 목차**: [`main_proof/`](./README.md) | **원문 대응**: [`GRH_Proof_EN.tex`](../GRH_Proof_EN.tex) Section 1 | **선수 교재**: [`00_bridge/`](../textbook/00_bridge/README.md), [`01_complex_analysis/03`단원](../textbook/01_complex_analysis/03_gamma_and_laplace_mellin.md), [`02_analytic_number_theory/01`단원](../textbook/02_analytic_number_theory/01_zeta_and_dirichlet_l_functions.md) | **다음 장**: [제2장: 해석적 환원과 단측 무영점 판정법](./02_analytic_reduction.md)

---

## 장 개요: 대칭 거울을 세워 문제를 절반으로 접기

복소평면의 폭 $1$짜리 세로 띠인 **임계띠(Critical strip)** $0 < \mathrm{Re}(s) < 1$ 안에서 무한히 많은 영점들이 단 하나의 예외도 없이 정중앙 직선 $\mathrm{Re}(s) = \frac{1}{2}$ 위에만 놓여 있음을 증명하려면 어디서부터 손을 대야 할까? 어떤 복소수 $s$가 정확히 직선 $\mathrm{Re}(s) = \frac{1}{2}$ 위에 있다는 주장은 좌우 어느 쪽으로도 벗어나지 않는다는 **등식($=$)** 조건이다. 수학에서 등식을 직접 타격하는 일은 바늘구멍을 꿰는 것만큼이나 까다롭다.

제1장의 핵심 전략은 완비 $L$-함수가 지닌 **함수방정식(Functional equation)** 의 거울 대칭성 $s \leftrightarrow 1 - s$를 지렛대로 삼아, 이 까다로운 등식 문제를 **우반평면(Right half-plane) $\mathrm{Re}(s) > \frac{1}{2}$에서 영점이 단 하나도 없다($L(s, \chi) \neq 0$)는 단방향 무영점 문제로** 반절 접어 버리는 것이다. 만약 중심선 $\mathrm{Re}(s) = \frac{1}{2}$의 왼쪽($0 < \mathrm{Re}(s) < \frac{1}{2}$)에 이탈한 영점 $s$가 하나라도 숨어 있다면, 거울에 반사된 점 $1 - s$는 반드시 오른쪽 반평면($\mathrm{Re}(1 - s) > \frac{1}{2}$)에 떨어지면서 동시에 영점이 되어야 한다. 따라서 오른쪽 반평면만 완전히 비어 있음을 증명하면, 거울 반대편인 왼쪽 반평면도 저절로 비워져 모든 비자명 영점이 중앙 직선 $\mathrm{Re}(s) = \frac{1}{2}$ 위에 갇히게 된다.

본 장에서는 먼저 증명하고자 하는 두 최상위 정리인 **일반화 리만 가설(정리 1.1)과** **리만 가설(정리 1.2)을** 모든 예외 조건까지 포함해 엄밀하게 진술한다. 이어서 **명제 1.3을** 통해 위 거울 반사 환원을 완수하고, 마지막 절에서 제1장부터 제7장까지 이어지는 전체 증명의 논리적 조립 설계도를 조망한다.

---

## 1.1 주정리 (Main Theorems)

### 논문의 전체 구성과 배경

본 논문은 모든 **디리클레 $L$-함수(Dirichlet $L$-function)** 에 대한 **일반화 리만 가설(Generalized Riemann Hypothesis, GRH)과** **리만 제타 함수(Riemann zeta function)** $\zeta(s)$에 대한 **리만 가설(Riemann Hypothesis, RH)의** 자기완결적인(Self-contained) 순수 수학 자연어 증명을 제시한다. 전체 7장의 역할 분담은 다음과 같다.

- **제1장 ~ 제4장 (주 줄기 완결)**: 최상위 정리들을 가중 소수 거듭제곱 합의 **단측 나머지 판정법(One-sided remainder criterion)으로** 환원하는 해석적 단계([제1장](./01_introduction_and_main_results.md)~[제2장](./02_analytic_reduction.md)), **원분 CM 체(Cyclotomic CM field)** 위의 허용 데이터(Admissible data)와 **비틀린 격자 높이 이론(Twisted-lattice height theory)** ([제3장](./03_admissible_data_and_lattice_heights.md)), 그리고 세 가지 핵심 산술 정리인 **정리 A, B, C를** 결합해 주 높이항을 상쇄시키고 주 부등식을 완결하는 최종 단계([제4장](./04_core_theorems_and_closure.md))를 다룬다.
- **제5장 ~ 제7장 (세 핵심 기둥의 독립 증명)**: 제4장에서 호출한 세 핵심 산술 정리인 **정리 A** (제5장), **정리 B** (제6장), **정리 C** (제7장) 각각의 완전한 증명을 제공한다.

주정리에 등장하는 기본 대상들의 정확한 정의는 [`textbook/02_analytic_number_theory/01`단원](../textbook/02_analytic_number_theory/01_zeta_and_dirichlet_l_functions.md)에서 자세히 다루었으며, 핵심만 요약하면 다음과 같다.
- 양의 정수 $N \ge 1$에 대하여 법 $N$의 **복소 디리클레 지표(Complex Dirichlet character modulo $N$)** $\chi : \mathbb{Z} \to \mathbb{C}$는 주기 $N$을 갖고, $\gcd(n, N) > 1$일 때 $\chi(n) = 0$, $\gcd(n, N) = 1$일 때 $\chi(n) \neq 0$이며, 모든 정수에 대해 완전 곱셈성 $\chi(mn) = \chi(m)\chi(n)$을 만족하는 함수이다. 특히 $\gcd(n, N) = 1$인 모든 $n$에서 $\chi(n) = 1$인 지표를 법 $N$의 **주지표(Principal character)라** 부르고 $\chi = 1$로 표기한다.
- 우반평면 $\mathrm{Re}(s) > 1$에서 절대수렴하는 급수 $L(s, \chi) = \sum_{n=1}^\infty \chi(n)n^{-s}$($N = 1, \chi = 1$일 때가 리만 제타 함수 $\zeta(s) = \sum_{n=1}^\infty n^{-s}$)는 복소평면 $\mathbb{C}$ 전체로 유일하게 **유리형 연속(Meromorphic continuation)** 되며([`01_complex_analysis/01`단원 2~3절](../textbook/01_complex_analysis/01_holomorphic_and_meromorphic.md)), $\chi = 1$일 때 $s = 1$에서의 단순극점 하나를 제외하면 모든 점에서 정칙이다.

이제 본 증명이 확립하는 두 최상위 정리를 진술한다.

---

### 정리 1.1 (디리클레 $L$-함수에 대한 일반화 리만 가설)

양의 정수 $N \ge 1$과 법 $N$에 대한 복소 디리클레 지표 $\chi$에 대하여, $L(s, \chi)$를 유리형 연속으로 정의된 디리클레 $L$-함수라 하자. 그러면 다음 세 명제가 성립한다.

1. **우반평면 무영점성 (Right Half-Plane Non-vanishing)**: $\mathrm{Re}(s) > \frac{1}{2}$이고 ($\chi \neq 1$ 또는 $s \neq 1$)을 만족하는 모든 복소수 $s \in \mathbb{C}$에 대하여
   $$
   L(s, \chi) \neq 0
   $$
   이다.
2. **임계선 위의 영점 (Zeros on the Critical Line)**: $0 < \mathrm{Re}(s) < 1$이고 $L(s, \chi) = 0$을 만족하는 모든 복소수 $s \in \mathbb{C}$에 대하여
   $$
   \mathrm{Re}(s) = \frac{1}{2}
   $$
   이다.
3. **원시 지표 형태 (Primitive Character Form)**: 특히 $\chi$가 법 $N$에 대한 **원시 디리클레 지표(Primitive Dirichlet character)이면**, 임계띠 $0 < \mathrm{Re}(s) < 1$ 안에 있는 $L(s, \chi)$의 모든 영점은 $\mathrm{Re}(s) = \frac{1}{2}$을 만족한다.

---

### 정리 1.2 (리만 $\zeta$-함수에 대한 리만 가설)

복소수 $s \in \mathbb{C}$가 $\zeta(s) = 0$, $s \neq 1$, 그리고 모든 양의 정수 $n \ge 1$에 대하여 $s \neq -2n$을 만족한다고 하자(즉, 음의 짝수 정수에 위치한 자명한 영점들과 $s = 1$에서의 극점을 제외한다). 그러면
$$
\mathrm{Re}(s) = \frac{1}{2}
$$
이다.

---

### 정리 1.1과 정리 1.2의 조건에 담긴 세 가지 핵심 디테일

원문의 진술이 왜 이토록 세심하게 조건을 나누어 적었는지 짚고 넘어가면 이후의 증명이 훨씬 투명해진다.

1. **왜 정리 1.1(1)에는 "$\chi \neq 1$ 또는 $s \neq 1$"이라는 단서가 붙어 있는가?**
   법 $N$의 비주지표($\chi \neq 1$)에 대한 $L(s, \chi)$는 극점이 전혀 없는 전해석함수이므로 $s = 1$에서도 유한한 복소수 값 $L(1, \chi)$를 갖는다(실제로 고전 정리에 의해 $L(1, \chi) \neq 0$이다). 반면 **주지표($\chi = 1$)일 때는 정확히 $s = 1$에서 단순극점이 발생하여** 함수값이 무한대로 발산한다. 고전 복소해석학에서는 극점에서 유한 함수값이 정의되지 않으므로 당연히 제외해야 하며, 나아가 본 증명의 기반인 Lean 4(Mathlib) 같은 형식 검증 체계에서는 모든 함수를 전체 복소평면 위의 총함수(Total function)로 다루기 위해 나눗셈 불능 지점(`1 / 0`)에 기본값 `0`을 할당하는 관례를 쓰기도 한다. 따라서 $(\chi = 1, s = 1)$ 한 점을 명시적으로 제외해야 극점에서의 형식적 기본값 `0`을 진짜 영점으로 오인하는 일을 원천 차단할 수 있다(정리 1.2에서 $s \neq 1$을 명시한 것도 같은 이유이다).
2. **왜 정리 1.1(2)는 원시 지표가 아닌 '모든' 디리클레 지표에서도 그대로 성립하는가?**
   법 $N$의 비원시 지표 $\chi$는 더 작은 도체 $q \mid N$의 원시 지표 $\chi^*$에 유한 개의 국소 오일러 인자 $\prod_{p \mid N,\, p \nmid q}(1 - \chi^*(p)p^{-s})$를 곱한 함수이다([`02_analytic_number_theory/01`단원 정리 1.3(1)](../textbook/02_analytic_number_theory/01_zeta_and_dirichlet_l_functions.md)). 이 추가 인자들 때문에 허수축 위에 여분의 영점이 무수히 생겨나지만, [`00_bridge/01`단원 정리 1.5(2)](../textbook/00_bridge/01_complex_plane_and_euler.md)에서 증명했듯이 $1 - \chi^*(p)p^{-s} = 0$의 해는 **예외 없이 허수축 $\mathrm{Re}(s) = 0$ 위에만** 놓인다. 따라서 양쪽 경계($\mathrm{Re}(s) = 0$과 $\mathrm{Re}(s) = 1$)를 제외한 **열린 임계띠 $0 < \mathrm{Re}(s) < 1$ 내부에서는** 원시 지표든 비원시 지표든 구분할 필요 없이 모든 영점이 $\mathrm{Re}(s) = \frac{1}{2}$ 위에 정렬된다.
3. **정리 1.2는 임계띠 조건 $0 < \mathrm{Re}(s) < 1$조차 미리 가정하지 않는다.**
   정리 1.2의 가정에는 "$0 < \mathrm{Re}(s) < 1$"이라는 문구가 아예 없다. 단지 음의 짝수 정수($-2, -4, -6, \dots$)와 극점 $s = 1$이 아닌 임의의 복소수 $s \in \mathbb{C}$에서 $\zeta(s) = 0$이기만 하면, 설령 $\mathrm{Re}(s) \le 0$이나 $\mathrm{Re}(s) \ge 1$에서 출발하더라도 아래 명제 1.3(b)의 논리가 자동으로 그 점을 $\mathrm{Re}(s) = \frac{1}{2}$ 위로 끌어당긴다.

---

## 1.2 우반평면 무영점성에서 임계선 영점으로의 환원

이제 완비 $L$-함수들의 함수방정식을 이용하여, **정리 1.1(2)~(3)과 정리 1.2를 모두 정리 1.1(1)(우반평면 무영점성 정리 — 제4.3절에서 최종 증명 완료)로 엄밀하게 환원한다.**

함수방정식에 등장하는 **완비 아르키메데스 인자(Completed Archimedean factor)** 의 정의와 성질을 [`01_complex_analysis/03`단원 정리 3.1](../textbook/01_complex_analysis/03_gamma_and_laplace_mellin.md)로부터 먼저 상기하자. 복소수 $z \in \mathbb{C}$에 대하여
$$
\Gamma_{\mathbb{R}}(z) := \pi^{-z/2}\Gamma\left(\frac{z}{2}\right)
$$
로 정의하고, 디리클레 지표 $\chi$의 홀짝성 지수 $\delta_\chi \in \{0, 1\}$을 $\chi(-1) = (-1)^{\delta_\chi}$로 정하여 지표 감마 인자를
$$
\gamma_\chi(s) := \Gamma_{\mathbb{R}}(s + \delta_\chi)
$$
라 둔다. 오일러 감마함수 $\Gamma(w)$는 복소평면 어디에서도 $0$이 되지 않으며 오직 양이 아닌 정수 $w \in \{0, -1, -2, \dots\}$에서만 단순극점을 갖는다(Weierstrass, 1856; 출처 및 증명은 [`appendix/01` 코시 해석성 및 감마함수 문서](../appendix/01_analytic_theorems/cauchy_analyticity_and_gamma_function.md) 참고). 따라서 $\Gamma_{\mathbb{R}}(z)$ 역시 복소평면에서 영점을 갖지 않고 오직 **양이 아닌 짝수 정수 $z \in \{0, -2, -4, \dots\}$에서만** 단순극점을 갖는다. 특히 $\mathrm{Re}(z) > 0$인 우반평면에서는 극점도 영점도 없는 정칙·무영점 함수이다.

---

### 명제 1.3 (반평면 무영점성 $\implies$ 임계선 영점)

모든 양의 정수 $N \ge 1$, 법 $N$에 대한 모든 디리클레 지표 $\chi$, 그리고 $\mathrm{Re}(s) > \frac{1}{2}$이면서 ($\chi \neq 1$ 또는 $s \neq 1$)을 만족하는 모든 복소수 $s \in \mathbb{C}$에 대하여 $L(s, \chi) \neq 0$이 성립한다고 가정하자(즉, 정리 1.1(1)을 가정하자). 그러면 **정리 1.1(2)~(3)과 정리 1.2가 모두 성립한다.**

---

### 명제 1.3의 증명 및 단계별 해설

증명은 일반 디리클레 $L$-함수에 관한 **(a)** 파트와 리만 제타 함수에 관한 **(b)** 파트로 나뉜다. 그림 1.1의 두 패널과 대조하며 한 줄씩 따라가 보자.

![디리클레 L-함수의 영점 지도와 리만 제타 함수의 대칭 환원](../img/main_proof/01_critical_line_reduction_map.png)

> **그림 1.1**: (a) 명제 1.3(a)의 기하학. 열린 임계띠 $0 < \mathrm{Re}(s) < 1$ 조건은 허수축 $\mathrm{Re}(s) = 0$ 위의 비원시 오일러 영점들과 $s = 1$ 극점을 동시에 배제하며, $\mathrm{Re}(s + \delta_\chi) > 0$이므로 감마 인자 $\gamma_\chi(s)$의 극점(자명한 영점)도 배제한다. 따라서 왼쪽 절반에 가상 영점 $s$가 있으면 반사 영점 $1 - s$가 무영점 구역 $\mathrm{Re}(z) > \frac{1}{2}$을 침범하여 모순이 일어난다. (b) 명제 1.3(b)의 실수축 거동. $\zeta(0) = -\frac{1}{2} \neq 0$ 덕분에 $\zeta(s) = 0$이면 자동으로 $s \neq 0$($1 - s \neq 1$)이 보장되며, 음의 짝수 자명한 영점($-2, -4, \dots$)을 제외하면 $\Gamma_{\mathbb{R}}(s)$가 유한·무영점이 되어 $\Lambda(1 - s) = \Lambda(s) = 0$ 반사가 완벽히 작동한다.

#### (a) 디리클레 $L$-함수의 임계띠 영점 (정리 1.1(2)~(3) 도출)

양의 정수 $N \ge 1$과 법 $N$의 복소 디리클레 지표 $\chi$를 임의로 택하고, 복소수 $s \in \mathbb{C}$가
$$
0 < \mathrm{Re}(s) < 1 \qquad \text{및} \qquad L(s, \chi) = 0
$$
을 만족한다고 하자. 네 단계로 $\mathrm{Re}(s) = \frac{1}{2}$을 이끌어 낸다.

1. **경계 특이점 및 허수축 영점 배제**:
   가정 $0 < \mathrm{Re}(s) < 1$로부터 즉시 $\mathrm{Re}(s) \neq 0$(비원시 지표에서 국소 오일러 인자들이 허수축 $\mathrm{Re}(s) = 0$ 위에 만드는 영점 가능성을 차단함)이고 $s \neq 1$이다. 마찬가지로 대칭점 $1 - s$의 실수부 역시
   $$
   \mathrm{Re}(1 - s) = 1 - \mathrm{Re}(s) \in (0, 1)
   $$
   이므로 $1 - s \neq 1$이다.
2. **아르키메데스 감마 인자의 무영점 확인**:
   $L(s, \chi)$의 함수방정식에 등장하는 아르키메데스 인자 $\gamma_\chi(s) = \Gamma_{\mathbb{R}}(s + \delta_\chi)$ ($\delta_\chi \in \{0, 1\}$)를 살펴보자. $\delta_\chi \ge 0$이고 $\mathrm{Re}(s) > 0$이므로
   $$
   \mathrm{Re}(s + \delta_\chi) = \mathrm{Re}(s) + \delta_\chi \ge \mathrm{Re}(s) > 0
   $$
   이다. 앞서 확인했듯 우반평면 $\mathrm{Re}(z) > 0$에서 $\Gamma_{\mathbb{R}}(z)$는 극점도 영점도 갖지 않으므로 반드시 **$\gamma_\chi(s) \neq 0$이다.**
3. **함수방정식에 의한 영점 반사**:
   베른하르트 리만(1859)과 아돌프 후르비츠(1882)가 확립한 디리클레 $L$-함수의 함수방정식 귀결([`02_analytic_number_theory/01`단원 정리 1.4(2)](../textbook/02_analytic_number_theory/01_zeta_and_dirichlet_l_functions.md), 출처 및 비원시 지표를 포함한 증명은 [`appendix/01` 함수방정식 문서](../appendix/01_analytic_theorems/functional_equation_of_l_functions.md)의 정리 B(3) 참고)에 의하면, $\mathrm{Re}(s) \neq 0$이고 $s \neq 1$인 점에서 $L(s, \chi) = 0$일 때 반드시 $\gamma_\chi(s) = 0$이거나 $L(1 - s, \chi^{-1}) = 0$이어야 한다. 그런데 2단계에서 $\gamma_\chi(s) \neq 0$임을 보였으므로 선택지는 단 하나뿐이다:
   $$
   L(1 - s, \chi^{-1}) = 0
   $$
   (여기서 역지표 $\chi^{-1}(n) = \overline{\chi(n)}$ 역시 법 $N$의 복소 디리클레 지표이다.)
4. **양쪽 반평면 무영점 가정을 통한 $\mathrm{Re}(s) = \frac{1}{2}$ 압축**:
   - 만약 $\mathrm{Re}(s) > \frac{1}{2}$이라면, $s \neq 1$이므로 명제 1.3의 반평면 무영점 가정을 $(N, \chi, s)$에 적용했을 때 $L(s, \chi) \neq 0$이 나와 $L(s, \chi) = 0$과 모순된다. 따라서 **$\mathrm{Re}(s) \le \frac{1}{2}$이어야** 한다.
   - 똑같이 만약 $\mathrm{Re}(1 - s) > \frac{1}{2}$이라면, 1단계에서 확인한 $1 - s \neq 1$ 덕분에 반평면 무영점 가정을 $(N, \chi^{-1}, 1 - s)$에 적용할 수 있고, 그러면 $L(1 - s, \chi^{-1}) \neq 0$이 나와 3단계의 $L(1 - s, \chi^{-1}) = 0$과 모순된다. 따라서 $1 - \mathrm{Re}(s) = \mathrm{Re}(1 - s) \le \frac{1}{2}$, 즉 **$\mathrm{Re}(s) \ge \frac{1}{2}$이어야** 한다.
   - 두 부등식 $\mathrm{Re}(s) \le \frac{1}{2}$과 $\mathrm{Re}(s) \ge \frac{1}{2}$을 결합하면 **$\mathrm{Re}(s) = \frac{1}{2}$을** 얻는다. 이로써 정리 1.1(2)가 증명되었고, 원시 지표에 관한 정리 1.1(3)은 정리 1.1(2)의 특수한 경우로서 즉시 따라 나온다.

#### (b) 리만 $\zeta$-함수의 비자명 영점 (정리 1.2 도출)

이제 복소수 $s \in \mathbb{C}$가 $\zeta(s) = 0$, $s \neq 1$, 그리고 $s \notin \{-2, -4, -6, \dots\}$을 만족한다고 가정하자.

1. **원점 $s = 0$ 자동 배제**:
   리만 제타 함수의 해석적 연속에서 원점의 값은 $\zeta(0) = -\frac{1}{2} \neq 0$이다([`appendix/01` 함수방정식 문서](../appendix/01_analytic_theorems/functional_equation_of_l_functions.md) 정리 A(2) 유도 참고). 가정에서 $\zeta(s) = 0$이므로 반드시 **$s \neq 0$이다.**
2. **완비 제타 함수 $\Lambda(s) = 0$과 대칭 반사 $\zeta(1 - s) = 0$ 도출**:
   $z \neq 0$인 모든 복소수에서 완비 제타 함수 $\Lambda(z) := \Gamma_{\mathbb{R}}(z)\zeta(z)$는 $\zeta(z) = \Lambda(z)/\Gamma_{\mathbb{R}}(z)$를 만족한다. 여기서 $\Gamma_{\mathbb{R}}(z)$가 단순극점을 갖는 지점 — 원문 및 Lean 4 형식화에서처럼 극점에서 역수를 $0$으로 할당하는 규약으로 읽으면 $\Gamma_{\mathbb{R}}(z) = 0$이 되는 지점 — 은 오직 $z \in \{0, -2, -4, \dots\}$뿐이다([`01_complex_analysis/03`단원 1.3절](../textbook/01_complex_analysis/03_gamma_and_laplace_mellin.md)).
   우리는 이미 1단계와 가정으로부터 $s \neq 0$이고 모든 $n \ge 1$에 대해 $s \neq -2n$임을 알고 있으므로, 점 $s$에서 $\Gamma_{\mathbb{R}}(s)$는 극점이 아닌 $0$ 아닌 유한 복소수 값($\Gamma_{\mathbb{R}}(s) \neq 0$)을 갖는다. 따라서 $\zeta(s) = 0$으로부터
   $$
   \Lambda(s) = \Gamma_{\mathbb{R}}(s)\zeta(s) = 0
   $$
   을 얻는다. 이제 리만의 함수방정식 $\Lambda(1 - s) = \Lambda(s) = 0$과 가정 $s \neq 1$(따라서 $1 - s \neq 0$)을 결합하면 대칭점에서도
   $$
   \zeta(1 - s) = \frac{\Lambda(1 - s)}{\Gamma_{\mathbb{R}}(1 - s)} = 0
   $$
   이 성립한다(실제로 $1 - s \neq 0$에서 만약 $1 - s \in \{-2, -4, \dots\}$라면 분모 $\Gamma_{\mathbb{R}}(1 - s)$가 단순극점이 되어 $\zeta(1 - s) = 0$이고, 그렇지 않다면 분모가 $0$ 아닌 유한 복소수이고 분자 $\Lambda(1 - s) = 0$이므로 역시 $\zeta(1 - s) = 0$이다).
3. **법 $1$의 주지표 $L(z, 1) = \zeta(z)$로의 귀착**:
   리만 제타 함수 $\zeta(z)$는 법 $N = 1$에 대한 유일한(주) 디리클레 지표 $1$의 $L$-함수 $L(z, 1)$과 정확히 일치한다. 따라서 $z \neq 1$이고 $\zeta(z) = 0$인 임의의 복소수 $z \in \mathbb{C}$에 반평면 무영점 가정($N = 1, \chi = 1$)을 대입하면 즉시 $\mathrm{Re}(z) \le \frac{1}{2}$을 얻는다.
   - 먼저 $z = s$를 대입하면(가정에서 $s \neq 1$이고 $\zeta(s) = 0$이므로) **$\mathrm{Re}(s) \le \frac{1}{2}$이다.**
   - 다음으로 $z = 1 - s$를 대입하면(1단계의 $s \neq 0$에 의해 $1 - s \neq 1$이고 2단계에서 $\zeta(1 - s) = 0$이므로) $1 - \mathrm{Re}(s) = \mathrm{Re}(1 - s) \le \frac{1}{2}$, 즉 **$\mathrm{Re}(s) \ge \frac{1}{2}$이다.**
   두 부등식을 합치면 **$\mathrm{Re}(s) = \frac{1}{2}$이** 도출되어 정리 1.2의 증명이 완성된다. $\square$

---

## 1.3 증명의 전역 논리 의존성 아키텍처 (Global Dependency Architecture)

명제 1.3 덕분에 이제 우리의 모든 화력은 오직 **정리 1.1(1)(우반평면 $\mathrm{Re}(s) > \frac{1}{2}$에서의 무영점성) 하나를 증명하는 데** 집중할 수 있다. 원문의 Figure 1.1은 앞으로 펼쳐질 제2장~제7장의 증명이 어떻게 두 갈래(좌측의 해석적 환원 날개와 우측의 원분 CM 체·보형 산술 트리)에서 출발하여 하나의 결론으로 합류하는지 평면 비교차 그래프(Planar DAG)로 제시한다.

```mermaid
flowchart TD
    Ana["<b>해석적 예비 이론</b><br/>이차 비틀림 분리 · 단측 란다우 보조정리 · 타우버 추정"]
    Sec2["<b>제2장: 해석적 환원</b><br/>R_q(y)의 다중로그 감쇠 및 단측 무영점 판정법 (정리 2.1~2.5)"]

    CM["<b>CM 수체 및 높이 예비 이론</b><br/>원분 탑 E = K(ζ_q1) · 아다마르/피셔 부등식 · 유리수 곱 공식"]
    Sec3["<b>제3장: 허용 데이터와 비틀린 격자</b><br/>허용 데이터 존재성 및 비틀린 격자 곱 공식 (정리 3.1, 3.4)"]

    Sec5["<b>제5장</b><br/>형식군 미분 가분성 · 반복 시소 · 헤케 초등인자"]
    Sec6["<b>제6장</b><br/>스펙트럼 이차 모멘트 · 대역 큰 체"]
    Sec7["<b>제7장</b><br/>사슬 행렬식 · 비교 연산자 · 갈루아/셀머 합동"]

    ThmA["<b>정리 A</b><br/>짧은 적분 형식 생성 및 정규화 지표 상계"]
    ThmB["<b>정리 B</b><br/>적은 수의 G-평행이동에 의한 차원 덮개"]
    ThmC["<b>정리 C</b><br/>긴 적분 기저에 대한 공부피 하계"]

    Star["<b>정리 4.2: 주 부등식 (*)</b><br/>m · rem ≤ f a log⁵ b (거대 주항 d_T · M 완전 상쇄)"]
    OneSided["<b>정리 4.3: 단측 소수 나머지 상계 및 우반평면 무영점성</b><br/>R_q0(y) ≤ y^(-1/2 + ε) ⇒ Re(s) > 1/2 에서 L(s, χ) ≠ 0"]
    Main["<b>정리 1.1 & 정리 1.2: GRH 및 RH 완결</b><br/>명제 1.3에 의해 임계선 Re(s) = 1/2 위로 확정"]

    Ana --> Sec2
    CM --> Sec3
    Sec3 --> Sec5
    Sec3 --> Sec6
    Sec3 --> Sec7

    Sec5 --> ThmA
    Sec6 --> ThmB
    Sec7 --> ThmC

    ThmA ==> Star
    ThmB ==> Star
    ThmC ==> Star

    Sec2 ==> OneSided
    Star ==> OneSided
    OneSided ==> Main
```

> **그림 1.2 (원문 Figure 1.1 대응)**: 해석적 예비 이론과 원분 CM 체 예비 이론에서 출발하여 일반화 리만 가설(정리 1.1) 및 리만 가설(정리 1.2)에 도달하는 전역 논리 의존성 아키텍처.

이 아키텍처의 두 축이 어떻게 맞물리는지 핵심 역할을 짚어 두자.

1. **좌측 날개 — 해석적 환원 ([제2장](./02_analytic_reduction.md))**:
   복소평면의 영점 부재 명제 "$L(s, \chi) \neq 0$ ($\mathrm{Re}(s) > \frac{1}{2}$)"를 실수 반직선 위의 가중 소수 거듭제곱 나머지 함수 $R_{q_0}(y)$에 대한 **단측 상계 부등식** $R_{q_0}(y) \le y^{-1/2 + \varepsilon}$으로 번역한다(정리 2.3). 동시에 고전적 무영점 영역과 정량적 타우버 정리로 임의 다중로그 감쇠 $|R_q(y)| \le (\log y)^{-B}$(정리 2.5)를 준비하여 제4.3절에서 중간 척도 $x_1$의 잔여 오차를 소거할 발판을 마련한다.
2. **우측 트리 — 비틀린 격자와 세 산술 기둥 (제3장 ~ 제7장)**:
   제3장에서 원분 CM 체 $E = K(\zeta_{q_1})$ 위의 허용 데이터와 유리수 곱 공식에 기반한 비틀린 격자 높이 부등식(정리 3.4)을 세운 뒤, 부정부호 유니타리 군 위의 좋은 보형 형식 공간 $V_Y$에서 세 핵심 정리 — **정리 A** (짧고 적분적인 원천 벡터들의 상계, 제5장), **정리 B** (유한 몫군 $\mathfrak{G}$의 적은 평행이동에 의한 차원 덮개, 제6장), **정리 C** (긴 적분 기저에 대한 공부피 하계, 제7장) — 를 증명한다. 제4장에서 이 셋을 마주 세우면 거대한 주 높이항 $d_T \mathcal{M}$이 양변에서 정확히 상쇄되어 **주 부등식 $(*)$**: $m \cdot \mathrm{rem} \le f a \log^5 b$(정리 4.2)가 도출되고, 사슬 길이 $m \approx \sqrt{x}$로 나누어 마침내 좌측 날개가 기다리던 단측 상계 $R_{q_0}(y) \le y^{-1/2 + \varepsilon}$(정리 4.3)과 정리 1.1·1.2의 증명이 하나로 닫힌다.

---

## 제1장 참고 교재 및 부록 길잡이

본 장을 읽으며 기초 개념이나 고전 정리의 증명을 더 깊이 확인하고 싶을 때는 아래 연결표를 따라 바로 이동할 수 있다.

| 본문 개념 및 정리 | 연결되는 기초 교과서 (`textbook/`) | 연결되는 고전 정리 부록 (`appendix/`) |
| :--- | :--- | :--- |
| 복소평면 구역(임계띠·임계선), $s \mapsto 1 - s$ 기하학, 오일러 인자의 허수축 영점 | [`00_bridge/01`단원](../textbook/00_bridge/01_complex_plane_and_euler.md) | — |
| 감마함수 $\Gamma(s)$와 완비 인자 $\Gamma_{\mathbb{R}}(z)$, $\gamma_\chi(s)$의 극점 및 무영점성 | [`01_complex_analysis/03`단원 1절](../textbook/01_complex_analysis/03_gamma_and_laplace_mellin.md) | [`cauchy_analyticity_and_gamma_function.md`](../appendix/01_analytic_theorems/cauchy_analyticity_and_gamma_function.md) |
| 디리클레 지표 $\chi$, 원시·유도 지표, $L(s, \chi)$와 $\zeta(s)$의 해석적 연속 및 함수방정식 | [`02_analytic_number_theory/01`단원](../textbook/02_analytic_number_theory/01_zeta_and_dirichlet_l_functions.md) | [`functional_equation_of_l_functions.md`](../appendix/01_analytic_theorems/functional_equation_of_l_functions.md) |

이제 다음 장인 **[제2장: 해석적 환원과 단측 무영점 판정법](./02_analytic_reduction.md)** 으로 넘어가, 우반평면 무영점 문제가 어떻게 절댓값 기호 없는 단측 소수 합 상계 $R_{q_0}(y) \le y^{\beta - 1}$로 탈바꿈하는지 살펴보자.
