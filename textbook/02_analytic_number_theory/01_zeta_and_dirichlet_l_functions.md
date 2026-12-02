# 01. 리만 제타 함수, 디리클레 지표와 $L$-함수, 함수방정식

> **상위 목차**: [`textbook/02_analytic_number_theory/`](./README.md) | **선수 단원**: [`00_bridge/02`단원](../00_bridge/02_modular_arithmetic_and_primes.md), [`01_complex_analysis/`](../01_complex_analysis/README.md) | **다음 단원**: [`02_von_mangoldt_and_abel_summation.md`](./02_von_mangoldt_and_abel_summation.md)

## 단원 개요

소수 $2, 3, 5, 7, 11, \dots$은 수직선 위에 징검다리처럼 뚝뚝 끊어져 놓인 이산적인(Discrete) 수들이고, 앞 파트 [`01_complex_analysis/`](../01_complex_analysis/README.md)에서 배운 정칙함수와 미적분은 매끄럽게 이어진 연속적인(Continuous) 세계의 언어이다. 전혀 달라 보이는 이 두 세계를 하나로 잇는 다리가 바로 **리만 제타 함수(Riemann zeta function)** $\zeta(s)$와 **디리클레 $L$-함수(Dirichlet $L$-function)** $L(s, \chi)$이다.

본 단원에서는 먼저 모든 자연수가 소수들의 곱으로 유일하게 분해된다는 '산술의 기본 정리'가 어떻게 **오일러 곱(Euler product)이라는** 무한 곱 항등식으로 번역되는지 살펴본다. 이어서 라디오 다이얼을 돌려 여러 방송 전파 중 원하는 주파수 하나만 깨끗하게 골라내듯, **디리클레 지표(Dirichlet character)의 직교성(Orthogonality)이** 어떻게 원하는 나머지 칸($n \equiv 1 \pmod q$)의 소수들만 정밀하게 추출하는지 직접 증명한다. 마지막으로 $s$와 $1 - s$를 거울처럼 대칭시키는 **함수방정식(Functional equation)을** 익히고 나면, **주증명 제1장 전체를 처음부터 끝까지 자력으로 완독할 수 있다.**

---

## 1. 오일러 곱과 리만 제타 함수 $\zeta(s)$

### 1.1 산술의 기본 정리의 해석학적 초상화: 제타 급수와 오일러 곱

복소수 변수 $s = \sigma + it$ ($\sigma = \mathrm{Re}(s)$, $t = \mathrm{Im}(s)$)에 대하여, 모든 자연수 $n = 1, 2, 3, \dots$의 복소 거듭제곱 $n^{-s} = e^{-s\log n}$을 차례로 더한 무한급수를 **리만 제타 함수(Riemann zeta function)라** 부른다.

$$
\zeta(s) := \sum_{n=1}^{\infty} \frac{1}{n^s} = 1 + \frac{1}{2^s} + \frac{1}{3^s} + \frac{1}{4^s} + \cdots \qquad (\mathrm{Re}(s) > 1)
$$

[`00_bridge/01`단원 3.1절](../00_bridge/01_complex_plane_and_euler.md)에서 확인했듯이 일반항의 절댓값은 허수부 $t$와 무관하게 $|n^{-s}| = n^{-\sigma}$이다. $\sigma = \mathrm{Re}(s) > 1$일 때 단조감소 함수 $y = x^{-\sigma}$의 그래프와 직사각형 넓이를 비교하면

$$
\sum_{n=1}^{N} \frac{1}{n^\sigma} = 1 + \sum_{n=2}^{N} \frac{1}{n^\sigma} \le 1 + \int_1^{N} x^{-\sigma}\,dx = 1 + \frac{1 - N^{1-\sigma}}{\sigma - 1} < 1 + \frac{1}{\sigma - 1}
$$

이므로, 우반평면 $\mathrm{Re}(s) > 1$ 전체에서 급수가 절대수렴하며(임의의 닫힌 반평면 $\mathrm{Re}(s) \ge 1 + \varepsilon$에서 균등수렴하므로) 정칙함수를 정의한다.

1737년 레온하르트 오일러(Leonhard Euler)는 각 소수 $p = 2, 3, 5, 7, \dots$마다 공비가 $p^{-s}$인 무한등비급수

$$
\frac{1}{1 - p^{-s}} = 1 + \frac{1}{p^s} + \frac{1}{p^{2s}} + \frac{1}{p^{3s}} + \cdots \qquad (|p^{-s}| = p^{-\sigma} < 1)
$$

를 세운 뒤, 모든 소수에 걸쳐 이 괄호들을 곱해 보는 경이로운 실험을 수행했다.

$$
\left(1 + \frac{1}{2^s} + \frac{1}{4^s} + \frac{1}{8^s} + \cdots\right)\left(1 + \frac{1}{3^s} + \frac{1}{9^s} + \cdots\right)\left(1 + \frac{1}{5^s} + \frac{1}{25^s} + \cdots\right)\cdots
$$

이 무한히 많은 괄호들을 분배법칙으로 전개할 때 어떤 항들이 만들어지는지 직접 눈으로 따라가 보자.
- 모든 괄호에서 $1$을 택하면 $1 \cdot 1 \cdot 1 \cdots = \frac{1}{1^s}$이 나온다.
- 첫째 괄호에서 $\frac{1}{4^s} = \frac{1}{2^{2s}}$, 둘째 괄호에서 $\frac{1}{3^s}$, 나머지 모든 소수 괄호에서 $1$을 택해 곱하면 지수법칙에 의해 $\frac{1}{(2^2 \cdot 3)^s} = \frac{1}{12^s}$이 나온다.
- **산술의 기본 정리(Fundamental theorem of arithmetic)** 에 의해 $2$ 이상의 모든 자연수 $n$은 소수들의 거듭제곱 곱 $n = p_1^{a_1} p_2^{a_2} \cdots p_k^{a_k}$으로 **단 한 가지 방식으로만** 소인수분해된다. 따라서 전개식에는 모든 자연수 $n \ge 1$에 대한 $\frac{1}{n^s}$이 **하나도 빠짐없이, 그리고 중복 없이 정확히 한 번씩만** 등장한다.

이 관찰을 유한 절단 체(Sieve) 논리로 엄밀하게 다듬으면 오일러 곱 공식과 함께 우반평면 $\mathrm{Re}(s) > 1$에서의 무영점성이 단번에 증명된다.

**정리 1.1 (리만 제타 함수의 오일러 곱 공식과 $\mathrm{Re}(s) > 1$ 무영점성)**
실수부가 $1$보다 큰 모든 복소수 $s \in \mathbb{C}$ ($\mathrm{Re}(s) > 1$)에 대하여 다음 **오일러 곱(Euler product)** 항등식이 성립하며, $\zeta(s)$는 $\mathrm{Re}(s) > 1$에서 절대 $0$이 되지 않는다($\zeta(s) \neq 0$).

$$
\zeta(s) = \prod_{p \text{ 소수}} \frac{1}{1 - p^{-s}} := \lim_{P \to \infty} \prod_{p \le P} \frac{1}{1 - p^{-s}}, \qquad \zeta(s) \neq 0 \quad (\mathrm{Re}(s) > 1)
$$

**증명.**
$\sigma := \mathrm{Re}(s) > 1$을 고정하고 임의의 절단 자연수 $P \ge 2$를 택하자.
1. **오일러 곱 수렴 증명**: $P$ 이하의 유한 개 소수들에 대해 절대수렴하는 등비급수들을 곱하면, 그 전개식은 **소인수가 모두 $P$ 이하인 자연수들의 집합** $\mathcal{S}(P) := \{n \ge 1 : p \mid n \implies p \le P\}$ 위의 합과 정확히 일치한다.
   $$
   \prod_{p \le P} \frac{1}{1 - p^{-s}} = \prod_{p \le P}\left(\sum_{a=0}^{\infty} p^{-as}\right) = \sum_{n \in \mathcal{S}(P)} \frac{1}{n^s}
   $$
   한편 $1, 2, \dots, P$까지의 모든 자연수는 자명하게 모든 소인수가 $P$ 이하이므로 $\mathcal{S}(P)$에 이미 들어 있다. 따라서 전체 급수 $\zeta(s)$에서 위 부분곱을 빼면 $n \le P$인 항들은 모조리 지워지고 기껏해야 $n > P$인 항들만 남는다.
   $$
   \left|\zeta(s) - \prod_{p \le P} \frac{1}{1 - p^{-s}}\right| = \left|\sum_{n \notin \mathcal{S}(P)} \frac{1}{n^s}\right| \le \sum_{n = P + 1}^{\infty} \frac{1}{n^\sigma}
   $$
   $\sigma > 1$에서 수렴하는 양항급수 $\sum_{n=1}^\infty n^{-\sigma}$의 꼬리 합은 $P \to \infty$일 때 $0$으로 수렴하므로, 극한 등식 $\zeta(s) = \lim_{P \to \infty} \prod_{p \le P}(1 - p^{-s})^{-1}$이 성립한다.
2. **$\mathrm{Re}(s) > 1$ 무영점성 증명**: 무한 곱은 유한 곱과 달리 인자들이 $1$보다 작아지면서 극한이 $0$으로 수렴해 버릴 위험을 조심해야 한다. 이를 가장 초등적으로 피하는 방법은 양변에 유한 곱 $\prod_{p \le P}(1 - p^{-s})$를 곱해 보는 것이다. 첫 번째 소수 $p = 2$에 대해 $(1 - 2^{-s})\zeta(s) = \zeta(s) - 2^{-s}\zeta(s)$를 계산하면 모든 $2$의 배수 항이 정확히 지워지고, 이어서 $(1 - 3^{-s})$를 곱하면 남은 수 중 $3$의 배수가 지워진다(에라토스테네스의 체). $P$ 이하의 모든 소수에 대해 차례로 곱하면 $1$은 살아남고 $2 \le n \le P$인 모든 자연수는 적어도 하나의 소인수 $p \le P$를 가지므로 전부 소거되어
   $$
   \zeta(s) \prod_{p \le P}\big(1 - p^{-s}\big) = 1 + \sum_{\substack{n > P \\ p \mid n \implies p > P}} \frac{1}{n^s}
   $$
   를 얻는다. 꼬리 급수 수렴성에 의해 $\sum_{n > P} n^{-\sigma} \le \frac{1}{2}$이 되도록 충분히 큰 $P$를 하나 고정하면, 역삼각부등식에 의해
   $$
   \left|\zeta(s) \prod_{p \le P}\big(1 - p^{-s}\big)\right| \ge 1 - \sum_{n > P} \frac{1}{n^\sigma} \ge 1 - \frac{1}{2} = \frac{1}{2} > 0
   $$
   이다. 좌변의 곱이 $0$이 아니므로 인자인 **$\zeta(s)$ 역시 절대 $0$이 될 수 없다.** $\square$

### 1.2 $s = 1$ 극점 근방의 구조와 오일러-마스케로니 상수 $\gamma$

급수 $\zeta(s) = \sum_{n=1}^\infty n^{-s}$에 $s = 1$을 대입하면 조화급수 $1 + \frac{1}{2} + \frac{1}{3} + \cdots = +\infty$로 발산한다. $s \to 1$일 때 $\zeta(s)$가 정확히 어떤 모양으로 치솟으며, 극점 $\frac{1}{s - 1}$을 걷어 내고 나면 어떤 상수가 남는지 고등학교 정적분만으로 유도해 보자. 이 상수가 바로 주증명 제2~5장에서 결정적인 다리 역할을 하는 **오일러-마스케로니 상수(Euler–Mascheroni constant)** $\gamma$이다.

$\mathrm{Re}(s) > 1$에서 정적분 $\int_1^\infty t^{-s}\,dt = \left[\frac{t^{1-s}}{1 - s}\right]_1^\infty = \frac{1}{s - 1}$을 단위 구간 $[n, n + 1]$들의 합 $\sum_{n=1}^\infty \int_n^{n+1} t^{-s}\,dt$로 쪼개어 $\zeta(s)$에서 빼 보자.

$$
\zeta(s) - \frac{1}{s - 1} = \sum_{n=1}^{\infty} \left(\frac{1}{n^s} - \int_n^{n+1} \frac{dt}{t^s}\right) = \sum_{n=1}^{\infty} \int_n^{n+1} \left(\frac{1}{n^s} - \frac{1}{t^s}\right)dt
$$

우변의 각 적분 조각은 미적분학의 기본정리 $\frac{1}{n^s} - \frac{1}{t^s} = s\int_n^t u^{-s-1}\,du$ ($t \in [n, n + 1]$)에 의해 절댓값이 $|s|\cdot n^{-\mathrm{Re}(s) - 1}$ 이하로 눌린다. 놀랍게도 지수가 $-\mathrm{Re}(s)$에서 **$-\mathrm{Re}(s) - 1$로 $1$만큼 작아졌으므로**, 우변의 무한급수

$$
H_0(s) := \sum_{n=1}^{\infty} \int_n^{n+1} \left(\frac{1}{n^s} - \frac{1}{t^s}\right)dt
$$

는 $\mathrm{Re}(s) > 1$뿐 아니라 **더 넓은 반평면 $\mathrm{Re}(s) > 0$ 전체에서 절대·균등수렴하여 정칙함수가 된다** ([`01_complex_analysis/01`단원](../01_complex_analysis/01_holomorphic_and_meromorphic.md)의 해석적 연속). 특히 $s = 1$을 대입하면 그림 1.1(a)의 붉은 조각 넓이들의 합인 **오일러-마스케로니 상수** $\gamma$가 정확히 튀어나온다.

$$
\begin{aligned}
H_0(1) &= \lim_{N \to \infty} \sum_{n=1}^{N} \int_n^{n+1} \left(\frac{1}{n} - \frac{1}{t}\right)dt = \lim_{N \to \infty} \left(\sum_{n=1}^{N} \frac{1}{n} - \int_1^{N+1} \frac{dt}{t}\right) \\
&= \lim_{N \to \infty} \left(\sum_{n=1}^{N} \frac{1}{n} - \log N\right) =: \gamma \approx 0.5772156649\dots
\end{aligned}
$$

(여기서 $\log(N + 1) - \log N = \log\left(1 + \frac{1}{N}\right) \to 0$을 사용하였다.) 이제 주증명 제2.1절에서 정의하는 전해석 보정 함수 $E_1(s) := (s - 1)\zeta(s)$에 위 분해식 $\zeta(s) = \frac{1}{s - 1} + H_0(s)$를 대입해 보자.

$$
E_1(s) = (s - 1)\zeta(s) = 1 + (s - 1)H_0(s) \qquad (\mathrm{Re}(s) > 0)
$$

$H_0(s)$가 $s = 1$에서 정칙이므로 $E_1(s)$ 역시 $s = 1$에서 매끄러운 정칙함수이다. 이제 $s = 1$에서의 함수값과 도함수값을 차례로 읽어 내면:
1. $s = 1$을 대입하면 $E_1(1) = 1 + 0 \cdot H_0(1) = 1$이다.
2. 곱의 미분법으로 미분하면 $E_1'(s) = H_0(s) + (s - 1)H_0'(s)$이므로, $s = 1$을 대입하면 $E_1'(1) = H_0(1) + 0 = \gamma$이다.

따라서 $s = 1$에서 $E_1$의 로그 도함수 값은 정확히 오일러 상수 $\gamma$가 된다.

$$
\frac{E_1'}{E_1}(1) = \frac{\gamma}{1} = \gamma
$$

> **주증명 제2~5장 연결 ($c_1$ 상수와 차울라-셀베르그 주기 $\Omega$의 상쇄 예고)**:
> 주증명 제2.1절에서 $q = 1$($\varphi(1) = 1$, 유일한 지표 $\psi = 1$)을 평균 로그 도함수 $G_1(s) = \frac{E_{\chi_K}'}{E_{\chi_K}}(s) - \frac{E_1'}{E_1}(s) - 1$에 대입하고 $s = 1$에서의 실수부를 취하면, 방금 증명한 $\frac{E_1'}{E_1}(1) = \gamma$와 $E_{\chi_K}(s) = L(s, \chi_K)$에 의해
> $$
> c_1 := \mathrm{Re}\,G_1(1) = \mathrm{Re}\frac{L'}{L}(1, \chi_K) - \gamma - 1 = -1 - \left(\gamma - \mathrm{Re}\frac{L'}{L}(1, \chi_K)\right)
> $$
> 을 얻는다. 이 낯설어 보이는 상수 $\gamma - \mathrm{Re}\frac{L'}{L}(1, \chi_K)$는 소수 나머지항 $R_1(y)$를 $0$으로 수렴시키기 위해 뺀 상수인데, 놀랍게도 제3.1절과 제5.2절에서 CM 타원곡선의 **차울라-셀베르그 주기(Chowla–Selberg period)** $\Omega = \exp\left(\gamma - \mathrm{Re}\frac{L'}{L}(1, \chi_K)\right)\frac{2\pi}{\mathrm{rd}_E} = \exp(-1 - c_1)\frac{2\pi}{\mathrm{rd}_E}$ 속에도 한 치의 오차 없이 똑같은 모양으로 나타나 제5장 명제 5.6의 아르키메데스 주항 계산에서 극적으로 상쇄된다.

![오일러 상수 감마의 적분 기하학과 디리클레 지표 직교성 필터](../../img/02_analytic_number_theory/01_euler_gamma_and_character_filter.png)

> **그림 1.1**: (a) 조화급수의 계단 넓이 $\sum_{n=1}^N \frac{1}{n}$에서 곡선 $y = \frac{1}{t}$ 아래의 로그 넓이 $\log(N + 1)$을 빼고 남는 붉은 조각들의 무한합이 오일러-마스케로니 상수 $\gamma \approx 0.5772$로 수렴하며, 이것이 곧 $\frac{E_1'}{E_1}(1) = \gamma$가 된다. (b) 법 $q = 5$에서 $4$개의 디리클레 지표 값들의 평균. 목표 합동류 $n \equiv 1 \pmod 5$에서는 네 화살표가 모두 $+1$로 보강 간섭하여 평균 $1$을 출력하고, 다른 나머지(예: $n \equiv 2 \pmod 5$)에서는 $\{1, i, -1, -i\}$가 대칭 상쇄되어 평균 $0$이 된다.

---

## 2. 디리클레 지표(Dirichlet Character)와 지표 직교성

### 2.1 라디오 주파수 동조기처럼 작동하는 디리클레 지표

리만 제타 함수 $\zeta(s) = \sum_{n=1}^\infty n^{-s}$에는 모든 소수가 한꺼번에 섞여 들어 있다. 만약 그중에서 고정된 양의 정수 $q \ge 1$로 나누어 나머지가 $1$인 합동류 $n \equiv 1 \pmod q$ 속의 소수들만 골라내고 싶다면 어떻게 해야 할까?

1837년 페터 구스타프 르죙 디리클레(Peter Gustav Lejeune Dirichlet)는 [`00_bridge/01`단원 정리 1.4](../00_bridge/01_complex_plane_and_euler.md)에서 보았던 단위근 등비합 상쇄 원리를 곱셈군 $(\mathbb{Z}/q\mathbb{Z})^\times$([`00_bridge/02`단원 2.1절](../00_bridge/02_modular_arithmetic_and_primes.md)) 위로 옮겨 심었다. 오일러 곱 $\prod_p (1 - \chi(p)p^{-s})^{-1}$을 유지하려면 계수 $\chi(n)$이 곱셈을 보존($\chi(mn) = \chi(m)\chi(n)$)해야 하고, 법 $q$의 나머지만 보고 값을 결정하려면 주기가 $q$여야 한다. 이 두 요구사항을 결합한 함수가 바로 **디리클레 지표(Dirichlet character)이다.**

**정의 (법 $q$에 대한 복소 디리클레 지표)**
양의 정수 $q \ge 1$에 대하여, 다음 세 성질을 만족하는 함수 $\chi : \mathbb{Z} \to \mathbb{C}$를 법 $q$에 대한 **디리클레 지표(Dirichlet character modulo $q$)라** 부른다.
1. **주기성(Periodicity)**: 모든 정수 $n \in \mathbb{Z}$에 대하여 $\chi(n + q) = \chi(n)$이다.
2. **서로소 지지 조건**: $\gcd(n, q) > 1$이면 $\chi(n) = 0$이고, $\gcd(n, q) = 1$이면 $\chi(n) \neq 0$이다.
3. **완전 곱셈성(Complete multiplicativity)**: 모든 정수 $m, n \in \mathbb{Z}$에 대하여 $\chi(mn) = \chi(m)\chi(n)$이다.

위 세 공리로부터 디리클레 지표의 핵심 대수 성질들이 저절로 따라 나온다.
- **항등원 값 $\chi(1) = 1$**: $\gcd(1, q) = 1$이므로 $\chi(1) \neq 0$인데, $\chi(1) = \chi(1 \cdot 1) = \chi(1)^2$이므로 양변을 $\chi(1)$로 나누면 반드시 $\chi(1) = 1$이다.
- **단위근 값과 절댓값 $|\chi(n)| \in \{0, 1\}$**: $\gcd(n, q) = 1$이면 오일러 정리([`00_bridge/02`단원 정리 2.4](../00_bridge/02_modular_arithmetic_and_primes.md))에 의해 $n^{\varphi(q)} \equiv 1 \pmod q$이다. 주기성과 완전 곱셈성을 적용하면
  $$
  \big(\chi(n)\big)^{\varphi(q)} = \chi\big(n^{\varphi(q)}\big) = \chi(1) = 1
  $$
  이므로, $\chi(n)$은 항상 $\varphi(q)$차 단위근이며 따라서 **$|\chi(n)| = 1$이다.** 또한 단위근의 곱셈 역원은 켤레복소수이므로, 역지표 $\chi^{-1}(n) := \overline{\chi(n)}$ 역시 법 $q$의 디리클레 지표이며 $\gcd(n, q) = 1$일 때 $\chi(n)\chi^{-1}(n) = |\chi(n)|^2 = 1$을 만족한다.
- **홀짝성 매개변수 $\delta_\chi \in \{0, 1\}$**: $(-1)^2 = 1$이므로 $\chi(-1)^2 = \chi(1) = 1$, 즉 $\chi(-1) \in \{+1, -1\}$이다. 따라서 $\chi(-1) = (-1)^{\delta_\chi}$를 만족하는 지수 $\delta_\chi \in \{0, 1\}$이 유일하게 결정된다($\chi(-1) = +1$인 짝수 지표면 $\delta_\chi = 0$, $\chi(-1) = -1$인 홀수 지표면 $\delta_\chi = 1$).

대수적으로 법 $q$의 디리클레 지표는 유한 아벨군 $(\mathbb{Z}/q\mathbb{Z})^\times$에서 복소수 곱셈군 $\mathbb{C}^\times$로 가는 군 준동형사상([`00_bridge/03`단원](../00_bridge/03_sets_groups_rings_fields.md))에 $\gcd(n, q) > 1$에서의 값 $0$을 덧붙인 것과 정확히 일대일 대응하며, 유한 아벨군의 쌍대성에 의해 법 $q$의 서로 다른 디리클레 지표의 개수는 원소 개수와 똑같은 **$\varphi(q)$개이다.** 구체적인 예시와 분류 용어를 정리해 두자.

1. **주지표(Principal character, $\chi = 1$)**: 모든 법 $q \ge 1$마다 $\gcd(n, q) = 1$일 때 무조건 $+1$, $\gcd(n, q) > 1$일 때 $0$을 주는 가장 단순한 지표가 존재하며 이를 법 $q$의 **주지표라** 부르고 흔히 $1$ (또는 $\chi_0$)로 쓴다. 특히 $q = 1$일 때는 모든 정수 $n$이 $\gcd(n, 1) = 1$을 만족하므로 상수함수 $\chi(n) = 1$ 하나뿐이며, 이때 $L(s, 1) = \zeta(s)$이다.
2. **구체적 예 ($q = 5$와 르장드르 지표)**: $q = 5$일 때 $(\mathbb{Z}/5\mathbb{Z})^\times = \{1, 2, 3, 4\}$는 생성원 $2$ ($2^1 \equiv 2, 2^2 \equiv 4, 2^3 \equiv 3, 2^4 \equiv 1 \pmod 5$)로 생성되는 위수 $4$인 순환군이다. $\psi(2)$의 값을 $4$차 단위근 $\{1, i, -1, -i\}$ 중 하나로 정하면 나머지 원소의 값은 $\psi(2^k) = \psi(2)^k$로 완전히 결정되어 총 $\varphi(5) = 4$개의 지표가 만들어진다(그림 1.1(b)). 또한 홀수 소수 $d$에 대한 르장드르 기호 $\chi_K(n) = \left(\frac{n}{d}\right)$([`00_bridge/02`단원 정리 2.6](../00_bridge/02_modular_arithmetic_and_primes.md))은 주기 $d$와 완전 곱셈성을 만족하므로 법 $d$의 대표적인 실수 디리클레 지표이다.
3. **유도 지표(Induced character)와 원시 지표(Primitive character)**: 양의 정수 $q$가 더 큰 수 $q_0$의 약수($q \mid q_0$)일 때, 법 $q$의 지표 $\chi$에 추가 소인수 조건만 덮어씌워 만든 법 $q_0$의 지표
   $$
   \tilde{\chi}(n) := \begin{cases} \chi(n), & \gcd(n, q_0) = 1, \\ 0, & \gcd(n, q_0) > 1 \end{cases}
   $$
   을 $\chi$에 의해 법 $q_0$로 **유도된 지표(Induced character)라** 부른다. 반대로 $q$의 어떤 진약수 $q' \mid q$ ($q' < q$)의 지표로부터도 유도되지 않는 순수한 법 $q$ 고유 지표를 **원시 디리클레 지표(Primitive Dirichlet character)라** 한다.

### 2.2 지표 직교성과 디리클레 $L$-함수, 이차 비틀림 비주지표성

이제 법 $q$의 $\varphi(q)$개 지표를 모두 더하면 어떻게 $n \equiv 1 \pmod q$만 정확히 골라내는 스위치가 되는지 직접 증명하자.

**정리 1.2 (디리클레 지표의 직교성 필터, Orthogonality of Characters)**
양의 정수 $q \ge 1$과 임의의 정수 $n \in \mathbb{Z}$에 대하여, 법 $q$에 대한 $\varphi(q)$개의 모든 디리클레 지표 $\psi$에 걸친 평균은 다음과 같다.

$$
\frac{1}{\varphi(q)}\sum_{\psi \bmod q} \psi(n) = \mathbf{1}_{n \equiv 1 \pmod q} := \begin{cases} 1, & n \equiv 1 \pmod q, \\ 0, & n \not\equiv 1 \pmod q. \end{cases}
$$

**증명.**
합을 $S(n) := \sum_{\psi \bmod q} \psi(n)$이라 놓고 세 가지 경우로 나누어 확인한다.
1. **$\gcd(n, q) > 1$인 경우**: $n \equiv 1 \pmod q$일 수 없으며(만약 $n = 1 + kq$이면 $\gcd(n, q) = \gcd(1, q) = 1$), 정의에 의해 모든 지표 $\psi$에서 $\psi(n) = 0$이므로 $S(n) = 0$이다.
2. **$n \equiv 1 \pmod q$인 경우**: 주기성에 의해 모든 지표 $\psi$에서 $\psi(n) = \psi(1) = 1$이다. 총 $\varphi(q)$개의 지표가 모두 $1$을 더하므로 $\frac{1}{\varphi(q)}S(n) = \frac{\varphi(q)}{\varphi(q)} = 1$이다.
3. **$\gcd(n, q) = 1$이지만 $n \not\equiv 1 \pmod q$인 경우**: 유한 아벨군 $(\mathbb{Z}/q\mathbb{Z})^\times$의 항등원이 아닌 원소 $n \bmod q \neq 1 \bmod q$에 대해서는 $\psi_*(n) \neq 1$을 만족하는 법 $q$의 디리클레 지표 $\psi_*$가 적어도 하나 존재한다(유한 아벨군의 기본정리에 의해 $(\mathbb{Z}/q\mathbb{Z})^\times$는 순환군들의 직곱으로 분해되며, $n \not\equiv 1 \pmod q$이면 적어도 한 순환 성분에서 자명하지 않은 거듭제곱 $g^a$이므로 그 생성원을 단위근으로 보내고 나머지 성분을 $1$로 보내는 준동형사상을 택하면 된다).
   이제 법 $q$의 지표들의 모임은 점별 곱셈 $(\psi_1 \psi_2)(m) := \psi_1(m)\psi_2(m)$에 대하여 그 자체로 위수 $\varphi(q)$인 유한군을 이루므로, 고정된 지표 $\psi_*$를 왼쪽에 곱하는 대응 $\psi \mapsto \psi_* \psi$는 $\varphi(q)$개 지표 전체를 중복 없이 한 번씩 훑는 일대일 대응(재배열)이다. 따라서 합 $S(n)$에 $\psi_*(n)$을 곱하면
   $$
   \psi_*(n) S(n) = \sum_{\psi \bmod q} \psi_*(n)\psi(n) = \sum_{\psi \bmod q} (\psi_* \psi)(n) = \sum_{\chi \bmod q} \chi(n) = S(n)
   $$
   이다. 우변을 이항해 인수분해하면 $\big(\psi_*(n) - 1\big)S(n) = 0$인데, 선택에 의해 $\psi_*(n) - 1 \neq 0$이므로 반드시 $S(n) = 0$이다. $\square$

법 $q$의 디리클레 지표 $\chi$에 대하여 우반평면 $\mathrm{Re}(s) > 1$에서 정의되는 급수를 **디리클레 $L$-함수(Dirichlet $L$-function)라** 한다.

$$
L(s, \chi) := \sum_{n=1}^{\infty} \frac{\chi(n)}{n^s} = \prod_{p \text{ 소수}} \frac{1}{1 - \chi(p)p^{-s}} \qquad (\mathrm{Re}(s) > 1)
$$

$|\chi(n)| \le 1$이고 $\chi(mn) = \chi(m)\chi(n)$이므로, 정리 1.1의 증명에서 $n^{-s}$ 자리에 $\chi(n)n^{-s}$를 그대로 넣으면 **$\mathrm{Re}(s) > 1$에서 오일러 곱이 절대수렴하며 $L(s, \chi) \neq 0$임이** 완전히 똑같은 방식으로 증명된다. 또한 다음 절의 해석적 연속 결과에 맞추어, 주지표일 때만 나타나는 $s = 1$ 극점을 곱셈으로 제거한 **전해석 보정 함수(Entire completed/corrected $L$-function)** $E_\psi(s)$를 다음과 같이 정의한다.

$$
E_\psi(s) := \begin{cases} (s - 1)L(s, \psi), & \psi = 1 \text{ (주지표)}, \\ L(s, \psi), & \psi \neq 1 \text{ (비주지표)}. \end{cases}
$$

주증명 제2.1절 정리 2.1(1)과 제4.3절 최종 완결 증명에 직접 쓰이는 두 가지 대수적 보조정리를 여기서 깔끔하게 증명해 두자.

**정리 1.3 (유도 지표의 오일러 인자 공식과 이차 비틀림의 비주지표성)**
1. **유도 지표 변환 공식**: 양의 정수 $q \mid q_0$에 대하여 법 $q$의 지표 $\chi$가 유도한 법 $q_0$의 지표를 $\tilde{\chi}$라 하자. 그러면 유리형 연속된 두 $L$-함수는 모든 복소수 $\rho \in \mathbb{C}$ ($\chi \neq 1$ 또는 $\rho \neq 1$)에서
   $$
   L(\rho, \tilde{\chi}) = L(\rho, \chi) \prod_{\substack{p \mid q_0 \\ p \nmid q}} \big(1 - \chi(p)p^{-\rho}\big)
   $$
   을 만족한다. 특히 **우반평면 $\mathrm{Re}(\rho) > 0$에서는** 유한 곱의 모든 인자가 $0$이 아니므로 $L(\rho, \tilde{\chi}) \neq 0 \implies L(\rho, \chi) \neq 0$이다.
2. **이차 비틀림 비주지표성**: $d \neq 2$가 홀수 소수이고 양의 정수 $q \ge 1$이 $\gcd(q, d) = 1$을 만족한다고 하자. 그러면 법 $q$의 **어떤 디리클레 지표 $\psi$를 가져오더라도**, 법 $d$의 르장드르 지표 $\chi_K(n) = \left(\frac{n}{d}\right)$를 곱한 법 $qd$의 지표 $(\psi\chi_K)(n) := \psi(n)\chi_K(n)$은 **법 $qd$에서 절대 주지표가 될 수 없다.** 따라서 모든 $\psi \bmod q$에 대하여 $E_{\psi\chi_K}(s) = L(s, \psi\chi_K)$이다.

**증명.**
(1) 먼저 $\mathrm{Re}(\rho) > 1$에서 오일러 곱을 비교하자. 소수 $p$가 $q$를 나누면 $p \mid q_0$도 성립하므로 $\chi(p) = \tilde{\chi}(p) = 0$이다. 소수 $p$가 $q_0$를 나누지 않으면 $\gcd(p, q_0) = 1$이므로 $\tilde{\chi}(p) = \chi(p)$이다. 오직 **$p \mid q_0$이면서 $p \nmid q$인 유한 개의 소수에서만** $\tilde{\chi}(p) = 0$이 되어 오일러 인자 $(1 - \chi(p)p^{-\rho})^{-1}$이 $1$로 빠진다. 따라서 $\mathrm{Re}(\rho) > 1$에서 등식이 성립하고, 양변이 $\mathbb{C} \setminus \{1\}$ 위의 정칙함수이므로 [`01_complex_analysis/01`단원 정리 1.2](../01_complex_analysis/01_holomorphic_and_meromorphic.md)(항등 정리)에 의해 전체 영역에서 항등적으로 일치한다. 나아가 $\mathrm{Re}(\rho) > 0$이면 [`00_bridge/01`단원 정리 1.5(1)](../00_bridge/01_complex_plane_and_euler.md)에 의해 각 소수 인자가 $|1 - \chi(p)p^{-\rho}| \ge 1 - 2^{-\mathrm{Re}(\rho)} > 0$을 만족하므로, 좌변 $L(\rho, \tilde{\chi}) \neq 0$이면 우변의 $L(\rho, \chi)$도 절대 $0$이 될 수 없다.
(2) 먼저 $\psi\chi_K$는 주기 $qd$와 완전 곱셈성을 가지며, $\gcd(n, qd) = 1 \iff \gcd(n, q) = 1$이고 $\gcd(n, d) = 1$이므로 정확히 법 $qd$의 디리클레 지표를 이룬다. 만약 $\psi\chi_K$가 법 $qd$의 주지표라면 $\gcd(n, qd) = 1$인 모든 정수 $n$에서 $(\psi\chi_K)(n) = +1$이어야 한다.
그런데 $d \ge 3$은 홀수 소수이므로 [`00_bridge/02`단원 3.1절](../00_bridge/02_modular_arithmetic_and_primes.md)에서 보았듯이 법 $d$의 이차비잉여가 정확히 $\frac{d - 1}{2} \ge 1$개 존재한다. 그중 하나를 택해 $b \in \{1, \dots, d - 1\}$ ($\chi_K(b) = -1$, $\gcd(b, d) = 1$)라 하자. 가정에서 $\gcd(q, d) = 1$이므로 중국인의 나머지 정리([`00_bridge/02`단원 정리 2.2](../00_bridge/02_modular_arithmetic_and_primes.md))에 의해 연립합동식

$$
n \equiv 1 \pmod q, \qquad n \equiv b \pmod d
$$

를 동시에 만족하는 정수 $n$이 존재한다. 이때 $n \equiv 1 \pmod q \implies \gcd(n, q) = 1$이고 $n \equiv b \pmod d \implies \gcd(n, d) = \gcd(b, d) = 1$이므로 분명히 **$\gcd(n, qd) = 1$이다.** 하지만 이 $n$에서 지표 값을 직접 계산해 보면

$$
(\psi\chi_K)(n) = \psi(n)\chi_K(n) = \psi(1)\chi_K(b) = 1 \cdot (-1) = -1 \neq +1
$$

이므로 법 $qd$의 주지표가 절대 될 수 없다. $\square$

---

## 3. 완비 $L$-함수와 함수방정식(Functional Equation)

### 3.1 무한 자리의 감마 인자와 거울 대칭 $s \leftrightarrow 1 - s$

오일러 곱 $\prod_p (1 - \chi(p)p^{-s})^{-1}$은 모든 유한 소수 $p = 2, 3, 5, \dots$의 기여를 공평하게 곱해 놓았지만, 아직 유리수의 '보통 크기(무한 자리, Archimedean place)'에 해당하는 인자가 빠져 있다. 1859년 리만과 1882년 아돌프 후르비츠(Adolf Hurwitz)는 [`01_complex_analysis/03`단원 정리 3.1](../01_complex_analysis/03_gamma_and_laplace_mellin.md)에서 다룬 **완비 아르키메데스 인자**

$$
\Gamma_{\mathbb{R}}(z) := \pi^{-z/2}\Gamma\left(\frac{z}{2}\right), \qquad \gamma_\chi(s) := \Gamma_{\mathbb{R}}(s + \delta_\chi) \quad \big(\chi(-1) = (-1)^{\delta_\chi},\; \delta_\chi \in \{0, 1\}\big)
$$

를 곱해 주면 함수가 복소평면 전체로 해석적 연속될 뿐 아니라 직선 $\mathrm{Re}(s) = \frac{1}{2}$을 기준으로 완벽한 $s \leftrightarrow 1 - s$ 거울 대칭을 이룬다는 사실을 증명하였다. 주증명 제1장에서 사용하는 정확한 형태를 정리하자.

**정리 1.4 (리만 제타 함수와 디리클레 $L$-함수의 해석적 연속 및 함수방정식)** *(B. Riemann, 1859; A. Hurwitz, 1882 — 상세 증명 스케치는 [`appendix/01` 함수방정식 문서](../../appendix/01_analytic_theorems/functional_equation_of_l_functions.md) 참고)*
1. **완비 리만 제타 함수의 대칭성**: 완비 제타 함수 $\Lambda(s) := \Gamma_{\mathbb{R}}(s)\zeta(s)$는 $s = 0, 1$에서의 단순극점을 제외한 $\mathbb{C} \setminus \{0, 1\}$ 전체의 정칙함수로 유일하게 확장되며 대칭식
   $$
   \Lambda(s) = \Lambda(1 - s)
   $$
   를 만족한다. 또한 $\zeta(s)$는 $s = 1$에서의 단순극점 외에는 $\mathbb{C}$ 전체에서 정칙이며, 특히 원점에서 **$\zeta(0) = -\frac{1}{2} \neq 0$이다.**
2. **디리클레 $L$-함수의 해석적 연속과 영점 반사**: 임의의 양의 정수 $N \ge 1$과 법 $N$에 대한 복소 디리클레 지표 $\chi$에 대하여, $L(s, \chi)$는 $\chi = 1$일 때만 $s = 1$에서 단순극점을 갖고 $\chi \neq 1$일 때는 전해석함수로 확장된다(즉 모든 지표에서 $E_\chi(s)$는 항등적으로 $0$이 아닌 전해석함수이다). 또한 **$\mathrm{Re}(s) \neq 0$이고 $s \neq 1$인 모든 복소수 $s \in \mathbb{C}$에 대하여**, 만약 $L(s, \chi) = 0$이면 반드시
   $$
   \gamma_\chi(s) = 0 \qquad \text{또는} \qquad L(1 - s, \chi^{-1}) = 0
   $$
   이 성립한다(여기서 $\gamma_\chi(s) = 0$ 분기는 음의 정수 극점에서 자명한 영점이 생기는 경우를 포괄하는 표기이며, 특히 $\mathrm{Re}(s) > 0$에서는 [`01_complex_analysis/03`단원 정리 3.1(2)](../01_complex_analysis/03_gamma_and_laplace_mellin.md)에 의해 $\gamma_\chi(s)$가 정칙이고 $\gamma_\chi(s) \neq 0$이므로 무조건 **$L(1 - s, \chi^{-1}) = 0$이** 성립한다).

> **왜 정리 1.4(2)에 조건 $\mathrm{Re}(s) \neq 0$이 붙어 있을까? (비원시 지표의 허수축 오일러 영점)**:
> 만약 $\chi$가 원시 지표라면 완비 함수방정식 $\Lambda(s, \chi) = \varepsilon(\chi)\Lambda(1 - s, \chi^{-1})$이 예외 없이 깔끔하게 성립한다. 그러나 일반 법 $N$의 비원시 지표 $\chi$는 도체 $q \mid N$의 원시 지표 $\chi^*$에 유한 개의 국소 오일러 인자 $\prod_{p \mid N, p \nmid q}(1 - \chi^*(p)p^{-s})$를 곱한 함수이다(정리 1.3(1)). $\chi^*(p) = e^{i\alpha}$ ($|\chi^*(p)| = 1$)일 때 인자 $1 - e^{i\alpha}p^{-s} = 0$을 풀면 **허수축 $\mathrm{Re}(s) = 0$ 위의 주기적인 점들** $s = i\frac{\alpha + 2\pi k}{\log p}$ ($k \in \mathbb{Z}$)에서 여분의 영점이 생겨난다. 그런데 이 점들을 거울 반사한 $1 - s$는 직선 $\mathrm{Re}(1 - s) = 1$ 위에 놓이며, 거기서는 $L(1 - s, \chi^{-1}) \neq 0$이어서 대칭이 깨진다. 반대로 **임계띠 $0 < \mathrm{Re}(s) < 1$ 내부에서는** 자동으로 $\mathrm{Re}(s) \neq 0$이어서 허수축의 가짜 오일러 영점이 완전히 배제되므로, 원시 지표든 비원시 지표든 구분할 필요 없이 완벽한 영점 반사 $L(s, \chi) = 0 \implies L(1 - s, \chi^{-1}) = 0$을 쓸 수 있다.

### 3.2 주증명 명제 1.3 완전 해부: 왜 '우반평면 무영점성'만 보이면 끝나는가?

이제 이 단원의 결실로서, 주증명 제1장 1.2절의 유일한 증명 명제인 **명제 1.3의** 논리를 처음부터 끝까지 따라가 보자.

- **가정(정리 1.1(1) — 제4.3절에서 최종 증명할 목표)**: 모든 양의 정수 $N \ge 1$, 법 $N$의 모든 디리클레 지표 $\chi$, 그리고 $\mathrm{Re}(z) > \frac{1}{2}$이면서 ($\chi \neq 1$ 또는 $z \neq 1$)인 모든 복소수 $z \in \mathbb{C}$에 대하여 **$L(z, \chi) \neq 0$이다.** (여기서 $\chi = 1$이고 $z = 1$인 단 한 점만 제외하는 이유는 주지표의 유일한 단순극점이 $z = 1$에 위치하여 유한 복소수 값이 정의되지 않으며, Lean 4처럼 극점에 기본값 $0$을 배정하는 총함수 규약에서도 가짜 영점으로 혼동되지 않게 하기 위함이다.)

이 가정 하나만 주어지면 일반화 리만 가설(정리 1.1(2)~(3))과 리만 가설(정리 1.2)이 다음과 같이 순식간에 도출된다([`00_bridge/01`단원 그림 1.1](../00_bridge/01_complex_plane_and_euler.md)의 거울 대칭 그림을 함께 떠올려 보자).

1. **디리클레 $L$-함수의 임계띠 영점 (명제 1.3(a))**:
   임계띠 $0 < \mathrm{Re}(s) < 1$ 안의 점 $s$에서 $L(s, \chi) = 0$이라 하자.
   - $0 < \mathrm{Re}(s) < 1$이므로 $\mathrm{Re}(s) \neq 0$이고 $s \neq 1$이며, 대칭점 $1 - s$ 역시 $\mathrm{Re}(1 - s) = 1 - \mathrm{Re}(s) \in (0, 1)$이므로 $1 - s \neq 1$이다.
   - 또한 $\delta_\chi \in \{0, 1\}$이므로 $\mathrm{Re}(s + \delta_\chi) \ge \mathrm{Re}(s) > 0$이어서 감마 인자는 $\gamma_\chi(s) \neq 0$이다. 따라서 정리 1.4(2)에 의해 대칭점에서도 반드시 **$L(1 - s, \chi^{-1}) = 0$이다.**
   - 만약 $\mathrm{Re}(s) > \frac{1}{2}$이라면($s \neq 1$이므로) 우반평면 무영점 가정에 의해 $L(s, \chi) \neq 0$이 되어 모순이다. 그러므로 **$\mathrm{Re}(s) \le \frac{1}{2}$이어야** 한다.
   - 똑같이 만약 $\mathrm{Re}(1 - s) > \frac{1}{2}$이라면($1 - s \neq 1$이므로) 쌍 $(\chi^{-1}, 1 - s)$에 우반평면 무영점 가정을 적용해 $L(1 - s, \chi^{-1}) \neq 0$이 되어 모순이다. 그러므로 $1 - \mathrm{Re}(s) = \mathrm{Re}(1 - s) \le \frac{1}{2}$, 즉 **$\mathrm{Re}(s) \ge \frac{1}{2}$이어야** 한다.
   - 두 부등식 $\mathrm{Re}(s) \le \frac{1}{2}$과 $\mathrm{Re}(s) \ge \frac{1}{2}$을 합치면 단 하나의 결론 **$\mathrm{Re}(s) = \frac{1}{2}$만** 남는다.

2. **리만 제타 함수의 비자명 영점 (명제 1.3(b))**:
   이번에는 임계띠라는 가정조차 미리 두지 않고, 단지 $\zeta(s) = 0$, $s \neq 1$, 그리고 음의 짝수 자명한 영점이 아니라는 조건($s \notin \{-2, -4, -6, \dots\}$)만 가정하자.
   - 정리 1.4(1)에서 **$\zeta(0) = -\frac{1}{2} \neq 0$이므로** 자동으로 $s \neq 0$이다.
   - $s \notin \{0, -2, -4, \dots\}$이므로 [`01_complex_analysis/03`단원 정리 3.1(2)](../01_complex_analysis/03_gamma_and_laplace_mellin.md)에 의해 $\Gamma_{\mathbb{R}}(s)$는 $s$에서 극점도 영점도 갖지 않는다. 따라서 $\Lambda(s) = \Gamma_{\mathbb{R}}(s)\zeta(s) = 0$이다.
   - 함수방정식(정리 1.4(1))에 의해 $\Lambda(1 - s) = \Lambda(s) = 0$이고, $s \neq 1 \implies 1 - s \neq 0$이므로($1 - s$가 만약 음의 짝수 극점이라면 $\Gamma_{\mathbb{R}}(1 - s) = \infty$여서 분모가 무한대이므로 어차피 나눈 값은 $0$이 되며, 극점이 아니라도 분자가 $0$이므로) $\zeta(1 - s) = \frac{\Lambda(1 - s)}{\Gamma_{\mathbb{R}}(1 - s)} = 0$이다.
   - 이제 $\zeta(z)$는 법 $N = 1$의 유일한 지표 $1$에 대한 디리클레 $L$-함수 $L(z, 1)$과 완전히 같은 함수이다. 따라서 우반평면 무영점 가정을 $z = s$ ($s \neq 1$)와 $z = 1 - s$ ($s \neq 0 \implies 1 - s \neq 1$)에 각각 대입하면 즉시 $\mathrm{Re}(s) \le \frac{1}{2}$과 $1 - \mathrm{Re}(s) \le \frac{1}{2}$을 얻어 **$\mathrm{Re}(s) = \frac{1}{2}$이** 확정된다(덤으로 비자명 영점이 임계띠 바깥 $\mathrm{Re}(s) \le 0$이나 $\mathrm{Re}(s) \ge 1$에는 애초에 존재할 수 없음까지 한꺼번에 증명된 것이다).

---

## 4. 이 단원을 마치면 바로 읽을 수 있는 주증명(`main_proof/`) 대목

1. **🎯 [`main_proof` 제1장 전체 (`01_introduction_and_main_results.md`: 정리 1.1, 정리 1.2, 명제 1.3)](../../main_proof/01_introduction_and_main_results.md)**:
   - 정리 1.4와 3.2절의 해설만으로 주증명 제1장의 모든 문장과 수식을 처음부터 마지막 마침표까지 완벽하게 자력으로 읽을 수 있다.
2. **[제2장 2.1절 도입부 및 정리 2.1(1)의 지표 직교성 분해](../../main_proof/02_analytic_reduction.md)**:
   - 1.2절의 $\frac{E_1'}{E_1}(1) = \gamma \implies c_1 = -1 - \left(\gamma - \mathrm{Re}\frac{L'}{L}(1, \chi_K)\right)$ 도출식, 정리 1.2의 지표 직교성 $\frac{1}{\varphi(q)}\sum_{\psi \bmod q}\psi(n) = \mathbf{1}_{n \equiv 1 \pmod q}$, 그리고 정리 1.3(2)의 "$\psi\chi_K$는 법 $qd$에서 절대 주지표가 아니므로 오직 $\psi = 1$만 극점 항 $\frac{1}{s - 1}$을 기여한다"는 핵심 줄이 모두 해결되었다.
3. **제4장 4.3절 최종 완결 증명(Final Closure Proof)의 유도 지표 환원**:
   - 임의의 법 $q$의 지표 $\chi$를 $q_0 = 18480 q$ 위의 유도 지표 $\tilde{\chi}$로 끌어올려 $L(\rho, \tilde{\chi}) \neq 0$을 얻은 뒤, 정리 1.3(1)로 유한 오일러 인자를 떼어 내어 $L(\rho, \chi) \neq 0$을 확정하는 마침표 단계를 완벽히 이해할 수 있다.

다음 단원인 [`02_von_mangoldt_and_abel_summation.md`](./02_von_mangoldt_and_abel_summation.md)에서는 오일러 곱에 로그 미분 $-\frac{L'}{L}$을 씌웠을 때 탄생하는 **폰 망골트 함수** $\Lambda(n)$과 이산 합을 연속 적분으로 바꾸는 **아벨 부분합 공식을** 배워 제2.1절의 나머지 함수 $R_q(y)$를 본격적으로 해부한다.
