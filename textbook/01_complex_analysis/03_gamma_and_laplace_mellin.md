# 03. 감마함수와 라플라스·멜린 변환

> **상위 목차**: [`textbook/01_complex_analysis/`](./README.md) | **이전 단원**: [`02_residues_and_log_derivative.md`](./02_residues_and_log_derivative.md) | **다음 파트**: [`02_analytic_number_theory/`](../02_analytic_number_theory/README.md)

## 단원 개요

주증명 제1장과 제2장에는 실수 반직선 위의 적분으로 정의되어 복소평면의 해석적 성질을 결정짓는 두 가지 핵심 변환이 등장한다.
1. 첫째는 자연수의 팩토리얼 $n!$을 복소평면으로 확장한 **감마함수(Gamma function)** $\Gamma(s)$이다. 리만 제타 함수와 디리클레 $L$-함수가 $s \leftrightarrow 1 - s$ 거울 대칭(함수방정식)을 갖추려면 유한 소수 $p = 2, 3, 5, \dots$의 오일러 인자들뿐 아니라 실수 크기(무한 자리)에 대응하는 **완비 감마 인자** $\Gamma_{\mathbb{R}}(s) = \pi^{-s/2}\Gamma(s/2)$를 곱해 주어야 한다. 이 감마 인자의 영점과 극점 위치를 정확히 알아야 제1장 명제 1.3에서 자명한 영점과 비자명 영점을 깔끔하게 가려낼 수 있다.
2. 둘째는 수직선 위의 소수 나머지 함수 $R_q(y)$를 복소평면의 유리형 함수 $g(s)$로 들어 올리는 **이동 라플라스 변환(Shifted Laplace transform)**(또는 **멜린 변환, Mellin transform**)이다. 시간 영역의 신호에 스펙트럼 분석기를 대면 숨어 있던 주파수가 피크(극점)로 솟아오르듯, 라플라스 변환을 취하면 $R_q(y)$의 성장률 상계가 복소함수 $g(s)$의 무극점 반평면 정보로 번역된다. 본 단원에서는 이 두 적분 도구와 적분·급수 순서를 교환하는 토넬리 정리를 익힌다.

---

## 1. 감마함수 $\Gamma(s)$ 와 완비 인자 $\Gamma_{\mathbb{R}}(s)$ 의 영점·극점 지도

### 1.1 팩토리얼 $n!$ 을 매끄럽게 잇는 오일러 적분

고등학교 확률과 통계에서 자연수 $n$의 계승(팩토리얼)은 $n! = 1 \cdot 2 \cdot 3 \cdots n$으로 정의된다($0! = 1$). 만약 $n = 1, 2, 3, \dots$이라는 징검다리 점들 사이를 복소평면 전체에서 매끄럽게 이어 주는 정칙함수를 찾고 싶다면 어떻게 해야 할까? 1729년 레온하르트 오일러(Leonhard Euler)는 실수부가 양수인 복소수 $z \in \mathbb{C}$ ($\mathrm{Re}(z) > 0$)에 대하여 다음과 같은 이상적분으로 **감마함수(Gamma function)** $\Gamma(z)$를 정의하였다.

$$
\Gamma(z) := \int_0^{\infty} t^{z-1} e^{-t}\,dt \qquad (\mathrm{Re}(z) > 0)
$$

여기서 $t > 0$에 대한 복소 거듭제곱은 [`00_bridge/01`단원 3.1절](../00_bridge/01_complex_plane_and_euler.md)에서 배운 대로 $t^{z-1} := e^{(z-1)\log t}$이며, 그 절댓값은 $|t^{z-1}| = t^{\mathrm{Re}(z)-1}$이다. 왜 정의역 조건이 정확히 $\mathrm{Re}(z) > 0$인지 적분 구간을 $[0, 1]$과 $[1, \infty)$ 두 조각으로 나누어 확인해 보자($\sigma := \mathrm{Re}(z)$).

- **오른쪽 꼬리 $t \in [1, \infty)$**: 어떤 실수 $\sigma$를 가져오더라도 지수 감쇠 $e^{-t}$가 거듭제곱 $t^{\sigma - 1}$을 압도적으로 짓누르므로 $\int_1^\infty t^{\sigma-1} e^{-t}\,dt < \infty$는 **모든 복소수 $z \in \mathbb{C}$에서 항상 수렴한다.**
- **원점 근처 $t \in (0, 1]$**: $t \to 0^+$일 때 $e^{-t} \to 1$이므로 피적분함수의 크기는 $t^{\sigma - 1}$처럼 행동한다. 고등학교 미적분에서 $\int_\varepsilon^1 t^{\sigma - 1}\,dt = \left[\frac{t^\sigma}{\sigma}\right]_\varepsilon^1$가 $\varepsilon \to 0^+$일 때 유한값 $\frac{1}{\sigma}$로 수렴할 필요충분조건은 지수 **$\sigma = \mathrm{Re}(z) > 0$이다.**

따라서 $\Gamma(z)$는 열린 우반평면 $\mathrm{Re}(z) > 0$ 전체에서 절대수렴하며 정칙함수를 이룬다. 이제 고등학교 부분적분법으로 감마함수가 정말 팩토리얼을 일반화하는지 확인해 보자. 먼저 $z = 1$을 대입하면

$$
\Gamma(1) = \int_0^{\infty} e^{-t}\,dt = \Big[-e^{-t}\Big]_0^{\infty} = 0 - (-1) = 1
$$

이다. 이어서 $\mathrm{Re}(z) > 0$일 때 $\Gamma(z + 1) = \int_0^\infty t^z e^{-t}\,dt$에 $u = t^z$, $dv = e^{-t}\,dt$ ($du = z t^{z-1}\,dt$, $v = -e^{-t}$)로 부분적분을 적용하면, $\mathrm{Re}(z) > 0$ 덕분에 $t \to 0^+$에서 $|t^z e^{-t}| = t^{\mathrm{Re}(z)} e^{-t} \to 0$이고 $t \to \infty$에서도 $0$이므로 경계항이 깔끔하게 사라진다.

$$
\Gamma(z + 1) = \Big[-t^z e^{-t}\Big]_0^{\infty} + \int_0^{\infty} z t^{z-1} e^{-t}\,dt = 0 + z\int_0^{\infty} t^{z-1} e^{-t}\,dt = z\Gamma(z)
$$

이 핵심 점화식 **$\Gamma(z + 1) = z\Gamma(z)$에** $z = 1, 2, 3, \dots$을 차례로 대입하면 $\Gamma(2) = 1\cdot\Gamma(1) = 1!$, $\Gamma(3) = 2\cdot 1! = 2!$, 그리고 모든 자연수 $n \ge 1$에 대하여

$$
\Gamma(n + 1) = n! \qquad \big(\text{즉 } \Gamma(n) = (n - 1)!\big)
$$

을 얻는다(참고로 $z = \frac{1}{2}$에서는 치환 $t = u^2$을 통해 가우스 적분 $\Gamma(\frac{1}{2}) = 2\int_0^\infty e^{-u^2}\,du = \sqrt{\pi}$가 나온다).

### 1.2 점화식을 거꾸로 타고 내려가는 해석적 연속과 단순극점

오일러 적분은 $\mathrm{Re}(z) > 0$에서만 수렴하지만, 방금 얻은 점화식 $\Gamma(z + 1) = z\Gamma(z)$를 $\Gamma(z)$에 대해 거꾸로 풀면 왼쪽 반평면 $\mathrm{Re}(z) \le 0$의 값을 저절로 알 수 있다.

$$
\Gamma(z) = \frac{\Gamma(z + 1)}{z}
$$

만약 $-1 < \mathrm{Re}(z) \le 0$이라면 우변 분자의 변수 $z + 1$은 $\mathrm{Re}(z + 1) > 0$에 들어오므로 $\Gamma(z + 1)$이 이미 정칙함수로 잘 정의되어 있다. 한 번 더 점화식을 적용하면 $\Gamma(z) = \frac{\Gamma(z + 2)}{z(z + 1)}$이 되어 $\mathrm{Re}(z) > -2$까지 확장되고, 임의의 자연수 $k \ge 1$번 반복하면

$$
\Gamma(z) = \frac{\Gamma(z + k)}{z(z + 1)(z + 2)\cdots(z + k - 1)} \qquad (\mathrm{Re}(z) > -k)
$$

를 얻는다. $k$를 얼마든지 키울 수 있으므로([`01`단원 2.2절](./01_holomorphic_and_meromorphic.md)의 유일한 해석적 연속), **$\Gamma(z)$는 복소평면 $\mathbb{C}$ 전체 위의 유리형 함수로 유일하게 확장된다.**

이 분수식에서 분자 $\Gamma(z + k)$는 $\mathrm{Re}(z) > -k$에서 정칙이므로, 극점은 오직 분모 $z(z + 1)\cdots(z + k - 1)$가 $0$이 되는 **양이 아닌 정수** $z = -n$ ($n \in \{0, 1, 2, \dots\}$)에서만 발생할 수 있다. 실제로 $k = n + 1$로 잡고 [`02`단원 2.2절](./02_residues_and_log_derivative.md)의 유수 극한 공식에 대입해 보면

$$
\lim_{\substack{z \to -n \\ z \neq -n}} (z + n)\Gamma(z) = \lim_{z \to -n} \frac{\Gamma(z + n + 1)}{z(z + 1)\cdots(z + n - 1)} = \frac{\Gamma(1)}{(-n)(-n + 1)\cdots(-1)} = \frac{(-1)^n}{n!} \neq 0
$$

이다. 유수가 $0$이 아닌 유한값 $\frac{(-1)^n}{n!}$이므로, [`01`단원 정리 1.3(2)](./01_holomorphic_and_meromorphic.md)에 의해 모든 양이 아닌 정수 $z = 0, -1, -2, -3, \dots$은 예외 없이 $\Gamma(z)$의 **단순극점이다.**

### 1.3 감마함수의 무영점성과 리만 완비 인자 $\Gamma_{\mathbb{R}}(s)$

극점 지도는 완성되었다. 그렇다면 반대로 **$\Gamma(z) = 0$이 되는 영점은** 복소평면 어딘가에 있을까? 정답은 **"단 한 개도 없다"** 이다. 오일러의 반사 공식(Reflection formula)

$$
\Gamma(z)\Gamma(1 - z) = \frac{\pi}{\sin(\pi z)} \qquad (z \notin \mathbb{Z})
$$

을 떠올리면 직관이 아주 명쾌해진다. 우변의 분모 $\sin(\pi z)$는 유한한 복소수 값만 가지므로 분수 $\frac{\pi}{\sin(\pi z)}$는 절대 $0$이 될 수 없다. 만약 어떤 복소수 $z_0 \in \mathbb{C}$에서 $\Gamma(z_0) = 0$이라면, 곱해서 $0$이 아닌 값을 만들기 위해 반대편 인자 $\Gamma(1 - z_0)$가 무한대로 폭발하는 극점이어야 한다. 그런데 1.2절에서 $\Gamma$의 극점은 오직 $1 - z_0 \in \{0, -1, -2, \dots\}$, 즉 **$z_0 \in \{1, 2, 3, \dots\}$일 때뿐임을** 이미 확인했다. 정작 자연수 $z_0 = n \ge 1$에서는 $\Gamma(n) = (n - 1)! \ge 1 \neq 0$이므로 모순이다. 따라서 $\Gamma(z)$는 복소평면 어디에서도 $0$이 될 수 없다.

이 결과와 리만이 도입한 완비 감마 인자의 성질을 주증명 제1장 명제 1.3에 바로 쓸 수 있도록 정리하자.

**정리 3.1 (감마함수와 리만 완비 인자 $\Gamma_{\mathbb{R}}(z)$의 무영점성 및 극점 구조)**
1. **$\Gamma(z)$의 무영점성과 극점**: 유리형 함수 $\Gamma(z)$는 복소평면 $\mathbb{C}$ 위의 **어느 점에서도 영점을 갖지 않으며**($\Gamma(z) \neq 0$), 극점은 오직 $z \in \{0, -1, -2, -3, \dots\}$에서의 단순극점뿐이다.
2. **리만 완비 인자 $\Gamma_{\mathbb{R}}(z)$와 지표 감마 인자 $\gamma_\chi(s)$**: 복소수 $z \in \mathbb{C}$에 대하여 **완비 아르키메데스 인자(Completed Archimedean factor)를**
   $$
   \Gamma_{\mathbb{R}}(z) := \pi^{-z/2}\Gamma\left(\frac{z}{2}\right)
   $$
   로 정의하고, 디리클레 지표 $\chi$의 홀짝성 지수 $\delta_\chi \in \{0, 1\}$ ($\chi(-1) = (-1)^{\delta_\chi}$)에 대하여 $\gamma_\chi(s) := \Gamma_{\mathbb{R}}(s + \delta_\chi)$로 정의하자.
   - $\pi^{-z/2} = e^{-(z/2)\log\pi} \neq 0$ ([`00_bridge/01`단원 정리 1.3](../00_bridge/01_complex_plane_and_euler.md))이므로, $\Gamma_{\mathbb{R}}(z)$ 역시 **복소평면 어디에서도 영점을 갖지 않으며**, 극점은 오직 $\frac{z}{2} \in \{0, -1, -2, \dots\}$, 즉 **양이 아닌 짝수 정수**
     $$
     z \in \{0, -2, -4, -6, \dots\}
     $$
     에서의 단순극점뿐이다.
   - 특히 우반평면 $\mathrm{Re}(s) > 0$에 있는 모든 복소수 $s$에 대하여, $\delta_\chi \in \{0, 1\}$이므로 $\mathrm{Re}(s + \delta_\chi) \ge \mathrm{Re}(s) > 0$이다. 따라서 **$\mathrm{Re}(s) > 0$ 전체에서 $\Gamma_{\mathbb{R}}(s)$와 $\gamma_\chi(s)$는 극점도 영점도 없는 정칙·무영점 함수이다**($\gamma_\chi(s) \neq 0$).

> **출처 및 부록 안내**: 바이어슈트라스(Karl Weierstrass, 1856)는 역수 $\frac{1}{\Gamma(z)} = z e^{\gamma z}\prod_{n=1}^\infty \left(1 + \frac{z}{n}\right)e^{-z/n}$이 복소평면 전체에서 수렴하는 전해석함수임을 보여 $\Gamma(z)$의 무영점성과 단순극점 구조를 동시에 증명하였다. 상세 증명 스케치는 [`appendix/01` 코시 해석성 및 감마함수 문서](../../appendix/01_analytic_theorems/cauchy_analyticity_and_gamma_function.md)에 수록되어 있다.

> **왜 $\zeta(s)$는 음의 짝수 $-2, -4, -6, \dots$에서 '자명한 영점'을 갖는가? (명제 1.3(b) 독해 팁)**:
> 리만의 완비 제타 함수 $\Lambda(z) := \Gamma_{\mathbb{R}}(z)\zeta(z)$는 $\Lambda(z) = \Lambda(1 - z)$ 대칭을 만족하며 $z = 0, 1$에서의 단순극점 외에는 영점 없이 매끄럽다(특히 $n \ge 1$일 때 $1 - (-2n) = 2n + 1 > 1$에서 $\Lambda(-2n) = \Lambda(2n + 1) > 0$으로 유한한 양수이다). 이를 $\zeta(z)$에 대해 풀면
> $$
> \zeta(z) = \frac{\Lambda(z)}{\Gamma_{\mathbb{R}}(z)}
> $$
> 이다. $z = -2, -4, -6, \dots$을 대입하면 분자 $\Lambda(-2n)$은 $0$이 아닌 유한한 수인데 **분모 $\Gamma_{\mathbb{R}}(-2n)$이 단순극점으로 무한대($\infty$)로 치솟으므로**, 유한한 수를 무한대로 나눈 결과로 $\zeta(-2n) = 0$이 강제로 만들어진다. 즉 제타 함수의 자명한 영점은 소수의 파동 때문이 아니라 순전히 감마 인자의 극점 때문에 생기는 그림자인 셈이다(원문 명제 1.3(b) 증명에서는 Lean 4 형식화 관례에 맞추어 극점에서 역수를 $0$으로 할당한 표현으로 이를 서술하고 있으며, $z \notin \{0, -2, -4, \dots\}$이면 $\Gamma_{\mathbb{R}}(z)$가 유한하고 $0$이 아닌 복소수여서 $\zeta(z) = 0 \iff \Lambda(z) = 0$이 성립한다).

![감마함수의 극점·무영점 구조와 라플라스 변환의 수렴횡좌표](../../img/01_complex_analysis/03_gamma_and_laplace_abscissa.png)

> **그림 3.1**: (a) 실수축 위에서 본 감마함수 $\Gamma(x)$. 모든 점에서 $0$을 지나지 않으며($\Gamma(x) \neq 0$), $x = 0, -1, -2, -3, \dots$에서 단순극점을 갖는다. $\Gamma_{\mathbb{R}}(s) = \pi^{-s/2}\Gamma(s/2)$에서는 이 극점들이 $s = 0, -2, -4, \dots$으로 두 배 간격으로 벌어져 $\zeta(s)$의 자명한 영점을 만들어 낸다. (b) 음이 아닌 함수 $h(v) \ge 0$의 이동 라플라스 변환 $H(s)$에서 수렴횡좌표 $\sigma_c$의 기하학. 만약 실수 점 $s = \sigma_c$에 특이점이 없다면 $\sigma_1 > \sigma_c$ 중심의 테일러 원판이 $\sigma_c$ 왼쪽의 $\sigma_2 < \sigma_c$까지 침범하여 토넬리 정리에 의해 적분이 수렴해 버리므로 모순이 발생한다.

---

## 2. 이동 라플라스 변환(멜린 변환)과 수렴횡좌표

### 2.1 멜린 변환에서 이동 라플라스 변환으로 ($y = e^v$ 로그 치환)

주증명 제2장에서는 양의 실수 $y \ge 1$ 위에서 정의된 가중 소수 나머지 함수 $R_q(y)$를 분석하기 위해 $y^{-s}$를 곱해 $[1, \infty)$에서 적분하는 **멜린 변환(Mellin transform)을** 생각한다. 여기서 곱셈 척도 $y \in [1, \infty)$를 로그 치환 $v = \log y \in [0, \infty)$, 즉

$$
y = e^v, \qquad dy = e^v\,dv
$$

로 바꾸면 적분 구간이 $[0, \infty)$로 바뀌면서 지수함수가 하나로 합쳐진다.

$$
\int_1^{\infty} R_q(y) y^{-s}\,dy = \int_0^{\infty} R_q(e^v) e^{-sv} e^v\,dv = \int_0^{\infty} R_q(e^v) e^{(1-s)v}\,dv
$$

우변처럼 실수 함수 $f(v)$ ($v \ge 0$)에 지수 가중치 $e^{(1-s)v}$를 곱해 적분하는 변환

$$
g(s) := \int_0^{\infty} f(v) e^{(1-s)v}\,dv
$$

을 표준 라플라스 변환 $\int_0^\infty f(v)e^{-wv}\,dv$에서 변수 $w$ 자리에 $s - 1$을 넣었다는 뜻에서 **이동 라플라스 변환(Shifted Laplace transform)이라** 부른다. 주증명 정리 2.1(1)과 보조정리 2.2(2)에서 직접 쓰이는 기본 적분 공식들을 먼저 증명해 두자.

**정리 3.2 (기본 이동 라플라스 적분 공식)**
1. 임의의 실수 $\beta \in \mathbb{R}$, 시작점 $v_0 \ge 0$, 그리고 $\mathrm{Re}(s) > \beta$를 만족하는 모든 복소수 $s \in \mathbb{C}$에 대하여 다음이 성립한다.
   $$
   \int_{v_0}^{\infty} e^{(\beta - s)v}\,dv = \frac{e^{(\beta - s)v_0}}{s - \beta}
   $$
   특히 $\beta = 1$, $v_0 = 0$을 대입하면 $\mathrm{Re}(s) > 1$에서 $\displaystyle \int_0^{\infty} e^{(1 - s)v}\,dv = \frac{1}{s - 1}$이다.
2. $\mathrm{Re}(s) > 1$인 모든 복소수 $s \in \mathbb{C}$와 음이 아닌 정수 $k \in \{0, 1, 2, \dots\}$에 대하여 다음이 성립한다.
   $$
   \int_0^{\infty} v^k e^{(1 - s)v}\,dv = \frac{k!}{(s - 1)^{k+1}}
   $$
   특히 $k = 1$일 때 $\displaystyle \int_0^{\infty} v e^{(1 - s)v}\,dv = \frac{1}{(s - 1)^2}$이다.

**증명.**
(1) $\mathrm{Re}(s) > \beta$이므로 $s - \beta \neq 0$이다. 실수 변수 $v$에 대해 복소지수함수를 미분하면 $\frac{d}{dv}\left(-\frac{e^{(\beta - s)v}}{s - \beta}\right) = e^{(\beta - s)v}$이다. 상한 $V \to +\infty$에서 절댓값을 확인하면 $\mathrm{Re}(\beta - s) = \beta - \mathrm{Re}(s) < 0$이므로 [`00_bridge/01`단원 정리 1.3](../00_bridge/01_complex_plane_and_euler.md)에 의해

$$
\big|e^{(\beta - s)V}\big| = e^{(\beta - \mathrm{Re}(s))V} \xrightarrow{V \to +\infty} 0
$$

이다. 따라서 정적분을 계산하면 $\left[-\frac{e^{(\beta - s)v}}{s - \beta}\right]_{v_0}^{\infty} = 0 - \left(-\frac{e^{(\beta - s)v_0}}{s - \beta}\right) = \frac{e^{(\beta - s)v_0}}{s - \beta}$를 얻는다.
(2) $k = 0$일 때는 (1)의 특수한 경우이다. $k \ge 1$일 때 $u = v^k$, $dv' = e^{(1-s)v}\,dv$ ($v' = -\frac{e^{(1-s)v}}{s - 1}$)로 부분적분하면, $\mathrm{Re}(1 - s) < 0$이므로 $v = 0$ ($0^k = 0$)과 $v \to \infty$ ($V^k e^{(1-\mathrm{Re}(s))V} \to 0$) 양쪽 끝에서 경계항이 $0$이 되어

$$
\int_0^{\infty} v^k e^{(1 - s)v}\,dv = \left[-\frac{v^k e^{(1 - s)v}}{s - 1}\right]_0^{\infty} + \frac{k}{s - 1}\int_0^{\infty} v^{k-1} e^{(1 - s)v}\,dv = \frac{k}{s - 1}\int_0^{\infty} v^{k-1} e^{(1 - s)v}\,dv
$$

이다. $k = 1, 2, \dots$에 대해 차례로 대입하면 $\frac{k!}{(s - 1)^{k+1}}$이 귀납적으로 도출된다. $\square$

> **실전 대수 검산 (주증명 정리 2.1(1) 마지막 줄)**:
> 주증명 정리 2.1(1)에서는 $R_q(e^v) = S_0(e^v) - S_1(e^v) - \frac{v}{\varphi(q)} - c_q$의 각 항에 이동 라플라스 변환과 정리 3.2($k = 0, 1$)를 적용하여 다음 식을 얻는다:
> $$
> \int_0^{\infty} R_q(e^v)e^{(1-s)v}\,dv = \left(\frac{1}{s - 1} - \frac{1}{s}\right)\left(\frac{s}{\varphi(q)(s - 1)} + G_q(s)\right) - \frac{1}{\varphi(q)(s - 1)^2} - \frac{c_q}{s - 1}
> $$
> 앞쪽 괄호를 통분하면 $\frac{1}{s - 1} - \frac{1}{s} = \frac{s - (s - 1)}{s(s - 1)} = \frac{1}{s(s - 1)}$이다. 이를 전개하면 첫째 항 $\frac{1}{s(s - 1)} \cdot \frac{s}{\varphi(q)(s - 1)} = \frac{1}{\varphi(q)(s - 1)^2}$이 뒤따르는 $-\frac{1}{\varphi(q)(s - 1)^2}$과 **정확히 상쇄되어** 사라지고, 남는 항을 $s - 1$로 묶으면 단번에 $\frac{G_q(s)/s - c_q}{s - 1}$이 튀어나온다.

### 2.2 지수 성장 함수의 라플라스 정칙성과 유한 구간 전해석성

주증명 제2장에서는 "함수 $v \mapsto R_q(e^v)$는 **가측함수(Measurable function)이며** $|R_q(e^v)| \le C e^v$를 만족한다"는 표현이 등장한다. 대학 해석학의 르베그 적분론에서 '가측함수'란 넓이(적분)를 잴 수 없을 만큼 기괴하게 쪼개진 집합론적 병리 현상이 없는 정상적인 함수들을 뜻한다. 연속함수, 다항함수, 지수함수뿐 아니라 $R_q(e^v)$처럼 유한 개씩 건너뛰는 계단 불연속점($v = \log n$)을 가진 조각별 연속함수는 **전부 다 자동으로 가측함수이므로**, 고등학교에서 보던 보통 함수들로 편안하게 읽으면 충분하다.

이제 피적분함수의 성장 속도가 라플라스 변환의 정칙 영역을 어떻게 결정하는지 정리하자.

**정리 3.3 (이동 라플라스 변환의 정칙성, 도함수 공식, 유한 구간 전해석성)**
가측함수 $f : [0, \infty) \to \mathbb{R}$가 어떤 상수 $C > 0$에 대하여 모든 $v \ge 0$에서 $|f(v)| \le C e^v$를 만족한다고 하자.
1. **반평면 $\mathrm{Re}(s) > 2$에서의 정칙성과 적분 기호 안쪽 미분**: $\mathrm{Re}(s) > 2$인 모든 복소수 $s$에서 적분 $g(s) := \int_0^\infty f(v)e^{(1-s)v}\,dv$는 절대수렴하며 $\mathrm{Re}(s) > 2$ 위의 정칙함수를 정의한다. 또한 모든 $n \ge 1$에 대하여 $n$계 복소도함수는 적분 기호 안쪽에서 변수 $s$로 미분한 것과 같다.
   $$
   g^{(n)}(s) = \int_0^{\infty} (-v)^n f(v) e^{(1-s)v}\,dv \qquad (\mathrm{Re}(s) > 2)
   $$
2. **유한 구간 적분의 전해석성**: 임의의 유한한 절단점 $v_0 \ge 0$에 대하여, 유한 구간 $[0, v_0]$ 위에서만 적분한 함수
   $$
   g_{v_0}(s) := \int_0^{v_0} f(v) e^{(1-s)v}\,dv
   $$
   는 수렴 조건 없이 **복소평면 $\mathbb{C}$ 전체에서 정칙인 전해석함수이다.**

**직관 및 정당화.**
(1) $s = \sigma + it$ ($\sigma = \mathrm{Re}(s) > 2$)라 놓으면 $|f(v)e^{(1-s)v}| = |f(v)|e^{(1-\sigma)v} \le C e^v e^{(1-\sigma)v} = C e^{(2-\sigma)v}$이다. $\sigma > 2$이면 지수 계수 $2 - \sigma < 0$이므로 정리 3.2(1)에 의해 상계 적분이 $\frac{C}{\sigma - 2} < \infty$로 깔끔하게 수렴한다. 마찬가지로 $v^n$을 곱해도 지수 감쇠 $e^{(2-\sigma)v}$가 다항 성장을 압도하므로, 차분 $\frac{e^{(1-(s+h))v} - e^{(1-s)v}}{h} \to -v e^{(1-s)v}$에 지배수렴정리를 적용하면 적분 기호 안으로 미분이 자유롭게 들어가 $\frac{d^n}{ds^n} e^{(1-s)v} = (-v)^n e^{(1-s)v}$를 얻는다.
(2) 적분 구간이 유한한 $[0, v_0]$이면 무한대 꼬리($v \to \infty$)로 발산할 위험 자체가 아예 없다. 어떤 복소수 $s \in \mathbb{C}$를 가져오더라도 닫힌 유한 구간 $v \in [0, v_0]$ 위에서 $|f(v)e^{(1-s)v}| \le C e^{v_0} \max(1, e^{(1-\mathrm{Re}(s))v_0})$으로 유계이며, 지수함수의 멱급수 $e^{(1-s)v} = \sum_{n=0}^\infty \frac{(1-s)^n v^n}{n!}$이 $v \in [0, v_0]$에서 균등수렴하므로 적분 결과 역시 $\mathbb{C}$ 전체에서 수렴하는 멱급수(전해석함수)가 된다. $\square$

### 2.3 수렴횡좌표($\sigma_c$)와 토넬리 적분-급수 교환 정리

보조정리 2.2(2)(단측 란다우 보조정리)에서는 단측 부등식 $f(v) \le e^{(\beta - 1)v}$ ($v \ge v_0$)를 이항하여 **항상 $0$ 이상인 부호 고정 함수**

$$
h(v) := e^{(\beta - 1)v} - f(v) \ge 0 \qquad (v \ge v_0)
$$

를 만든다. 이처럼 음이 아닌 가측함수 $h : [v_0, \infty) \to [0, \infty)$에 대하여, 이동 라플라스 적분이 수렴하기 시작하는 실수 경계선을 **수렴횡좌표(Abscissa of convergence)라** 부르고 $\sigma_c$로 표기한다.

$$
\sigma_c := \inf\left\{\sigma \in \mathbb{R} : \int_{v_0}^{\infty} h(v) e^{(1 - \sigma)v}\,dv < \infty\right\}
$$

왜 '수렴반경'이 아니라 '수렴횡좌표(가로 좌표)'라고 부를까? $v \ge v_0 \ge 0$이고 $h(v) \ge 0$이므로, 실수 $\sigma$가 커질수록 가중치 $e^{(1-\sigma)v}$는 단조감소한다. 따라서 어떤 $\sigma_0$에서 적분이 수렴하면, 그보다 오른쪽에 있는 **우반평면 $\mathrm{Re}(s) > \sigma_c$ 전체의 모든 복소수 $s$에 대하여**($\sigma_c < \sigma_0 < \mathrm{Re}(s)$인 $\sigma_0$를 하나 고르면)

$$
\big|h(v)e^{(1-s)v}\big| = h(v)e^{(1 - \mathrm{Re}(s))v} \le h(v)e^{(1 - \sigma_0)v}
$$

가 성립하여 $H(s) := \int_{v_0}^\infty h(v)e^{(1-s)v}\,dv$가 절대수렴하고 정칙함수가 되는 반면, 경계선 왼쪽의 실수 $\sigma < \sigma_c$에서는 적분이 $\int_{v_0}^\infty h(v)e^{(1-\sigma)v}\,dv = +\infty$로 발산하기 때문이다(그림 3.1(b)).

이때 $H(s)$를 점 $\sigma_1 > \sigma_c$에서 테일러 급수로 전개한 뒤 무한급수 기호 $\sum_{n=0}^\infty$와 적분 기호 $\int_{v_0}^\infty$의 순서를 맞바꾸어야 하는 결정적인 순간이 찾아온다. 일반적인 부호 교대 급수에서는 급수와 적분의 순서를 함부로 바꾸면 값이 달라질 수 있다. 그러나 1909년 레오니다 토넬리(Leonida Tonelli)가 증명한 다음 정리는 **모든 항이 $0$ 이상일 때는 아무런 추가 조건 없이 언제나 교환이 허용됨을** 보장한다.

**정리 3.4 (토넬리의 적분-급수 교환 정리, Tonelli's Theorem, 1909)**
구간 $[v_0, \infty)$ 위에서 정의된 가측함수들의 열 $u_0, u_1, u_2, \dots$이 모든 $n \ge 0$과 $v \ge v_0$에 대하여 **음이 아닌 값** $u_n(v) \ge 0$을 가지면, 유한 수렴 여부와 무관하게($+\infty = +\infty$ 포함) 다음 등식이 무조건 성립한다.

$$
\sum_{n=0}^{\infty} \int_{v_0}^{\infty} u_n(v)\,dv = \int_{v_0}^{\infty} \left(\sum_{n=0}^{\infty} u_n(v)\right)dv
$$

> **출처 및 부록 안내**: 음이 아닌 항들의 부분합 $S_N(v) = \sum_{n=0}^N u_n(v)$은 $N$이 커질수록 단조증가하므로($0 \le S_0 \le S_1 \le \cdots$), 양수와 음수의 상쇄 진동이 전혀 발생하지 않아 단조수렴정리(Monotone convergence theorem)로부터 즉시 도출된다. 자세한 증명 해설과 제5장의 스털링 부등식은 [`appendix/01` 토넬리 정리 및 스털링 부등식 문서](../../appendix/01_analytic_theorems/tonelli_and_stirling_bounds.md)에 함께 정리되어 있다.

토넬리 정리가 단측 란다우 보조정리에서 어떻게 마법처럼 작동하는지 부호 계산만 미리 맛보아 두자. $\sigma_1 > \sigma_c$보다 **왼쪽에 있는 실수** $\sigma_2 < \sigma_1$을 택해 $H$의 테일러 급수 일반항 $\frac{H^{(n)}(\sigma_1)}{n!}(\sigma_2 - \sigma_1)^n$을 적어 보자. 정리 3.3(1)에서 미분할 때 튀어나온 $(-v)^n$과 왼쪽 이동 $(\sigma_2 - \sigma_1)^n$이 만나면, **두 마이너스 부호가 정확히 곱해져 플러스로 통일된다:**

$$
\frac{H^{(n)}(\sigma_1)}{n!}(\sigma_2 - \sigma_1)^n = \int_{v_0}^{\infty} \frac{(-v)^n}{n!}(\sigma_2 - \sigma_1)^n h(v)e^{(1-\sigma_1)v}\,dv = \int_{v_0}^{\infty} \underbrace{\frac{\big((\sigma_1 - \sigma_2)v\big)^n}{n!} h(v)e^{(1-\sigma_1)v}}_{u_n(v) \,\ge\, 0 \text{ (모든 } n \text{ 에서 양수·영)}}\,dv
$$

$\sigma_1 - \sigma_2 > 0$, $v \ge 0$, $h(v) \ge 0$이므로 피적분함수 $u_n(v)$는 모든 $n \ge 0$에서 완벽하게 $0$ 이상이다. 따라서 토넬리 정리(정리 3.4)를 아무런 제약 없이 적용해 $\sum_{n=0}^\infty$을 적분 안으로 밀어 넣으면, 지수함수 급수 $\sum_{n=0}^\infty \frac{((\sigma_1 - \sigma_2)v)^n}{n!} = e^{(\sigma_1 - \sigma_2)v}$가 합쳐지면서 $e^{(\sigma_1 - \sigma_2)v} e^{(1 - \sigma_1)v} = e^{(1 - \sigma_2)v}$를 복원해 내는 것이다.

---

## 3. 이 단원을 마치면 바로 읽을 수 있는 주증명(`main_proof/`) 대목

이로써 `textbook/01_complex_analysis/`의 세 단원이 모두 완성되었다. 본 단원의 도구들은 [`main_proof/`](../../main_proof/README.md) [제1장](../../main_proof/01_introduction_and_main_results.md)~[제2장](../../main_proof/02_analytic_reduction.md)의 다음 대목들과 직결된다.

1. **제1장 1.2절 명제 1.3 증명 전체 (아르키메데스 인자 $\gamma_\chi(s)$와 $\Gamma_{\mathbb{R}}(s)$ 처리)**:
   - (a) 디리클레 $L$-함수의 임계띠 $0 < \mathrm{Re}(s) < 1$에서 정리 3.1(2)에 의해 $\mathrm{Re}(s + \delta_\chi) > 0 \implies \gamma_\chi(s) \neq 0$이므로, 함수방정식에서 감마 인자가 영점을 흡수할 가능성을 완전히 배제하고 $L(s, \chi) = 0 \implies L(1 - s, \chi^{-1}) = 0$을 얻는다.
   - (b) 리만 제타 함수에서 자명한 영점 $\{-2, -4, \dots\}$과 $s = 0, 1$을 제외하면 정리 3.1(2)에 의해 $\Gamma_{\mathbb{R}}(s)$와 $\Gamma_{\mathbb{R}}(1 - s)$가 영점도 극점도 갖지 않아 $\zeta(s) = 0 \implies \Lambda(s) = 0 \implies \Lambda(1 - s) = 0 \implies \zeta(1 - s) = 0$이 성립한다.
2. **제2장 2.1절 정리 2.1(1)의 이동 라플라스 적분 대수 정리**:
   - 정리 3.2의 $k = 0, 1$ 적분 공식과 분수 통분 상쇄로 $\int_0^\infty R_q(e^v)e^{(1-s)v}\,dv = \frac{G_q(s)/s - c_q}{s - 1}$을 직접 계산할 수 있다.
3. **제2장 2.2절 보조정리 2.2(2) (단측 란다우 보조정리) 증명의 해석적 핵심**:
   - 분해식 $H(s) = \frac{e^{(\beta - s)v_0}}{s - \beta} - g(s) + \int_0^{v_0} f(v)e^{(1-s)v}\,dv$에서 왜 첫째 항(정리 3.2(1))과 셋째 유한 적분 항(정리 3.3(2))이 모두 $s = \sigma_c > \beta$에서 정칙이어서 $H$의 특이점이 고스란히 $g$의 극점으로 전가되는지, 그리고 왜 토넬리 정리(정리 3.4)가 $s = \sigma_c$에서의 특이점 존재를 강제하는지 모든 조각이 준비되었다.

이제 다음 파트인 [`02_analytic_number_theory/`](../02_analytic_number_theory/README.md)로 넘어가 디리클레 지표 직교성, 폰 망골트 함수 $\Lambda(n)$, 단측 란다우 보조정리의 완결 증명, 그리고 타우버 정리를 익히면 주증명 제1장과 제2장 전체를 처음부터 끝까지 완독할 수 있다.
