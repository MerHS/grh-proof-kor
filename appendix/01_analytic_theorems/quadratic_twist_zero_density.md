# 이차 비틀림 $L$-함수 족에 대한 큰 체 영점 밀도 추정

> **상위 목차**: [`appendix/01_analytic_theorems/`](./README.md) | **연계 교과서**: [`textbook/02_analytic_number_theory/04`단원](../../textbook/02_analytic_number_theory/04_landau_lemma_and_quadratic_twists.md)

## 출처 문헌 (References)

- **큰 체(Large Sieve)와 평균 영점 밀도 이론**: Enrico Bombieri, *Le grand crible dans la théorie analytique des nombres*, Astérisque **18** (1974).
- **실수 이차 지표 족의 평균값과 영점 밀도**: Matti Jutila, *On the mean value of $L(\frac{1}{2}, \chi)$ for real characters*, Analysis **1** (1981), 149–161.
- **이차 비틀림 큰 체 부등식과 정밀 영점 밀도 상계**: D. R. Heath-Brown, *A mean value estimate for real character sums*, Acta Arith. **72** (1995), 235–275 (특히 Corollary 2 & Theorem 3).
- **표준 현대 교재**: Henryk Iwaniec & Emmanuel Kowalski, *Analytic Number Theory*, AMS Colloquium Publications **53** (2004), Chapter 7 (Large Sieve) & Chapter 10 (Zero-Density Estimates).

---

## 1. 정리의 정확한 진술

**정리 A (등차수열 속 소수 개수의 점근 하계)**
양의 정수 $q_0 \ge 1$과 $\gcd(d_0, q_0) = 1$인 정수 $d_0$를 고정하자. 합동류 $d \equiv d_0 \pmod{q_0}$에 속하는 $D$ 이하의 소수 개수를 $\pi(D; q_0, d_0) := \#\{d \le D \text{ 소수} : d \equiv d_0 \pmod{q_0}\}$라 하면, 등차수열의 소수 정리에 의해 $\lim_{D \to \infty} \frac{\pi(D; q_0, d_0)}{D / (\varphi(q_0)\log D)} = 1$이며, 특히 충분히 큰 모든 실수 $D$에 대하여

$$
\pi(D; q_0, d_0) \ge \frac{1}{2\varphi(q_0)}\frac{D}{\log D}
$$

가 성립한다.

**정리 B (이차 비틀림 $L$-함수 족의 큰 체 영점 밀도 상계, Jutila 1981 / Heath-Brown 1995)**
양의 정수 $q_0 \ge 1$, 임계선 오른쪽의 실수 $\beta > \frac{1}{2}$, 그리고 허수 높이 $T \ge 0$를 고정하자. 홀수 소수 $d$ ($\gcd(d, q_0) = 1$)에 대한 르장드르 지표 $\chi_K(n) = \left(\frac{n}{d}\right)$와 법 $q_0$의 디리클레 지표 $\chi$에 대하여, 유한 직사각형

$$
\mathcal{R}(\beta, T) := \big\{s \in \mathbb{C} : \beta \le \mathrm{Re}(s) \le 1,\; |\mathrm{Im}(s)| \le T\big\}
$$

내부에 놓인 전해석 보정 함수 $E_{\chi\chi_K}(s) = L(s, \chi\chi_K)$의 영점 개수(중복도 포함)를 $N(\beta, T; \chi\chi_K)$라 하자. 그러면 $\beta > \frac{1}{2}$에만 의존하는 양수 지수 절약 상수 $\delta = \delta(\beta) > 0$와 $(q_0, \beta, T)$에만 의존하는 상수 $C = C(q_0, \beta, T) > 0$가 존재하여, 모든 $D \ge 2$에 대해 다음 영점 밀도 상계가 성립한다.

$$
\sum_{\substack{d \le D \text{ 홀수 소수} \\ \gcd(d, q_0) = 1}} \sum_{\chi \bmod q_0} N(\beta, T; \chi\chi_K) \le C D^{1 - \delta}
$$

---

## 2. 핵심 증명 스케치: 왜 개별 $L$-함수 대신 '소수 $d$에 대한 평균'을 취하면 영점이 극소수가 되는가?

개별 디리클레 $L$-함수 하나만 놓고 직사각형 $\mathcal{R}(\beta, T)$에 영점이 하나도 없음을 증명하는 것은 곧 일반화 리만 가설 그 자체이므로 고전 해석학만으로는 단번에 해결할 수 없다. 그러나 소수 $d \le D$를 움직이며 **수많은 이차 비틀림 $\chi\chi_K$ 전체에 걸친 영점 개수의 총합을** 재면, 서로 다른 소수 $d$에 대한 르장드르 기호 $\left(\frac{n}{d}\right)$들의 거의 직교성(Quasi-orthogonality) 덕분에 영점을 가진 예외적 소수 $d$가 전체 중 $O(D^{-\delta})$ 비율밖에 안 됨을 증명할 수 있다.

### Step 1: 뫼비우스 완충기(Mollifier)를 이용한 영점 검출 다항식 구성

1. 오일러 곱 $\frac{1}{L(s, \psi)} = \sum_{m=1}^\infty \mu(m)\psi(m)m^{-s}$($\mu(m)$은 서로 다른 소인수 $k$개 곱에서 $(-1)^k$, 제곱인수가 있으면 $0$인 뫼비우스 함수)를 길이 $X = D^\eta$ ($\eta > 0$는 작은 상수)에서 잘라 만든 디리클레 다항식 $M_X(s, \chi\chi_K) := \sum_{m \le X} \mu(m)(\chi\chi_K)(m)m^{-s}$를 생각하자.
2. $\mathrm{Re}(s) > 1$에서 곱 $L(s, \chi\chi_K)M_X(s, \chi\chi_K) = 1 + \sum_{n > X} a_n (\chi\chi_K)(n)n^{-s}$의 계수는 $n = 1$일 때 $1$, $2 \le n \le X$일 때는 뫼비우스 반전 항등식 $\sum_{m \mid n} \mu(m) = 0$에 의해 **정확히 $0$으로 지워지고**, 오직 $n > X$인 큰 번호 꼬리에서만 살아남는다.
3. 이제 직사각형 $\mathcal{R}(\beta, T)$ 안에 실제로 영점 $\rho$ ($L(\rho, \chi\chi_K) = 0$)가 존재한다면, $1 - L(\rho, \chi\chi_K)M_X(\rho, \chi\chi_K) = 1 - 0 = 1$이어야 한다. 매끄러운 절단 가중치 $e^{-n/Y}$ ($Y \asymp (q_0 D(T+2))^{A}$)와 코시 적분 공식을 결합하면, 영점 $\rho \in \mathcal{R}(\beta, T)$ 하나가 나타날 때마다 길이 $N \in [X, Y]$ 구간의 다이아딕 디리클레 다항식 합
   $$
   \left|\sum_{N < n \le 2N} b_n (\chi\chi_K)(n) n^{-\rho}\right| \gg \frac{1}{\log D}
   $$
   이 비정상적으로 커져야만 한다(영점 검출 원리, Montgomery 1969).

### Step 2: 이차 지표 큰 체(Quadratic Large Sieve)와 $\beta > \frac{1}{2}$의 지수 절약

1. 제곱근을 없애기 위해 비제곱수(Square-free) 자연수 $n$들로 항을 묶은 뒤 양변을 제곱하여 모든 홀수 소수 $d \le D$와 $\chi \bmod q_0$에 대해 합산한다. 이때 히스-브라운의 **이차 큰 체 부등식(Heath-Brown, 1995, Theorem 1)**
   $$
   \sum_{d \le D}^{\flat} \left|\sum_{N < n \le 2N}^{\flat} c_n \left(\frac{n}{d}\right)\right|^2 \ll_\varepsilon (D N)^\varepsilon (D + N)\sum_{N < n \le 2N}^{\flat} |c_n|^2
   $$
   을 $c_n = b_n \chi(n) n^{-\rho}$ ($\mathrm{Re}(\rho) \ge \beta$)에 적용한다($\flat$은 비제곱수 제한).
2. 우변의 계수 제곱합을 계산해 보면 **$\mathrm{Re}(\rho) \ge \beta > \frac{1}{2}$이라는 가정이** 결정적인 위력을 발휘한다: $|n^{-\rho}|^2 \le n^{-2\beta}$이므로
   $$
   \sum_{N < n \le 2N} |b_n|^2 n^{-2\beta} \ll_\varepsilon N^{1 - 2\beta + \varepsilon}
   $$
   이 되어, 임계선($2\beta = 1$)과 달리 지수 $1 - 2\beta < 0$만큼 **강력한 거듭제곱 감쇠가** 발생한다.
3. 따라서 각 다이아딕 구간 $N \ge X = D^\eta$가 총 영점 개수에 기여하는 양은 $(D + N) N^{1 - 2\beta + 2\varepsilon} = D N^{1 - 2\beta + 2\varepsilon} + N^{2 - 2\beta + 2\varepsilon}$로 눌린다. 첫째항은 $N \ge D^\eta$와 $1 - 2\beta < 0$ 덕분에 $D \cdot D^{-\eta(2\beta - 1 - 2\varepsilon)} = D^{1 - \delta_1}$이 되고, 둘째항 역시 고차 모멘트(또는 $\beta > \frac{1}{2}$에 맞춘 완충기 길이와 함수방정식 반사 절단 $Y \asymp D^{1 + c}$)를 결합하면 $D^{\frac{3(1-\beta)}{2-\beta} + \varepsilon}$(유틸라·히스-브라운 이차 비틀림 영점 밀도 지수; $\beta > \frac{1}{2}$일 때 $\frac{3(1-\beta)}{2-\beta} < \frac{3(1/2)}{3/2} = 1$) 이하로 떨어져, 어떤 $\delta = \delta(\beta) > 0$에 대해 전체 영점 합이 $O_{q_0, \beta, T}(D^{1 - \delta})$로 억제된다.

---

## 3. 비둘기집 원리를 통한 깨끗한 보조 소수 $d$ 선택 (보조정리 2.2(1))

정리 A와 정리 B를 나란히 놓으면 주증명 제2.2절 보조정리 2.2(1)이 단 세 줄로 완성된다.
1. $8 \mid q_0$, $d_0 \equiv 7 \pmod 8$, $\gcd(d_0, q_0) = 1$일 때, 정리 A에 의해 $d \le D$이면서 $d \equiv d_0 \pmod{q_0}$인 후보 소수의 개수는 충분히 큰 $D$에서 최소 $\frac{1}{2\varphi(q_0)}\frac{D}{\log D}$개 이상이다.
2. 반면 그 후보 소수들 각각에 대해 $\mathcal{R}(\beta, T)$ 안에 영점이 단 하나라도 있는 '나쁜 소수 $d$'의 개수는 정리 B의 총 영점 개수 합 이하이므로 기껏해야 $C D^{1 - \delta}$개 이하이다.
3. $\delta > 0$이므로 $D \to \infty$일 때 로그 나눗셈 $\frac{D}{\log D}$이 거듭제곱 감소 $D^{1 - \delta}$를 압도적으로 추월한다($\lim_{D \to \infty} \frac{C D^{1-\delta}}{D / (2\varphi(q_0)\log D)} = \lim_{D \to \infty} 2\varphi(q_0)C \frac{\log D}{D^\delta} = 0$). 따라서 충분히 큰 $D$를 택하면 **나쁜 소수의 개수보다 전체 후보 소수의 개수가 엄격히 많아지므로**, 직사각형 $\mathcal{R}(\beta, T)$ 안에 영점이 단 하나도 없는 깨끗한 소수 $d \equiv d_0 \pmod{q_0}$가 적어도 하나(실제로는 거의 $100\%$ 비율로 무수히 많이) 존재한다. 여기에 [`classical_zero_free_region.md`](./classical_zero_free_region.md) 정리 B(1)의 $\mathrm{Re}(s) \ge 1$ 무영점성을 합치면 반무한 띠 $\{\mathrm{Re}(s) \ge \beta,\; |\mathrm{Im}(s)| \le T\}$ 전체에서 $E_{\chi\chi_K}(s) \neq 0$이다.

---

## 4. 주증명(`main_proof/`)에서의 활용 위치

1. **[제2장 2.2절 보조정리 2.2(1) 및 정리 2.3 증명](../../main_proof/02_analytic_reduction.md)**: 검사하고자 하는 목표 점 $\rho$ ($\mathrm{Re}(\rho) > \beta > \frac{1}{2}$, $\rho \neq 1$)가 주어질 때마다 $T := |\mathrm{Im}(\rho)|$로 놓아 깨끗한 소수 $d \equiv d_0 \pmod{q_0}$를 하나 선택한다. 그러면 $\{\mathrm{Re}(s) > \beta,\; |\mathrm{Im}(s)| \le T\}$ 안에서 방해꾼 항 $\mathrm{ord}_s E_{\chi\chi_K} = 0$이 완전히 사라져 유수 공식이 $r(s) = \frac{\sum_\chi \mathrm{ord}_s E_\chi}{\varphi(q_0)s(1 - s)}$로 정화되며, 실수축 부호 조건 $r(x) \ge 0$과 목표 점 $\rho$의 비소거 조건이 동시에 확보된다.
