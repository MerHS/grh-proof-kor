# 리만 제타 함수와 디리클레 $L$-함수의 해석적 연속 및 함수방정식

> **상위 목차**: [`appendix/01_analytic_theorems/`](./README.md) | **연계 교과서**: [`textbook/02_analytic_number_theory/01`단원](../../textbook/02_analytic_number_theory/01_zeta_and_dirichlet_l_functions.md)

## 출처 문헌 (References)

- **리만 제타 함수의 해석적 연속과 함수방정식**: Bernhard Riemann, *Über die Anzahl der Primzahlen unter einer gegebenen Grösse*, Monatsber. Königl. Preuss. Akad. Wiss. Berlin (1859), 671–680.
- **디리클레 $L$-함수의 해석적 연속과 함수방정식**: Adolf Hurwitz, *Einige Eigenschaften der Dirichlet'schen Functionen $F(s) = \sum \left(\frac{D}{n}\right)\frac{1}{n^s}$, die bei der Bestimmung der Classenzahlen binärer quadratischer Formen auftreten*, Z. Math. Phys. **27** (1882), 86–101.
- **표준 현대 교재**: Harold Davenport, *Multiplicative Number Theory*, 3rd ed., Springer (2000), Chapters 2, 8, 9; Hugh L. Montgomery & Robert C. Vaughan, *Multiplicative Number Theory I: Classical Theory*, Cambridge Univ. Press (2007), Chapters 4 & 10.

---

## 1. 정리의 정확한 진술

**정리 A (리만 제타 함수 $\zeta(s)$의 해석적 연속과 완비 함수방정식)**
완비 아르키메데스 인자를 $\Gamma_{\mathbb{R}}(s) := \pi^{-s/2}\Gamma(s/2)$라 하자.
1. 우반평면 $\mathrm{Re}(s) > 1$에서 급수 $\zeta(s) = \sum_{n=1}^\infty n^{-s}$로 정의된 완비 제타 함수 $\Lambda(s) := \Gamma_{\mathbb{R}}(s)\zeta(s)$는 $s = 0$과 $s = 1$에서의 단순극점(유수 각각 $-1$과 $+1$)을 제외한 $\mathbb{C} \setminus \{0, 1\}$ 전체의 정칙함수로 유일하게 해석적 연속되며, 모든 $s \in \mathbb{C} \setminus \{0, 1\}$에서 대칭 함수방정식
   $$
   \Lambda(s) = \Lambda(1 - s)
   $$
   를 만족한다.
2. 유리형 함수 $\zeta(s) = \frac{\Lambda(s)}{\Gamma_{\mathbb{R}}(s)}$는 $s = 1$에서의 단순극점(유수 $1$) 하나만을 제외하면 복소평면 $\mathbb{C} \setminus \{1\}$ 전체에서 정칙이다. 특히 $s = 0$에서 $\Lambda(s)$의 단순극점과 $\Gamma_{\mathbb{R}}(s)$의 단순극점이 서로 상쇄되어
   $$
   \zeta(0) = -\frac{1}{2} \neq 0
   $$
   을 만족하며, 음의 짝수 정수 $s = -2n$ ($n \ge 1$)에서만 자명한 영점을 갖는다.

**정리 B (원시 및 일반 디리클레 $L$-함수의 해석적 연속과 함수방정식)**
임의의 양의 정수 $N \ge 1$과 법 $N$에 대한 복소 디리클레 지표 $\chi$에 대하여, 홀짝성 지수 $\delta_\chi \in \{0, 1\}$을 $\chi(-1) = (-1)^{\delta_\chi}$로 정하고 지표 감마 인자를 $\gamma_\chi(s) := \Gamma_{\mathbb{R}}(s + \delta_\chi) = \pi^{-(s + \delta_\chi)/2}\Gamma\left(\frac{s + \delta_\chi}{2}\right)$라 놓자.
1. **해석적 연속과 전해석 보정 함수**: $\mathrm{Re}(s) > 1$에서 $L(s, \chi) = \sum_{n=1}^\infty \chi(n)n^{-s}$로 정의된 함수는 $\chi = 1$(주지표)일 때 $s = 1$에서 유수가 $\frac{\varphi(N)}{N}$인 단순극점을 갖는 $\mathbb{C} \setminus \{1\}$ 위의 정칙함수로 확장되고, $\chi \neq 1$(비주지표)일 때는 극점 없이 **복소평면 $\mathbb{C}$ 전체에서 정칙인 전해석함수로** 확장된다. 따라서 $E_1(s) := (s - 1)L(s, 1)$, $E_\chi(s) := L(s, \chi)$ ($\chi \neq 1$)는 모든 지표에 대해 항등적으로 $0$이 아닌 전해석함수이다.
2. **원시 지표의 완비 함수방정식**: $\chi$가 법 $q \ge 2$에 대한 **원시 디리클레 지표(Primitive Dirichlet character)이면**, 완비 $L$-함수 $\Lambda(s, \chi) := q^{s/2}\gamma_\chi(s)L(s, \chi)$는 전해석함수이며, 가우스 합 $\tau(\chi) := \sum_{a=1}^q \chi(a)e^{2\pi i a/q}$ ($|\tau(\chi)| = \sqrt{q}$)과 위상 상수 $\varepsilon(\chi) := \frac{\tau(\chi)}{i^{\delta_\chi}\sqrt{q}}$ ($|\varepsilon(\chi)| = 1$)에 대하여 모든 $s \in \mathbb{C}$에서
   $$
   \Lambda(s, \chi) = \varepsilon(\chi)\Lambda(1 - s, \chi^{-1})
   $$
   을 만족한다(여기서 $\chi^{-1} = \bar{\chi}$는 켤레 역지표이다).
3. **일반 법 $N$에서의 영점 대칭 귀결**: 원시 여부를 가리지 않는 임의의 법 $N \ge 1$의 디리클레 지표 $\chi$와 **$\mathrm{Re}(s) \neq 0$, $s \neq 1$을 만족하는 모든 복소수 $s \in \mathbb{C}$에 대하여**, 만약 $L(s, \chi) = 0$이면 반드시
   $$
   \gamma_\chi(s) = 0 \qquad \text{또는} \qquad L(1 - s, \chi^{-1}) = 0
   $$
   이다(특히 $\mathrm{Re}(s) > 0$에서는 [`cauchy_analyticity_and_gamma_function.md`](./cauchy_analyticity_and_gamma_function.md)의 정리 B에 의해 $\gamma_\chi(s) \neq 0$이므로 무조건 $L(1 - s, \chi^{-1}) = 0$이 성립한다).

---

## 2. 핵심 증명 스케치 1: 야코비 세타 함수와 리만의 적분 표현

### Step 1: 포아송 합 공식과 세타 함수의 모듈러 반전

실수 $t > 0$에 대하여 가우스 함수 $f_t(x) := e^{-\pi t x^2}$의 푸리에 변환 $\hat{f}_t(\xi) = \int_{-\infty}^\infty e^{-\pi t x^2} e^{-2\pi i x \xi}\,dx$는 완전제곱식 변형과 가우스 적분 $\int_{-\infty}^\infty e^{-\pi u^2}\,du = 1$에 의해 정확히 $t^{-1/2} e^{-\pi \xi^2 / t}$이다. 정수 격자 $\mathbb{Z}$ 위에서 원함수 합과 푸리에 변환 합이 같다는 **포아송 합 공식(Poisson summation formula)** $\sum_{n \in \mathbb{Z}} f_t(n) = \sum_{m \in \mathbb{Z}} \hat{f}_t(m)$을 적용하면, 야코비 세타 함수 $\theta(t) := \sum_{n=-\infty}^\infty e^{-\pi n^2 t} = 1 + 2\sum_{n=1}^\infty e^{-\pi n^2 t}$는 다음 모듈러 대칭식을 만족한다.

$$
\theta(t) = t^{-1/2}\theta\left(\frac{1}{t}\right) \qquad (\forall t > 0)
$$

### Step 2: 멜린 적분 분할과 $\Lambda(s) = \Lambda(1 - s)$ 도출

1. $\mathrm{Re}(s) > 1$과 자연수 $n \ge 1$에 대하여 오일러 감마 적분 $\Gamma(s/2) = \int_0^\infty u^{s/2 - 1}e^{-u}\,du$에 $u = \pi n^2 t$ ($du = \pi n^2\,dt$)를 대입하면 $\pi^{-s/2}\Gamma(s/2) n^{-s} = \int_0^\infty t^{s/2 - 1} e^{-\pi n^2 t}\,dt$이다. 이를 모든 $n \ge 1$에 대해 합산하면([`tonelli_and_stirling_bounds.md`](./tonelli_and_stirling_bounds.md)의 토넬리 정리에 의해 정당화됨) $\psi_0(t) := \frac{\theta(t) - 1}{2} = \sum_{n=1}^\infty e^{-\pi n^2 t}$에 대하여
   $$
   \Lambda(s) = \int_0^{\infty} t^{s/2 - 1} \psi_0(t)\,dt
   $$
   를 얻는다.
2. 적분 구간을 $(0, 1]$과 $[1, \infty)$로 쪼개고, $(0, 1]$ 구간에서 $t = 1/u$ ($dt = -u^{-2}\,du$)로 치환한 뒤 Step 1의 세타 변환식 $\psi_0(1/u) = \frac{u^{1/2}\theta(u) - 1}{2} = u^{1/2}\psi_0(u) + \frac{u^{1/2} - 1}{2}$을 대입하면 기초 정적분 $\int_1^\infty u^{-s/2 - 1}\frac{u^{1/2} - 1}{2}\,du = \frac{1}{s - 1} - \frac{1}{s}$을 거쳐 리만의 대칭 공식이 완성된다.
   $$
   \Lambda(s) = \int_1^{\infty} \big(t^{s/2} + t^{(1-s)/2}\big)\psi_0(t)\,\frac{dt}{t} - \frac{1}{s} - \frac{1}{1 - s}
   $$
3. $t \ge 1$에서 $\psi_0(t) \le \frac{e^{-\pi t}}{1 - e^{-\pi}} \ll e^{-\pi t}$로 초지수적으로 감쇠하므로, 우변의 적분은 **복소평면 $\mathbb{C}$ 전체에서 수렴하는 전해석함수이며** $s$와 $1 - s$를 맞바꾸어도 식 전체가 완전히 불변이다. 또한 $s \to 0$일 때 $\Lambda(s) = -\frac{1}{s} + O(1)$이고 $\Gamma_{\mathbb{R}}(s) = \pi^{-s/2}\frac{\Gamma(s/2 + 1)}{s/2} = \frac{2}{s} + O(1)$이므로 비율 극한을 취하면 $\zeta(0) = \lim_{s \to 0}\frac{\Lambda(s)}{\Gamma_{\mathbb{R}}(s)} = \frac{-1}{2} = -\frac{1}{2}$이 도출된다.

---

## 3. 핵심 증명 스케치 2: 디리클레 $L$-함수와 비원시 지표의 오일러 인자 처리

### Step 1: 원시 지표의 가우스 합과 가중 세타 함수

법 $q \ge 2$의 원시 지표 $\chi$에 대하여 유한 푸리에 전개 $\chi(n) = \frac{\tau(\chi)}{q}\sum_{b=1}^q \bar{\chi}(b)e^{-2\pi i n b/q}$와 $|\tau(\chi)| = \sqrt{q}$가 성립한다($\chi$가 원시 지표여야만 $\gcd(n, q) > 1$에서도 우변이 정확히 $0 = \chi(n)$이 된다).
- **짝수 지표($\chi(-1) = +1$, $\delta_\chi = 0$)**: $\theta(t, \chi) := \sum_{n \in \mathbb{Z}} \chi(n)e^{-\pi n^2 t / q}$에 포아송 합 공식을 적용하면 $\theta(t, \chi) = \frac{\tau(\chi)}{\sqrt{q}\,t^{1/2}}\theta(1/t, \bar{\chi})$이며, $n = 0$ 항이 $\chi(0) = 0$으로 사라지므로 $t \to 0^+$와 $t \to \infty$ 양쪽에서 지수 감쇠가 일어나 **극점이 전혀 없는 전해석함수** $\Lambda(s, \chi) = \varepsilon(\chi)\Lambda(1 - s, \bar{\chi})$를 얻는다.
- **홀수 지표($\chi(-1) = -1$, $\delta_\chi = 1$)**: 우함수 가중치 대신 기함수 가중치 $n e^{-\pi n^2 t / q}$를 써서 $\theta_1(t, \chi) := \sum_{n \in \mathbb{Z}} n\chi(n)e^{-\pi n^2 t / q}$를 택하면, 푸리에 변환에서 미분 인자 $(-i)$가 튀어나오면서 감마 인자가 $\Gamma\left(\frac{s+1}{2}\right)$로 한 칸 이동하여 $\Lambda(s, \chi) = \frac{\tau(\chi)}{i\sqrt{q}}\Lambda(1 - s, \bar{\chi})$가 된다.

### Step 2: 비원시 지표(Imprimitive character)로의 전파

법 $N \ge 1$의 일반 디리클레 지표 $\chi$는 유일한 최소 도체(Conductor) $q \mid N$과 법 $q$의 원시 지표 $\chi^*$로부터 유도되며($q = 1$일 때는 $\chi^* = 1$이고 $L(s, \chi^*) = \zeta(s)$), 유리형 연속된 두 $L$-함수 사이에는 유한 오일러 인자 관계식

$$
L(s, \chi) = L(s, \chi^*) \prod_{p \mid N,\, p \nmid q} \big(1 - \chi^*(p)p^{-s}\big)
$$

이 복소평면 전체에서 성립한다($\gcd(-1, N) = 1$이므로 $\chi(-1) = \chi^*(-1)$, 즉 $\delta_\chi = \delta_{\chi^*}$이고 $\gamma_\chi = \gamma_{\chi^*}$이다).
이제 $\mathrm{Re}(s) \neq 0$, $s \neq 1$이고 $L(s, \chi) = 0$이라 가정하자(만약 $\gamma_\chi(s) = 0$으로 귀결되면 명제가 이미 참이므로 $\gamma_\chi(s) \neq 0$, 즉 $\gamma_{\chi^*}(s)$가 $s$에서 정칙·무영점이라 하자).
1. 유한 곱의 각 인자 $1 - \chi^*(p)p^{-s}$가 $0$이 되려면 $|\chi^*(p)| = 1$이고 $p^{-\mathrm{Re}(s)} = 1$, 즉 $\mathrm{Re}(s) = 0$이어야 하는데 가정에서 **$\mathrm{Re}(s) \neq 0$이므로** 모든 유한 오일러 인자가 $0$이 아니다. 따라서 원시 인자 쪽에서 **$L(s, \chi^*) = 0$이어야** 한다.
2. $\gamma_{\chi^*}(s)$가 $s$에서 극점을 갖지 않으므로 완비 함수도 $\Lambda(s, \chi^*) = 0$이고, 함수방정식에 의해 $\Lambda(1 - s, (\chi^*)^{-1}) = 0$이다.
3. 만약 $q \ge 2$이면 $\Lambda(1 - s, (\chi^*)^{-1}) = q^{(1-s)/2}\gamma_\chi(1 - s)L(1 - s, (\chi^*)^{-1}) = 0$이다. 여기서 $1 - s$가 $\gamma_\chi(1 - s) = \Gamma_{\mathbb{R}}(1 - s + \delta_\chi)$의 극점일 수 있는지 확인해 보자: 극점이 되려면 $1 - s + \delta_\chi \in \{0, -2, -4, \dots\}$, 즉 $s \in \{1 + \delta_\chi, 3 + \delta_\chi, 5 + \delta_\chi, \dots\}$이어야 하는데, 가정에서 $s \neq 1$이므로 이는 반드시 $s \ge 2$인 실수를 뜻한다. 그러나 $\mathrm{Re}(s) > 1$에서는 오일러 곱에 의해 $L(s, \chi^*) \neq 0$이므로 Step 2(1)의 $L(s, \chi^*) = 0$과 모순된다. 따라서 $1 - s$에서는 $\gamma_\chi(1 - s)$가 극점도 영점도 갖지 않는 $0$ 아닌 유한 복소수이며, 즉시 $L(1 - s, (\chi^*)^{-1}) = 0$이 성립한다. $q = 1$일 때도 $s \neq 1 \implies 1 - s \neq 0$이므로 $\Lambda(1 - s) = 0$으로부터(만약 $1 - s \in \{-2, -4, \dots\}$이면 $\Gamma_{\mathbb{R}}(1 - s)$의 단순극점에 의해 자명하게 $\zeta(1 - s) = 0$이고, 그렇지 않아도 분자가 $0$이므로) $\zeta(1 - s) = L(1 - s, (\chi^*)^{-1}) = 0$이다.
4. 마지막으로 $L(1 - s, \chi^{-1}) = L(1 - s, (\chi^*)^{-1})\prod_{p \mid N,\, p \nmid q}(1 - \overline{\chi^*(p)}p^{-(1-s)})$에서 유한 개의 정칙 인자를 곱해도 $0$은 여전히 $0$이므로 **$L(1 - s, \chi^{-1}) = 0$을** 얻는다.

---

## 4. 주증명(`main_proof/`)에서의 활용 위치

1. **[제1장 1.2절 명제 1.3(a) 증명](../../main_proof/01_introduction_and_main_results.md)**: 임계띠 $0 < \mathrm{Re}(s) < 1$ 안의 영점 $L(s, \chi) = 0$에 정리 B(3)을 적용한다. $0 < \mathrm{Re}(s) < 1$이므로 $\mathrm{Re}(s) \neq 0$, $s \neq 1$이고 $\mathrm{Re}(s + \delta_\chi) > 0 \implies \gamma_\chi(s) \neq 0$이어서 $L(1 - s, \chi^{-1}) = 0$이 도출되며, 우반평면 무영점 가정을 $s$와 $1 - s$ 양쪽에 적용해 $\mathrm{Re}(s) = \frac{1}{2}$을 확정한다.
2. **[제1장 1.2절 명제 1.3(b) 증명](../../main_proof/01_introduction_and_main_results.md)**: 정리 A의 $\zeta(0) = -\frac{1}{2} \neq 0$과 $\Lambda(1 - s) = \Lambda(s)$를 사용하여 비자명 영점 $\zeta(s) = 0$을 $\zeta(1 - s) = 0$으로 반사시키고 법 $1$의 주지표 $L(z, 1) = \zeta(z)$에 귀착시킨다.
