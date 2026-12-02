# 코시 정칙함수 해석성 정리와 감마함수의 무영점성

> **상위 목차**: [`appendix/01_analytic_theorems/`](./README.md) | **연계 교과서**: [`textbook/01_complex_analysis/01`단원](../../textbook/01_complex_analysis/01_holomorphic_and_meromorphic.md), [`03`단원](../../textbook/01_complex_analysis/03_gamma_and_laplace_mellin.md)

## 출처 문헌 (References)

- **코시 적분 공식 및 멱급수 해석성 정리**: Augustin-Louis Cauchy, *Extrait du mémoire présenté à l'Académie de Turin le 11 octobre 1831* (1831).
- **리만 제거가능 특이점 정리**: Bernhard Riemann, *Grundlagen für eine allgemeine Theorie der Functionen einer veränderlichen complexen Grösse* (박사학위 논문, Göttingen, 1851).
- **감마함수 반사 공식 및 바이어슈트라스 무한곱**: Leonhard Euler, *Introductio in analysin infinitorum* (1748); Karl Weierstrass, *Über die Theorie der analytischen Facultäten*, J. Reine Angew. Math. **51** (1856), 1–60.
- **표준 현대 교재**: Lars V. Ahlfors, *Complex Analysis*, 3rd ed., McGraw-Hill (1979), Chapter 4 (Section 3.1–3.3) & Chapter 5 (Section 2.4).

---

## 1. 정리의 정확한 진술

**정리 A (코시 적분 공식과 정칙함수의 해석성 정리)**
열린집합 $U \subseteq \mathbb{C}$ 위에서 복소미분가능한 정칙함수 $f : U \to \mathbb{C}$에 대하여 다음이 성립한다.
1. 닫힌 원판 $\overline{D(z_0, r)} = \{w \in \mathbb{C} : |w - z_0| \le r\} \subset U$ ($r > 0$)일 때, 내부의 모든 점 $z \in D(z_0, r)$에서 **코시 적분 공식(Cauchy's integral formula)**
   $$
   f(z) = \frac{1}{2\pi i}\oint_{|w - z_0| = r} \frac{f(w)}{w - z}\,dw
   $$
   이 성립한다(적분 방향은 반시계 방향).
2. $f$는 $U$ 위에서 무한 번 복소미분가능하며, $D(z_0, R) \subseteq U$인 임의의 열린 원판 내부의 모든 점 $z \in D(z_0, R)$에서 테일러 급수
   $$
   f(z) = \sum_{n=0}^{\infty} a_n (z - z_0)^n, \qquad a_n = \frac{f^{(n)}(z_0)}{n!} = \frac{1}{2\pi i}\oint_{|w - z_0| = r} \frac{f(w)}{(w - z_0)^{n+1}}\,dw \quad (|z - z_0| < r < R)
   $$
   가 절대수렴하여 $f(z)$와 일치한다.

**정리 B (바이어슈트라스 무한곱과 감마함수 $\Gamma(z)$의 무영점성)**
오일러-마스케로니 상수 $\gamma := \lim_{N \to \infty}\left(\sum_{n=1}^N \frac{1}{n} - \log N\right) \approx 0.57721566\dots$에 대하여, 무한곱

$$
G(z) := z e^{\gamma z} \prod_{n=1}^{\infty} \left(1 + \frac{z}{n}\right)e^{-z/n}
$$

은 복소평면 $\mathbb{C}$ 전체에서 정칙인 전해석함수를 정의하며, $\mathrm{Re}(z) > 0$에서 오일러 적분 $\Gamma(z) = \int_0^\infty t^{z-1}e^{-t}\,dt$의 역수와 일치한다. 따라서 유리형 연속된 감마함수 $\Gamma(z) = \frac{1}{G(z)}$는 **복소평면 $\mathbb{C}$ 위의 어느 점에서도 $0$이 되지 않으며** ($\Gamma(z) \neq 0$), 오직 $G(z) = 0$이 되는 양이 아닌 정수 $z \in \{0, -1, -2, \dots\}$에서만 단순극점을 갖는다.

---

## 2. 핵심 증명 스케치 1: 코시 적분 공식으로부터 테일러 급수 전개 유도

### Step 1: 구르사 삼각형 보조정리와 코시 적분 공식

1. 정칙함수 $f : U \to \mathbb{C}$가 주어지면, 닫힌 삼각형 $\Delta \subset U$를 네 개의 합동인 작은 삼각형으로 반복 이등분하고 복소미분 정의 $f(w) = f(z_*) + f'(z_*)(w - z_*) + o(|w - z_*|)$를 대입함으로써 삼각형 둘레 적분이 $\oint_{\partial\Delta} f(w)\,dw = 0$임을 얻는다(구르사 보조정리, Édouard Goursat, 1900 — $f'$의 연속성조차 미리 가정할 필요가 없다).
2. 원판 내부의 점 $z \in D(z_0, r)$를 고정하고 보조함수 $g(w) := \frac{f(w) - f(z)}{w - z}$ ($w \neq z$), $g(z) := f'(z)$를 생각하면, $g$는 $D(z_0, r) \setminus \{z\}$에서 정칙이고 $z$에서 연속(유계)이므로 원주 $|w - z_0| = r$를 $z$ 중심의 아주 작은 원 $|w - z| = \varepsilon$으로 수축시켜 $\oint_{|w - z_0| = r} g(w)\,dw = \lim_{\varepsilon \to 0^+} \oint_{|w - z| = \varepsilon} g(w)\,dw = 0$을 얻는다.
3. 이를 이항하고 기본 원주 적분 $\oint_{|w - z_0| = r} \frac{dw}{w - z} = \int_0^{2\pi} \frac{i\varepsilon e^{i\theta}}{\varepsilon e^{i\theta}}\,d\theta = 2\pi i$를 대입하면 코시 적분 공식
   $$
   f(z) = \frac{1}{2\pi i}\oint_{|w - z_0| = r} \frac{f(w)}{w - z}\,dw
   $$
   가 도출된다.

### Step 2: 등비급수 전개와 코시 계수 부등식

고정된 $z \in D(z_0, R)$에 대하여 $|z - z_0| < r < R$인 반지름 $r$을 택하자. 적분 원주 $|w - z_0| = r$ 위의 모든 점 $w$에서 공비 크기 $q := \left|\frac{z - z_0}{w - z_0}\right| = \frac{|z - z_0|}{r} < 1$이므로, 코시 핵 $\frac{1}{w - z}$를 등비급수로 정확히 펼칠 수 있다.

$$
\frac{1}{w - z} = \frac{1}{(w - z_0) - (z - z_0)} = \frac{1}{w - z_0} \cdot \frac{1}{1 - \frac{z - z_0}{w - z_0}} = \sum_{n=0}^{\infty} \frac{(z - z_0)^n}{(w - z_0)^{n+1}}
$$

원주 $|w - z_0| = r$ 위에서 연속함수 $|f(w)|$는 최댓값 $M_r := \max_{|w - z_0|=r} |f(w)| < \infty$를 가지므로 일반항의 크기가 $\frac{M_r}{r} q^n$ ($\sum q^n < \infty$)으로 지배되어 $w$에 관해 균등수렴한다. 따라서 적분과 무한급수의 순서를 교환하면

$$
f(z) = \sum_{n=0}^{\infty} \left(\frac{1}{2\pi i}\oint_{|w - z_0| = r} \frac{f(w)}{(w - z_0)^{n+1}}\,dw\right)(z - z_0)^n = \sum_{n=0}^{\infty} a_n (z - z_0)^n
$$

을 얻는다. 수렴하는 멱급수는 수렴반경 내부에서 항별로 무한 번 미분가능하므로 $a_n = \frac{f^{(n)}(z_0)}{n!}$이며, 동시에 적분 길이 $2\pi r$로부터 **코시 계수 부등식(Cauchy's estimate)**

$$
|a_n| \le \frac{M_r}{r^n}
$$

이 따라 나온다(이 코시 계수 부등식은 주증명 제2.3절 정리 2.5의 정량적 타우버 정리에서 테일러 계수 크기를 제어할 때도 핵심적으로 재등장한다).

---

## 3. 핵심 증명 스케치 2: 바이어슈트라스 무한곱을 통한 감마함수 무영점성 증명

### Step 1: 무한곱 $G(z)$ 의 전해석성

임의의 유계 원판 $|z| \le R$에서 $n \ge 2R$이면 $\left|\frac{z}{n}\right| \le \frac{1}{2}$이다. 복소로그 테일러 급수 $\log(1 + u) - u = -\frac{u^2}{2} + \frac{u^3}{3} - \cdots$ ($|u| \le \frac{1}{2}$)에서 $|\log(1 + u) - u| \le |u|^2$이므로, 바이어슈트라스 기본 인자 $E_1(-z/n) := \left(1 + \frac{z}{n}\right)e^{-z/n} = \exp\big(\log(1 + z/n) - z/n\big)$는 $|E_1(-z/n) - 1| \le \frac{2R^2}{n^2}$을 만족한다. $\sum_{n=1}^\infty \frac{1}{n^2} < \infty$이므로 무한곱 $G(z) = z e^{\gamma z}\prod_{n=1}^\infty \left(1 + \frac{z}{n}\right)e^{-z/n}$은 모든 유계 원판 위에서 균등수렴하여 **전해석함수가** 되며, 인자가 $0$이 되는 점은 오직 $z = 0$ 또는 $1 + \frac{z}{n} = 0$, 즉 $z \in \{0, -1, -2, \dots\}$(모두 1중 영점)뿐이다.

### Step 2: 가우스 극한 공식과 오일러 적분의 일치

자연수 $N \ge 1$과 $\mathrm{Re}(z) > 0$에 대하여 유한 적분 $I_N(z) := \int_0^N t^{z-1}\left(1 - \frac{t}{N}\right)^N dt$를 생각하자.
1. 한편으로 $0 \le \left(1 - \frac{t}{N}\right)^N \le e^{-t}$이고 각 $t > 0$에서 $\lim_{N \to \infty} \left(1 - \frac{t}{N}\right)^N = e^{-t}$이므로, 지배수렴정리에 의해 $\lim_{N \to \infty} I_N(z) = \int_0^\infty t^{z-1}e^{-t}\,dt = \Gamma(z)$이다.
2. 다른 한편으로 $t = N u$로 치환한 뒤 부분적분을 $N$번 반복하면
   $$
   I_N(z) = N^z \int_0^1 u^{z-1}(1 - u)^N\,du = \frac{N^z \cdot N!}{z(z + 1)(z + 2)\cdots(z + N)}
   $$
   을 얻는다(오일러-가우스 공식). 역수를 취해 정리하면
   $$
   \frac{1}{I_N(z)} = z \cdot N^{-z} \prod_{n=1}^{N} \left(1 + \frac{z}{n}\right) = z \exp\left(z\left(\sum_{n=1}^N \frac{1}{n} - \log N\right)\right) \prod_{n=1}^{N} \left(1 + \frac{z}{n}\right)e^{-z/n}
   $$
   이다. $N \to \infty$ 극한을 취하면 $\sum_{n=1}^N \frac{1}{n} - \log N \to \gamma$이므로 우변이 정확히 전해석함수 $G(z)$로 수렴한다.
3. 따라서 $\mathrm{Re}(z) > 0$에서 $\Gamma(z) G(z) = 1$이고, 항등 정리([`01`단원 정리 1.2](../../textbook/01_complex_analysis/01_holomorphic_and_meromorphic.md))에 의해 유리형 확장된 $\Gamma(z)$는 $\mathbb{C}$ 전체에서 $\Gamma(z) = \frac{1}{G(z)}$을 만족한다. $G(z)$가 전해석함수(어디서도 무한대로 발산하는 극점이 없음)이므로, 그 역수인 **$\Gamma(z) = \frac{1}{G(z)}$은 복소평면 어디에서도 절대 $0$이 될 수 없다.** 또한 $G(-z)$와 $G(z)$를 곱하면 $\sin(\pi z) = \pi z \prod_{n=1}^\infty \left(1 - \frac{z^2}{n^2}\right)$에 의해 오일러 반사 공식 $\Gamma(z)\Gamma(1 - z) = \frac{\pi}{\sin(\pi z)}$도 즉시 따라 나온다.

---

## 4. 주증명(`main_proof/`)에서의 활용 위치

1. **[제1장 1.2절 명제 1.3 증명](../../main_proof/01_introduction_and_main_results.md)**: 정리 B로부터 완비 아르키메데스 인자 $\Gamma_{\mathbb{R}}(z) = \pi^{-z/2}\Gamma(z/2)$가 어디에서도 $0$이 되지 않고 오직 $z \in \{0, -2, -4, \dots\}$에서만 단순극점을 가짐을 사용하여, 임계띠에서 $\gamma_\chi(s) \neq 0$과 비자명 영점의 대칭 $L(s, \chi) = 0 \implies L(1 - s, \chi^{-1}) = 0$ 및 $\zeta(s) = 0 \implies \zeta(1 - s) = 0$을 유도한다.
2. **[제2장 2.1~2.2절 정리 2.1, 보조정리 2.2(2) 및 2.3절 정리 2.5](../../main_proof/02_analytic_reduction.md)**: 정리 A의 테일러 급수 해석성과 최대 수렴원판 원리를 통해 항등 정리($G_q(1) = c_q$), 제거가능 특이점 판정, 단측 란다우 보조정리의 테일러 전개 반경 모순, 그리고 타우버 정리의 테일러 계수 추정을 수행한다.
