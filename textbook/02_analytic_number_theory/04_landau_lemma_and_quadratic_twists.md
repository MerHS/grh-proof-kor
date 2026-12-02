# 04. 단측 란다우 보조정리와 이차 비틀림 극점 분리

> **상위 목차**: [`textbook/02_analytic_number_theory/`](./README.md) | **이전 단원**: [`03_zero_free_region_and_tauberian.md`](./03_zero_free_region_and_tauberian.md) | **다음 파트**: [`03_algebraic_number_theory/`](../03_algebraic_number_theory/README.md)

## 단원 개요

이 단원은 주증명 제2장의 정점이자, 제3~7장의 모든 산술 기하학·보형 형식 이론이 일반화 리만 가설과 만나는 유일한 접점인 **단측 무영점 판정법(One-sided zero-free criterion, 정리 2.3)을** 완성한다.

고전 해석적 정수론의 상식에서 우반평면 $\mathrm{Re}(s) > \beta$의 무영점성을 증명하려면 소수 오차항의 위쪽과 아래쪽 진동을 모두 짓누르는 **양측 절댓값 상계** $|R_{q_0}(y)| \le y^{\beta - 1}$이 필요하다고 여겨져 왔다. 절댓값이 작아야만 라플라스 적분 $\int_0^\infty R_{q_0}(e^v)e^{(1-s)v}\,dv$가 $\mathrm{Re}(s) > \beta$에서 절대수렴하기 때문이다. 그러나 본 증명은 **절댓값 기호를 과감히 벗겨 내고 오직 위쪽 천장 $R_{q_0}(y) \le y^{\beta - 1}$만 막아 주면** (아래쪽으로 얼마나 깊게 출렁이든 전혀 상관없이) 허수 높이 $\mathrm{Im}(\rho)$가 아무리 높은 영점까지도 모조리 사라진다는 놀라운 사실을 증명한다. 이 돌파구를 가능하게 하는 2단 잠금장치 — **단측 란다우 보조정리(보조정리 2.2(2))와** **이차 비틀림 극점 분리(보조정리 2.2(1))** — 를 바닥부터 완주해 보자.

---

## 1. 단측 란다우 보조정리(One-Sided Landau's Lemma): 양수 적분의 실수축 장벽

### 1.1 부호 교대 급수 vs 양수 적분: 왜 부호가 고정되면 실수축에 특이점이 박히는가?

복소평면에서 무한급수나 이상적분이 어느 세로 경계선 $\mathrm{Re}(s) = \sigma_c$에서 수렴을 멈출 때, 과연 그 경계선 위의 **실수 점 $s = \sigma_c$에** 반드시 특이점(극점)이 존재해야 할까? 두 가지 대조적인 예를 비교해 보면 핵심 직관이 단번에 잡힌다.

1. **부호가 교대로 바뀌는 급수(실수축에 특이점이 없어도 수렴이 멈춤)**:
   교대 제타 급수 $\eta(s) := \sum_{n=1}^\infty \frac{(-1)^{n-1}}{n^s} = 1 - \frac{1}{2^s} + \frac{1}{3^s} - \frac{1}{4^s} + \cdots$를 생각하자. 짝수 항에 $-2 \cdot \frac{1}{2^s}$을 보태어 정리하면 $\eta(s) = (1 - 2^{1-s})\zeta(s)$이다. 앞의 인자 $(1 - 2^{1-s})$가 $s = 1$에서 $0$이 되어 $\zeta(s)$의 유일한 극점을 지워 버리므로, **$\eta(s)$는 복소평면 어디에서도 극점을 갖지 않는 전해석함수이다.** 그럼에도 위 급수는 $\mathrm{Re}(s) > 0$에서만 수렴하고 $\mathrm{Re}(s) \le 0$에서는 발산한다(수렴 경계 $\sigma_c = 0$이지만 정작 실수 점 $s = 0$에서는 $\eta(0) = \frac{1}{2}$로 아주 멀쩡히 정칙이다). 플러스와 마이너스의 미묘한 상쇄가 깨져서 발산할 뿐 함수 자체의 폭발이 아니기 때문이다.

2. **피적분함수가 음이 아닌 적분($h(v) \ge 0$, 실수축 점 $s = \sigma_c$에 반드시 특이점이 박힘)**:
   반대로 모든 $v \ge v_0$에서 **부호가 하나로 고정된 함수 $h(v) \ge 0$의** 이동 라플라스 적분 $H(s) = \int_{v_0}^\infty h(v)e^{(1-s)v}\,dv$를 보자. 세로선 $s = \sigma + it$ 위에서 피적분함수는 $h(v)e^{(1-\sigma)v}e^{-itv}$이다. 허수부 $t \neq 0$가 들어가면 회전 인자 $e^{-itv}$가 사방으로 방향을 틀어 적분 크기를 오히려 줄여 줄 뿐이며, 모든 양수 기여가 회전 상쇄 없이 정면으로 합쳐지는 최악의 지점이 바로 **실수축 점 $s = \sigma$ ($t = 0$)이다.**
   1905년 에드문트 란다우(Edmund Landau)는 이 관찰을 정교화하여, $h(v) \ge 0$일 때는 **수렴횡좌표 $\sigma_c$ 바로 위의 실수 점 $s = \sigma_c$가 반드시 $H(s)$의 진짜 해석적 특이점(극점 등)이어야만 한다는** 정리를 확립하였다. 만약 실수축 문지기 점 $s = \sigma_c$에 아무런 특이점이 없다면, 적분 수렴 영역이 그 점을 뚫고 왼쪽 반평면 전체로 한꺼번에 밀려 내려가기 때문이다.

### 1.2 단측 상계를 비음수 함수로 뒤집기: 보조정리 2.2(2)의 완전 증명

이제 주증명 제2.2절이 단측 상계 $f(v) \le e^{(\beta - 1)v}$를 어떻게 란다우의 양수 적분 틀에 끼워 넣는지 보자. 발상의 전환은 놀라울 만큼 간결하다. 이항하여 **천장에서 $f(v)$를 뺀 여유분 함수 $h(v)$를** 정의하는 것이다.

$$
f(v) \le e^{(\beta - 1)v} \iff h(v) := e^{(\beta - 1)v} - f(v) \ge 0 \qquad (\forall v \ge v_0)
$$

이 식의 위력을 음미해 보자. 만약 $f(v) = R_{q_0}(e^v)$가 어느 구간에서 음수 방향인 $-1000$으로 곤두박질치더라도, $h(v) = e^{(\beta - 1)v} - (-1000) > 0$은 오히려 더 큰 양수가 될 뿐 **비음수 조건 $h(v) \ge 0$은 단 한 순간도 깨지지 않는다.** 이제 [`01_complex_analysis/`](../01_complex_analysis/README.md)의 세 단원에서 준비한 복소해석 도구들을 총동원하여 보조정리 2.2(2)를 처음부터 끝까지 증명하자.

**정리 4.1 (단측 란다우 보조정리 — 주증명 보조정리 2.2(2))**
실수 $\beta > 0$와 가측함수 $f : [0, \infty) \to \mathbb{R}$가 다음 조건을 만족한다고 가정하자.
1. 어떤 상수 $C > 0$와 시작점 $v_0 \ge 0$에 대하여, 모든 $v \ge 0$에서 $|f(v)| \le C e^v$이고 모든 $v \ge v_0$에서 **단측 상계 $f(v) \le e^{(\beta - 1)v}$가** 성립한다.
2. 이동 라플라스 변환 $g(s) := \int_0^\infty f(v)e^{(1-s)v}\,dv$ ($\mathrm{Re}(s) > 2$)가 우반평면 $\mathrm{Re}(s) > 0$ 위의 유리형 함수로 확장되며, $\mathrm{Re}(s) > \beta$에서 기껏해야 단순극점만을 갖는다.
3. $\beta$보다 큰 **모든 실수 $x > \beta$에서** 유수 $r(x) := \lim_{z \to x,\, z \neq x}(z - x)g(z)$가 부호 조건 **$\mathrm{Re}\,r(x) \ge 0$을** 만족한다.

그러면 $g(s)$는 **허수 높이에 관계없이 우반평면 $\mathrm{Re}(s) > \beta$ 전체에서 정칙이다** (특히 $\mathrm{Re}(\rho) > \beta$인 모든 복소수 $\rho$에서 $r(\rho) = 0$이다).

**증명.**
5단계로 나누어 한 줄씩 엄밀하게 따라간다.

- **1단계 ($h(v) \ge 0$ 도입, 수렴횡좌표 $\sigma_c$, 그리고 $H(s)$ 분해식)**:
  $h(v) := e^{(\beta - 1)v} - f(v)$라 놓으면 가정 1에 의해 $v \ge v_0$에서 $h(v) \ge 0$이고, $|h(v)| \le e^{(\beta - 1)v} + C e^v$이다. [`01_complex_analysis/03`단원 2.3절](../01_complex_analysis/03_gamma_and_laplace_mellin.md)과 같이 $h$의 이동 라플라스 수렴횡좌표를
  $$
  \sigma_c := \inf\left\{\sigma \in \mathbb{R} : \int_{v_0}^{\infty} h(v)e^{(1-\sigma)v}\,dv < \infty\right\} \in [-\infty, \infty)
  $$
  로 정의한다. $\sigma > \max(2, \beta)$이면 $e^{(\beta - \sigma)v}$와 $e^{(2 - \sigma)v}$가 모두 지수 감쇠하므로 적분이 유한하게 수렴하여 $\sigma_c \le \max(2, \beta)$이고, 열린 우반평면 $\mathrm{Re}(s) > \sigma_c$ 전체에서 $H(s) := \int_{v_0}^\infty h(v)e^{(1-s)v}\,dv$는 절대수렴하며 정칙함수이다.
  이제 $\mathrm{Re}(s) > \max(2, \beta)$에서 $h(v) = e^{(\beta - 1)v} - f(v)$를 대입하고 $\int_{v_0}^\infty f = \int_0^\infty f - \int_0^{v_0} f$로 쪼개면, [`01_complex_analysis/03`단원 정리 3.2(1)](../01_complex_analysis/03_gamma_and_laplace_mellin.md)에 의해
  $$
  H(s) = \int_{v_0}^{\infty} e^{(\beta - s)v}\,dv - \left(g(s) - \int_0^{v_0} f(v)e^{(1-s)v}\,dv\right) = \frac{e^{(\beta - s)v_0}}{s - \beta} - g(s) + \int_0^{v_0} f(v)e^{(1-s)v}\,dv
  $$
  이다. 우변은 $\mathrm{Re}(s) > 0$ 전체에서 정의된 유리형 함수이고 좌변 $H(s)$는 $\mathrm{Re}(s) > \sigma_c$에서 정칙이므로, 항등 정리([`01_complex_analysis/01`단원 정리 1.2](../01_complex_analysis/01_holomorphic_and_meromorphic.md))에 의해 위 등식은 $\mathrm{Re}(s) > \max(\sigma_c, \beta)$ 전체에서 정칙함수들의 항등식으로 성립한다.

- **2단계 (귀류법 가정 $\sigma_c > \beta$ 와 토넬리 정리에 의한 실수축 특이점 강제)**:
  만약 $\sigma_c \le \beta$라면 이미 5단계 결론으로 직행하므로, 결론을 부정하여 **$\sigma_c > \beta$ ($> 0$)라고 가정하자.** 먼저 $H(s)$의 유리형 연속(위 분해식의 우변)이 실수 점 $s = \sigma_c$ 근방에서 정칙일 수 없음을 보이자([`01_complex_analysis/03`단원 그림 3.1(b)](../01_complex_analysis/03_gamma_and_laplace_mellin.md)).
  만약 우변이 $s = \sigma_c$를 중심으로 하는 어떤 작은 열린 원판 $D(\sigma_c, 3\delta)$ ($0 < 3\delta < \sigma_c - \beta$) 위에서 정칙이라면, $H(s)$는 합집합 열린영역 $U := \{\mathrm{Re}(s) > \sigma_c\} \cup D(\sigma_c, 3\delta)$ 위에서 정칙이다. 이제 $\sigma_c$보다 살짝 오른쪽에 있는 실수 중심 $\sigma_1 := \sigma_c + \delta > \sigma_c$를 잡자. 삼각부등식에 의해 열린 원판 $D(\sigma_1, 2\delta)$는 통째로 $U$ 안에 포함되므로, 코시 해석성 정리([`01_complex_analysis/01`단원 정리 1.1(2)](../01_complex_analysis/01_holomorphic_and_meromorphic.md))에 의해 $\sigma_1$ 중심의 테일러 급수는 **$\sigma_c$보다 왼쪽에 있는 실수 점** $\sigma_2 := \sigma_c - \frac{\delta}{2} \in (\beta, \sigma_c)$ ($|\sigma_2 - \sigma_1| = \frac{3}{2}\delta < 2\delta$)에서 유한한 값 $H(\sigma_2)$로 절대수렴한다.
  한편 $\sigma_1 > \sigma_c$에서는 적분 기호 안쪽 미분 공식([`01_complex_analysis/03`단원 정리 3.3(1)](../01_complex_analysis/03_gamma_and_laplace_mellin.md))에 의해 $H^{(n)}(\sigma_1) = \int_{v_0}^\infty (-v)^n h(v)e^{(1-\sigma_1)v}\,dv$이고, $(-v)^n (\sigma_2 - \sigma_1)^n = \big((\sigma_1 - \sigma_2)v\big)^n \ge 0$이므로 모든 $n \ge 0$에서 피적분함수 $u_n(v) := \frac{((\sigma_1 - \sigma_2)v)^n}{n!}h(v)e^{(1-\sigma_1)v} \ge 0$의 부호가 음이 아니다. 따라서 **토넬리 정리([`01_complex_analysis/03`단원 정리 3.4](../01_complex_analysis/03_gamma_and_laplace_mellin.md))** 로 합과 적분의 순서를 교환하면
  $$
  \begin{aligned}
  \infty > H(\sigma_2) &= \sum_{n=0}^{\infty} \frac{H^{(n)}(\sigma_1)}{n!}(\sigma_2 - \sigma_1)^n = \sum_{n=0}^{\infty} \int_{v_0}^{\infty} \frac{\big((\sigma_1 - \sigma_2)v\big)^n}{n!} h(v)e^{(1-\sigma_1)v}\,dv \\
  &= \int_{v_0}^{\infty} \left(\sum_{n=0}^{\infty} \frac{\big((\sigma_1 - \sigma_2)v\big)^n}{n!}\right) h(v)e^{(1-\sigma_1)v}\,dv \\
  &= \int_{v_0}^{\infty} e^{(\sigma_1 - \sigma_2)v} h(v)e^{(1-\sigma_1)v}\,dv = \int_{v_0}^{\infty} h(v)e^{(1-\sigma_2)v}\,dv
  \end{aligned}
  $$
  를 얻는다. 즉 $\sigma_2 < \sigma_c$에서 적분이 유한하게 수렴해 버리므로 $\sigma_c$가 수렴하는 실수들의 하한이라는 정의에 모순된다. 그러므로 우변 유리형 함수는 반드시 **실수 점 $s = \sigma_c$에서 특이점(극점)을 가져야 한다.**

- **3단계 (특이점의 원인이 오직 $-g(s)$ 의 단순극점뿐임을 확인)**:
  1단계 분해식의 우변 세 항을 점 $s = \sigma_c > \beta$에서 하나씩 점검하자.
  - 첫째항 $\frac{e^{(\beta - s)v_0}}{s - \beta}$는 분모가 $\sigma_c - \beta > 0$이므로 $s = \sigma_c$ 근방에서 완벽히 정칙이다.
  - 셋째항 $\int_0^{v_0} f(v)e^{(1-s)v}\,dv$는 유한 구간 적분이므로 [`01_complex_analysis/03`단원 정리 3.3(2)](../01_complex_analysis/03_gamma_and_laplace_mellin.md)에 의해 복소평면 전체에서 정칙인 전해석함수이다.
  따라서 2단계가 요구한 $s = \sigma_c$에서의 특이점은 오직 가운데 항인 **$-g(s)$가 $s = \sigma_c$에서 극점을 가질 때만** 발생할 수 있으며, 가정 2($\sigma_c > \beta$)에 의해 이는 기껏해야 단순극점이다.

- **4단계 (우극한 부호 $r(\sigma_c) \le 0$ 도출과 가정 $\mathrm{Re}\,r(\sigma_c) \ge 0$ 의 정면충돌)**:
  실수 변수 $s > \sigma_c$에서는 $h(v) \ge 0$과 $e^{(1-s)v} > 0$ 덕분에 적분값 $H(s) = \int_{v_0}^\infty h(v)e^{(1-s)v}\,dv \ge 0$이다. 양수 $(s - \sigma_c) > 0$를 곱해도 여전히 $(s - \sigma_c)H(s) \ge 0$이다. 이제 1단계 분해식의 양변에 $(s - \sigma_c)$를 곱해 오른쪽 실수 극한 $s \to \sigma_c^+$를 취하자. 정칙인 첫째항과 셋째항은 $(s - \sigma_c)$가 곱해져 $0$으로 사라지므로 오직 $-g(s)$의 유수만 남는다.
  $$
  0 \le \lim_{s \to \sigma_c^+} (s - \sigma_c)H(s) = 0 - \lim_{s \to \sigma_c^+} (s - \sigma_c)g(s) + 0 = -r(\sigma_c)
  $$
  따라서 $r(\sigma_c)$는 실수이면서 **$r(\sigma_c) \le 0$을** 만족한다. 그런데 가정 3에 의해 실수 $\sigma_c > \beta$에서 **$\mathrm{Re}\,r(\sigma_c) \ge 0$** (즉 $r(\sigma_c) \ge 0$)이어야 하므로, 두 부등식에 끼인 $r(\sigma_c)$는 꼼짝없이
  $$
  r(\sigma_c) = 0
  $$
  이 될 수밖에 없다.

- **5단계 (제거가능 특이점 모순과 $\mathrm{Re}(s) > \beta$ 전체 정칙성 완결)**:
  기껏해야 단순극점을 갖는 함수 $g$에서 극한 $r(\sigma_c) = \lim_{z \to \sigma_c}(z - \sigma_c)g(z) = 0$이면, [`01_complex_analysis/01`단원 정리 1.3(1)](../01_complex_analysis/01_holomorphic_and_meromorphic.md)에 의해 $s = \sigma_c$는 **제거가능 특이점이어서** $g(s)$와 우변 전체가 $s = \sigma_c$에서 정칙으로 메워진다. 이는 2단계("반드시 특이점이 있어야 한다")와 정면으로 모순된다.
  따라서 귀류법 가정이 틀렸으며 **$\sigma_c \le \beta$가** 확정된다. 이제 열린 반평면 $\mathrm{Re}(s) > \beta$ ($\ge \sigma_c$) 전체에서 $H(s)$가 정칙이고, $\frac{e^{(\beta - s)v_0}}{s - \beta}$와 $\int_0^{v_0} f(v)e^{(1-s)v}\,dv$ 역시 $\mathrm{Re}(s) > \beta$ 전체에서 정칙이므로, 이항한 식
  $$
  g(s) = \frac{e^{(\beta - s)v_0}}{s - \beta} - H(s) + \int_0^{v_0} f(v)e^{(1-s)v}\,dv
  $$
  우변의 세 함수가 모두 정칙이 되어 **$g(s)$는 반평면 $\mathrm{Re}(s) > \beta$ 전체에서 극점 없는 정칙함수이며**, 그 안의 모든 점 $\rho$ ($\mathrm{Re}(\rho) > \beta$)에서 $r(\rho) = 0$이다. $\square$

---

## 2. 이차 비틀림 극점 분리와 단측 무영점 판정법(정리 2.3) 완성

### 2.1 유수 공식 속의 두 복병과 '깨끗한 보조 소수 $d$' 전략

이제 정리 4.1(단측 란다우 보조정리)을 우리의 실제 함수 $f(v) = R_{q_0}(e^v)$에 적용하려 할 때 마주치는 마지막 관문을 살펴보자. [`01_complex_analysis/02`단원 3절](../01_complex_analysis/02_residues_and_log_derivative.md)에서 유도한 주증명 정리 2.1(3)의 유수 공식을 다시 불러오자($\mathrm{Re}(s) > 0, s \neq 1$).

$$
r(s) = \lim_{\substack{z \to s \\ z \neq s}} (z - s)g(z) = \frac{\sum_{\psi \bmod q_0}\big(\mathrm{ord}_s E_\psi - \mathrm{ord}_s E_{\psi\chi_K}\big)}{\varphi(q_0)\,s(1 - s)}
$$

분자 한가운데에 버티고 있는 빼기 항 **$-\mathrm{ord}_s E_{\psi\chi_K}$** ($\chi_K = (\cdot/d)$) 때문에 두 가지 심각한 복병이 도사리고 있다.
1. **실수축 유수 부호 함정**: 정리 4.1의 가정 3을 만족하려면 모든 실수 $x \in (\beta, 1)$에서 $r(x) \ge 0$이어야 한다. 분모 $\varphi(q_0)x(1 - x) > 0$은 양수이지만, 만약 어떤 실수 $x \in (\beta, 1)$에서 $E_\psi(x) \neq 0$ ($\mathrm{ord}_x E_\psi = 0$)인데 하필 이차 비틀림 $E_{\psi\chi_K}(x) = 0$ ($\mathrm{ord}_x E_{\psi\chi_K} \ge 1$)이라면 분자가 음수가 되어 **$r(x) < 0$으로** 가정 3이 깨져 버린다.
2. **목표점 $\rho$ 에서의 영점 상쇄 함정**: 설령 정리 4.1을 통과해 목표 점 $\rho$ ($\mathrm{Re}(\rho) > \beta$)에서 $r(\rho) = 0$을 얻었더라도, 만약 $\sum_\psi \mathrm{ord}_\rho E_\psi = 1$이고 공교롭게도 $\sum_\psi \mathrm{ord}_\rho E_{\psi\chi_K} = 1$이라면 $1 - 1 = 0$으로 상쇄되어 실제로는 $L(\rho, \psi) = 0$인데도 유수가 $0$으로 위장할 수 있다.

어떻게 이 두 복병을 한꺼번에 제압할까? 여기서 이 증명의 절묘한 비대칭성에 주목하자.
- 우리가 영점이 없음을 증명하고 싶은 대상인 **법 $q_0$, 지표 $\psi \bmod q_0$, 그리고 목표 복소수 $\rho$는 보조 소수 $d$와 완전히 무관하게 고정되어 있다.**
- 반면 방해꾼 $E_{\chi\chi_K}$ ($\chi_K = (\cdot/d)$)는 **우리가 마음대로 고를 수 있는 보조 소수 $d \equiv d_0 \pmod{q_0}$에 따라 시시각각 바뀌며**, 제4장 정리 4.3은 그러한 **모든** 소수 $d \equiv d_0 \pmod{q_0}$에 대하여 단측 상계 $R_{q_0}(y) \le y^{\beta - 1}$을 공급해 준다.

따라서 고정된 목표 점 $\rho$ 하나를 검사할 때는 복소평면 전체에서 방해꾼을 다 지울 필요조차 없다. 목표 점 $\rho$의 허수 높이를 $T := |\mathrm{Im}(\rho)| \ge 0$라 놓고, **유한한 직사각형 $[\beta, 1] \times [-T, T]$ 안에서만** 모든 $\chi \bmod q_0$에 대해 $E_{\chi\chi_K}(s) \neq 0$을 만족하는 '깨끗한 소수 $d$' 하나만 찾아오면 그만이다. 실수축 구간 $(\beta, 1)$은 허수부가 $0 \in [-T, T]$이므로 **자동으로 이 직사각형 한가운데에 포함되기 때문에** (그림 4.1(a)), 직사각형 하나만 청소하면 실수축 부호 함정과 목표점 $\rho$ 상쇄 함정이 동시에 사라진다.

### 2.2 큰 체 영점 밀도 추정(보조정리 2.2(1))과 단측 무영점 판정법(정리 2.3)

과연 유한 직사각형 $[\beta, 1] \times [-T, T]$ 안에서 영점이 단 하나도 없는 깨끗한 소수 $d \equiv d_0 \pmod{q_0}$가 반드시 존재할까? 개별 소수 $d$ 하나에 대해 이를 장담하기는 어렵지만, $D$ 이하의 모든 후보 소수들에 걸쳐 영점 개수를 합산하는 **큰 체 영점 밀도 추정(Large-sieve zero-density estimate)을** 쓰면 비둘기집 원리로 존재성이 손쉽게 보장된다.

**정리 4.2 (이차 비틀림 극점 분리 — 주증명 보조정리 2.2(1))** *(M. Jutila, 1981; D. R. Heath-Brown, 1995 — 상세 증명 스케치는 [`appendix/01` 이차 비틀림 영점 밀도 문서](../../appendix/01_analytic_theorems/quadratic_twist_zero_density.md) 참고)*
양의 정수 $q_0$가 $8 \mid q_0$를 만족하고, 정수 $d_0 \equiv 7 \pmod 8$가 $\gcd(d_0, q_0) = 1$을 만족하며, 실수 $\beta > \frac{1}{2}$와 높이 $T \ge 0$가 주어졌다고 하자. 그러면 합동 조건 $d \equiv d_0 \pmod{q_0}$를 만족하는 어떤 소수 $d$가 존재하여, 법 $q_0$의 모든 디리클레 지표 $\chi$와 영역 $\{\mathrm{Re}(s) \ge \beta,\; |\mathrm{Im}(s)| \le T\}$ 안의 모든 복소수 $s$에 대하여 ($\chi_K = (\cdot/d)$일 때)

$$
E_{\chi\chi_K}(s) \neq 0
$$

이 성립한다.

**핵심 원리 요약 (소수 공급량 vs 영점 총개수 비교).**
상한 $D$를 키워 가며 두 숫자를 비교한다.
1. **후보 소수의 공급량**: $\gcd(d_0, q_0) = 1$이므로 등차수열의 소수 정리에 의해 $d \le D$이면서 $d \equiv d_0 \pmod{q_0}$인 소수의 개수는 $\gg \frac{D}{\log D}$만큼 풍부하게 자라난다.
2. **방해꾼 영점들의 총개수**: 반면 $\beta > \frac{1}{2}$인 유한 직사각형 $[\beta, 1] \times [-T, T]$ 내부에 떨어지는 모든 $E_{\chi\chi_K}$ ($\chi \bmod q_0$, $d \le D$)의 영점 개수를 전부 합쳐 보았자, 이차 지표 큰 체 영점 밀도 추정에 의해 어떤 양수 $\delta > 0$에 대해 기껏해야 **$O(D^{1 - \delta})$개** 이하이다.
3. 거듭제곱 감쇠 $D^{1 - \delta}$는 로그 나눗셈 $\frac{D}{\log D}$보다 훨씬 작으므로, 충분히 큰 $D$에서는 **방해꾼 영점의 총개수보다 후보 소수의 개수가 압도적으로 많아진다.** 비둘기집 원리에 의해 직사각형 $[\beta, 1] \times [-T, T]$ 안에 영점을 단 한 개도 배정받지 않은 깨끗한 소수 $d \equiv d_0 \pmod{q_0}$가 반드시 존재하며, $\mathrm{Re}(s) > 1$ 구간은 이미 고전적 무영점 정리([`03`단원 정리 3.1(1)](./03_zero_free_region_and_tauberian.md))에 의해 영점이 없으므로 반무한 띠 $\{\mathrm{Re}(s) \ge \beta,\; |\mathrm{Im}(s)| \le T\}$ 전체가 깨끗해진다. $\square$

이제 정리 4.1과 정리 4.2의 두 열쇠를 맞물려 돌리면 주증명 제2장의 최종 결론인 **정리 2.3이** 완성된다(그림 4.1(b)).

**정리 4.3 (단측 무영점 판정법 — 주증명 정리 2.3)**
$8 \mid q_0$인 양의 정수 $q_0 \ge 1$, $\gcd(d_0, q_0) = 1$인 정수 $d_0 \equiv 7 \pmod 8$, 그리고 실수 $\beta > \frac{1}{2}$를 고정하자. 만약 합동류에 속하는 **모든 소수 $d \equiv d_0 \pmod{q_0}$에 대하여**, $y \to +\infty$일 때 충분히 큰 모든 실수 $y$에서 단측 상계

$$
R_{q_0}(y) \le y^{\beta - 1}
$$

이 성립한다면, 법 $q_0$의 모든 디리클레 지표 $\psi$와 $\rho \neq 1$, $\mathrm{Re}(\rho) > \beta$를 만족하는 모든 복소수 $\rho \in \mathbb{C}$에 대하여

$$
L(\rho, \psi) \neq 0
$$

이다.

**증명.**
법 $q_0$의 지표 $\psi$와 $\rho \neq 1$, $\mathrm{Re}(\rho) > \beta$인 복소수 $\rho$를 임의로 고정하자.
1. **깨끗한 보조 소수 $d$ 선택과 합동 조건 확인**: $T := |\mathrm{Im}(\rho)| \ge 0$으로 놓고 정리 4.2(보조정리 2.2(1))를 적용하여, 영역 $\{\mathrm{Re}(s) \ge \beta,\; |\mathrm{Im}(s)| \le |\mathrm{Im}(\rho)|\}$ 위에서 모든 $\chi \bmod q_0$에 대해 $E_{\chi\chi_K}(s) \neq 0$, 즉 **$\mathrm{ord}_s E_{\chi\chi_K} = 0$인** 소수 $d \equiv d_0 \pmod{q_0}$를 하나 택한다.
   여기서 $8 \mid q_0$이므로 $d \equiv d_0 \equiv 7 \pmod 8$이고, $\gcd(d, q_0) = \gcd(d_0, q_0) = 1$이므로 주증명 정리 2.1의 가정이 모두 충족된다.
2. **띠 영역 내부의 유수 단순화**: 음이 아닌 정수 합을 $n(s) := \sum_{\chi \bmod q_0} \mathrm{ord}_s E_\chi \in \mathbb{N}$이라 놓자. 정리 2.1(3)([`01_complex_analysis/02`단원 3절](../01_complex_analysis/02_residues_and_log_derivative.md))에 의해 $v \mapsto R_{q_0}(e^v)$의 이동 라플라스 변환 $g(s)$는 $\mathrm{Re}(s) > 0$에서 기껏해야 단순극점만 가지며, 방금 청소한 영역 $\{\mathrm{Re}(s) > \beta,\; |\mathrm{Im}(s)| \le |\mathrm{Im}(\rho)|\}$ 안의 모든 점 $s \neq 1$에서 방해꾼 항이 사라져 유수가 다음과 같이 정화된다.
   $$
   r(s) = \frac{n(s)}{\varphi(q_0)\,s(1 - s)}
   $$
3. **실수축 전체($x > \beta$)에서의 유수 부호 $\mathrm{Re}\,r(x) \ge 0$ 검증**: 임의의 실수 $x > \beta$는 허수부가 $|\mathrm{Im}(x)| = 0 \le |\mathrm{Im}(\rho)|$이므로 모두 위 청소된 영역 안에 들어 있다. 세 구간으로 나누어 확인하자.
   - **$\beta < x < 1$인 경우**: $x > \beta > \frac{1}{2} > 0$이고 $1 - x > 0$이므로 분모 $\varphi(q_0)x(1 - x) > 0$이다. 분자 $n(x) \ge 0$은 음이 아닌 정수이므로 **$r(x) \ge 0$이다.**
   - **$x = 1$인 경우**: 정리 2.1(3)([`01_complex_analysis/01`단원 4절](../01_complex_analysis/01_holomorphic_and_meromorphic.md))에 의해 $s = 1$은 제거가능 특이점이므로 **$r(1) = 0 \ge 0$이다.**
   - **$x > 1$인 경우**: 경계 무영점 정리([`03`단원 정리 3.1(1)](./03_zero_free_region_and_tauberian.md))에 의해 모든 $E_\chi(x) \neq 0$, 즉 $n(x) = 0$이므로 **$r(x) = 0 \ge 0$이다.**
4. **단측 란다우 보조정리 호출과 무영점 확정**: 택한 소수 $d$는 $d \equiv d_0 \pmod{q_0}$를 만족하므로, 정리의 가정에 의해 충분히 큰 모든 $v$에서 $R_{q_0}(e^v) \le (e^v)^{\beta - 1} = e^{(\beta - 1)v}$이다($\beta > \frac{1}{2} > 0$). 정리 4.1(보조정리 2.2(2))의 모든 가정이 확인되었으므로, 목표 점 $\rho$ ($\mathrm{Re}(\rho) > \beta$, $|\mathrm{Im}(\rho)| = T$)에서 반드시
   $$
   r(\rho) = 0
   $$
   이다. $\mathrm{Re}(\rho) > \beta > 0 \implies \rho \neq 0$이고 가정에서 $\rho \neq 1$이므로 분모 $\varphi(q_0)\rho(1 - \rho) \neq 0$을 양변에 곱해 지우면 $n(\rho) = \sum_{\chi \bmod q_0} \mathrm{ord}_\rho E_\chi = 0$을 얻는다. 음이 아닌 정수들의 합이 $0$이므로([`01_complex_analysis/02`단원 1.1절](../01_complex_analysis/02_residues_and_log_derivative.md)) 개별 항도 $\mathrm{ord}_\rho E_\psi = 0$, 즉 $E_\psi(\rho) \neq 0$이다. 마지막으로 $\psi \neq 1$이면 $L(\rho, \psi) = E_\psi(\rho) \neq 0$이고, $\psi = 1$이어도 $\rho - 1 \neq 0$과 $E_1(\rho) = (\rho - 1)L(\rho, 1) \neq 0$으로부터 즉시 **$L(\rho, \psi) \neq 0$이** 도출된다. $\square$

![이차 비틀림 극점 분리와 단측 무영점 판정법의 2중 부호 잠금 구조](../../img/02_analytic_number_theory/04_quadratic_twist_and_landau_lock.png)

> **그림 4.1**: (a) 검사할 목표 점 $\rho$가 주어질 때마다 $T := |\mathrm{Im}(\rho)|$ 높이의 직사각형 $[\beta, 1] \times [-T, T]$ 안에서 이차 비틀림 영점들이 완전히 비어 있는 깨끗한 소수 $d \equiv d_0 \pmod{q_0}$를 선택한다. 실수축 구간 $(\beta, 1)$이 자동으로 이 직사각형 안에 들어오므로 유수 공식이 단순화된다. (b) 만약 수렴횡좌표 $\sigma_c > \beta$라면 실수 점 $s = \sigma_c$에 극점이 있어야 하는데, 위쪽 단측 상계에서 온 $r(\sigma_c) \le 0$ 잠금과 깨끗한 소수 선택에서 온 $r(\sigma_c) \ge 0$ 잠금이 정면충돌해 $r(\sigma_c) = 0$(제거가능 특이점) 모순을 일으키므로, 복소 반평면 $\mathrm{Re}(s) > \beta$ 전체에서 극점이 소멸한다.

---

## 3. 🎯 중간 기착지 1 도달: 주증명 제1장 · 제2장 완독 안내

축하한다. 이로써 [`00_bridge/`](../00_bridge/README.md), [`01_complex_analysis/`](../01_complex_analysis/README.md), 그리고 본 파트 [`02_analytic_number_theory/`](./README.md)에 걸친 **1단계 기초(해석적 환원 트랙)** 가 모두 완성되었다. 이제 독자는 주증명 [`main_proof/`](../../main_proof/README.md)의 **[제1장](../../main_proof/01_introduction_and_main_results.md)과 [제2장](../../main_proof/02_analytic_reduction.md) 전체를 단 한 줄의 막힘도 없이 처음부터 끝까지 완독할 준비가 끝났다.**

주증명 제1~2장의 각 정리·명제·보조정리가 지금까지 배운 어느 단원과 대응하는지 한눈에 점검해 보자.

| 주증명 항목 (`GRH_Proof_EN.tex` 1~2장) | 핵심 수학적 역할 | 직결되는 교과서 단원 |
| :--- | :--- | :--- |
| **[정리 1.1 · 정리 1.2 · 명제 1.3](../../main_proof/01_introduction_and_main_results.md)** | 함수방정식 대칭으로 GRH와 RH를 우반평면 무영점성($\mathrm{Re}(s) > \frac{1}{2}$)으로 환원 | [`01_complex_analysis/03`](../01_complex_analysis/03_gamma_and_laplace_mellin.md), [`02_analytic_number_theory/01`](./01_zeta_and_dirichlet_l_functions.md) |
| **[정리 2.1 (1)~(3)](../../main_proof/02_analytic_reduction.md)** | $R_q(e^v)$의 이동 라플라스 변환 $\frac{G_q(s)/s - c_q}{s - 1}$, $G_q(1) = c_q$, 단순극점 유수 공식 도출 | [`01_complex_analysis/01~03`](../01_complex_analysis/README.md), [`02_analytic_number_theory/01~02`](./02_von_mangoldt_and_abel_summation.md) |
| **[보조정리 2.2 (1)~(2) · 정리 2.3](../../main_proof/02_analytic_reduction.md)** | 이차 비틀림 극점 분리 + 단측 란다우 보조정리 $\implies$ **단측 무영점 판정법** ($R_{q_0}(y) \le y^{\beta-1} \implies L(\rho, \psi) \neq 0$) | **본 단원 (`04_landau_lemma_and_quadratic_twists.md`)** |
| **[명제 2.4 (1)~(2) · 정리 2.5](../../main_proof/02_analytic_reduction.md)** | 립시츠 완만 변화 + 무영점 영역 로그 도함수 경계 + 타우버 정리 $\implies$ 임의 다중로그 감쇠 $|R_q(y)| \le (\log y)^{-B}$ | [`02_analytic_number_theory/02`](./02_von_mangoldt_and_abel_summation.md), [`03`](./03_zero_free_region_and_tauberian.md) |

제1장과 제2장을 음미하고 나면 우리의 남은 질문은 오직 단 하나로 압축된다:

> *"어떻게 모든 적합한 소수 $d$에 대하여 저 단측 소수 나머지 상계 $R_{q_0}(y) \le y^{-1/2 + \varepsilon}$을 실제로 만들어 낼 것인가?"*

다음 파트인 [`03_algebraic_number_theory/`](../03_algebraic_number_theory/README.md)부터 시작되는 **2단계 기초 트랙에서는** 무대를 복소해석학에서 원분 CM 수체 $E = K(\zeta_{q_1})$, $p$-진 절댓값과 유리수 곱 공식($\log|q| + \sum_p \log|q|_p = 0$), 그리고 유니타리 보형 형식 위의 비틀린 격자로 옮겨, 바로 그 단측 부등식이 탄생하는 대수적 심장부로 진입한다.
