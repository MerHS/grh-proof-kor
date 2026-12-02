# 02. 영점의 위수, 로그 도함수, 그리고 유수(Residue)

> **상위 목차**: [`textbook/01_complex_analysis/`](./README.md) | **이전 단원**: [`01_holomorphic_and_meromorphic.md`](./01_holomorphic_and_meromorphic.md) | **다음 단원**: [`03_gamma_and_laplace_mellin.md`](./03_gamma_and_laplace_mellin.md)

## 단원 개요

복소평면이라는 넓은 바다에서 함수값 $f(z)$가 조용히 $0$으로 내려앉는 지점(영점)을 직접 찾아내거나 없음을 증명하는 일은 쉽지 않다. 더구나 일차 영점 $(z - \rho)$와 삼중 영점 $(z - \rho)^3$은 그 점에서 함수값을 대입해 보았자 똑같이 $0$이 나올 뿐, 몇 겹으로 겹쳐 있는지도 한눈에 구별되지 않는다.

그런데 함수 $f(z)$에 미분과 나눗셈을 결합한 **로그 도함수(Logarithmic derivative)** $\frac{f'(z)}{f(z)}$를 씌우면 풍경이 극적으로 뒤바뀐다. 바닥에 납작하게 숨어 있던 모든 영점이 하늘로 치솟는 **단순극점(Simple pole)으로** 변신하고, 그 화산 기둥의 세기를 나타내는 **유수(Residue)가** 정확히 영점의 중복 개수인 자연수 $1, 2, 3, \dots$을 이름표처럼 달고 나타나기 때문이다. 게다가 복잡한 곱셈 인자들이 독립적인 덧셈 항으로 깔끔하게 쪼개진다. 본 단원에서는 주증명 제2장의 영점 판독기 역할을 하는 영점 위수 $\mathrm{ord}_\rho f$, 로그 도함수, 그리고 극한 유수 공식을 완전히 자기 것으로 만든다.

---

## 1. 영점의 위수($\mathrm{ord}_\rho f$)와 국소 인수분해

### 1.1 다항식의 중근에서 정칙함수의 영점 위수로

고등학교 수학에서 다항식 $P(z) = (z - 2)^3(z + 1)$의 근을 분석할 때를 떠올려 보자.
- $z = 2$에서는 인수 $(z - 2)$가 세 번 곱해져 있으므로 **삼중근(중복도 $3$)이다.**
- $z = -1$에서는 인수 $(z + 1)$이 한 번 곱해져 있으므로 **단근(중복도 $1$)이다.**
- $z = 5$에서는 $P(5) = 27 \cdot 6 = 162 \neq 0$이므로 근이 아니며, 인수 $(z - 5)$가 **영($0$)번** 곱해져 있다고 볼 수 있다.

이제 [`01`단원](./01_holomorphic_and_meromorphic.md)에서 배운 일반 정칙함수로 이 개념을 그대로 넓혀 보자. 연결된 열린집합 $D \subseteq \mathbb{C}$ 위에서 정의된 정칙함수 $f : D \to \mathbb{C}$가 항등적으로 $0$인 상수함수가 아니라고 하자($f \not\equiv 0$). 임의의 점 $\rho \in D$ 주변에서 $f(z)$를 테일러 급수([`01`단원 정리 1.1](./01_holomorphic_and_meromorphic.md))로 전개하면

$$
f(z) = \sum_{n=0}^{\infty} a_n (z - \rho)^n, \qquad a_n = \frac{f^{(n)}(\rho)}{n!}
$$

이다. 만약 모든 계수 $a_0, a_1, a_2, \dots$가 전부 $0$이라면, $\rho$ 중심의 열린 원판에서 $f \equiv 0$이 되고 항등 정리([`01`단원 정리 1.2](./01_holomorphic_and_meromorphic.md))에 의해 영역 $D$ 전체에서 $f \equiv 0$이 되어 가정에 모순된다. 따라서 **$0$이 아닌 계수 $a_n \neq 0$가 적어도 하나는 반드시 존재한다.**

이때 처음으로 $0$이 아닌 계수가 등장하는 가장 작은 번호 $m \in \mathbb{N} := \{0, 1, 2, \dots\}$을 점 $\rho$에서 함수 $f$의 **영점의 위수(Order of vanishing)** 또는 **중복도(Multiplicity)라** 부르고 기호로 다음과 같이 표기한다.

$$
\mathrm{ord}_\rho f := \min\big\{n \in \{0, 1, 2, \dots\} : a_n \neq 0\big\}
$$

테일러 계수 $a_0 = f(\rho)$, $a_1 = f'(\rho)$이므로 이 정의는 다음과 같은 아주 명쾌한 동치 관계를 뜻한다.

- **영점이 아닌 점($\mathrm{ord}_\rho f = 0$)**: 첫째항 $a_0 = f(\rho) \neq 0$일 때이며, 이고 오직 이때만 $\mathrm{ord}_\rho f = 0$이다.
  $$
  \mathrm{ord}_\rho f = 0 \iff f(\rho) \neq 0
  $$
- **단순영점($\mathrm{ord}_\rho f = 1$)**: $f(\rho) = 0$이지만 일계도함수 $f'(\rho) \neq 0$일 때이다.
- **$m$중 영점($\mathrm{ord}_\rho f = m \ge 1$)**: $f(\rho) = f'(\rho) = \cdots = f^{(m-1)}(\rho) = 0$이고 $f^{(m)}(\rho) \neq 0$일 때이다.

> **주증명 독해 핵심 포인트 (음이 아닌 정수의 합이 $0$일 조건)**: 모든 점 $\rho \in \mathbb{C}$와 항등적으로 $0$이 아닌 전해석함수 $E_\chi$에 대하여 $\mathrm{ord}_\rho E_\chi$는 항상 **$0$ 이상의 정수($0, 1, 2, \dots$)이다.** 음수가 절대 나올 수 없으므로, 여러 함수들의 영점 위수를 모두 더한 값
> $$
> n(\rho) := \sum_{\chi \bmod q_0} \mathrm{ord}_\rho E_\chi
> $$
> 가 $n(\rho) = 0$이라는 결론이 나오는 순간, 양수와 음수가 서로 상쇄되었을 가능성을 걱정할 필요 없이 **합에 참여한 모든 개별 항이 일제히 $\mathrm{ord}_\rho E_\chi = 0$, 즉 $E_\chi(\rho) \neq 0$임을** 단번에 얻는다(주증명 정리 2.3 증명의 마지막 결정타). 반대로 두 위수의 **차이** $\mathrm{ord}_\rho E_\psi - \mathrm{ord}_\rho E_{\psi\chi_K}$에서는 두 값이 같아 $0$으로 상쇄될 위험이 있기 때문에, 제2장 보조정리 2.2(1)에서 빼는 쪽인 $\mathrm{ord}_\rho E_{\psi\chi_K} = 0$을 먼저 청소해 주는 작업이 필수적으로 들어가는 것이다.

### 1.2 국소 인수분해 보조정리와 영점의 고립성

다항식에서 $m$중근 $\rho$를 가지면 $(z - \rho)^m$을 인수로 묶어 낼 수 있듯이, 정칙함수에서도 완전히 똑같은 인수분해가 성립한다.

**정리 2.1 (정칙함수의 국소 인수분해와 영점 고립성)**
연결된 열린집합 $D \subseteq \mathbb{C}$ 위의 정칙함수 $f \not\equiv 0$와 점 $\rho \in D$에 대하여 $m := \mathrm{ord}_\rho f \ge 0$라 하자.
1. **국소 인수분해**: $D(\rho, R) \subseteq D$인 열린 원판 위에서 **$h(\rho) \neq 0$을 만족하는 정칙함수** $h : D(\rho, R) \to \mathbb{C}$가 유일하게 존재하여 다음이 성립한다.
   $$
   f(z) = (z - \rho)^m h(z) \qquad (\forall z \in D(\rho, R))
   $$
2. **영점의 고립성(Isolation of zeros)**: 점 $\rho$ 주위에 충분히 작은 반지름 $r_0 \in (0, R]$가 존재하여, 구멍 뚫린 원판 $0 < |z - \rho| < r_0$ 안의 모든 점 $z$에서는 $f(z) \neq 0$이다(즉, $0$이 아닌 정칙함수의 영점들은 서로 다닥다닥 붙어 있을 수 없고 섬처럼 하나씩 떨어져 있다).
3. **곱의 위수 덧셈 법칙**: $D$ 위의 두 정칙함수 $f_1, f_2 \not\equiv 0$에 대하여 $\mathrm{ord}_\rho(f_1 f_2) = \mathrm{ord}_\rho f_1 + \mathrm{ord}_\rho f_2$이다.

**증명.**
(1) $\mathrm{ord}_\rho f = m$의 정의에 의해 $n < m$일 때 테일러 계수 $a_n = 0$이고 $a_m \neq 0$이다. 따라서 $z \in D(\rho, R)$에서 테일러 급수의 앞쪽 $0$인 항들을 지우고 공통인수 $(z - \rho)^m$을 묶어 내면($n = m + k$로 번호 이동)

$$
f(z) = \sum_{n=m}^{\infty} a_n (z - \rho)^n = (z - \rho)^m \sum_{k=0}^{\infty} a_{m+k} (z - \rho)^k
$$

이다. 우변의 멱급수 $h(z) := \sum_{k=0}^\infty a_{m+k}(z - \rho)^k$는 원래 급수와 똑같이 $D(\rho, R)$ 전체에서 수렴하므로 [`01`단원 정리 1.1(3)](./01_holomorphic_and_meromorphic.md)에 의해 정칙함수이며, $z = \rho$를 대입하면 상수항만 남아 $h(\rho) = a_m \neq 0$이다($z \neq \rho$에서 $h(z) = f(z)/(z - \rho)^m$으로 정해지므로 연속성에 의해 유일하다).
(2) $h$는 $\rho$에서 미분가능하므로 연속이다. $h(\rho) = a_m \neq 0$이므로, $\rho$에 충분히 가까운 반지름 $r_0 \in (0, R]$ 안의 모든 $z \in D(\rho, r_0)$에서는 $h(z)$가 $a_m$으로부터 거리 $\frac{|a_m|}{2}$ 이내에 머물러 $|h(z)| > \frac{|a_m|}{2} > 0$, 즉 $h(z) \neq 0$이다. 한편 $0 < |z - \rho| < r_0$이면 $z - \rho \neq 0$이므로 $(z - \rho)^m \neq 0$이다. 두 $0$ 아닌 복소수의 곱은 $0$이 아니므로 $f(z) = (z - \rho)^m h(z) \neq 0$이다.
(3) $f_1(z) = (z - \rho)^{m_1} h_1(z)$ ($h_1(\rho) \neq 0$), $f_2(z) = (z - \rho)^{m_2} h_2(z)$ ($h_2(\rho) \neq 0$)로 인수분해하면 $(f_1 f_2)(z) = (z - \rho)^{m_1 + m_2} h_1(z)h_2(z)$이고 $(h_1 h_2)(\rho) = h_1(\rho)h_2(\rho) \neq 0$이므로 위수는 정확히 $m_1 + m_2$이다. $\square$

---

## 2. 로그 도함수 $f'/f$ 의 마법과 유수(Residue) 계산

### 2.1 곱셈을 덧셈으로 풀어내는 로그 도함수

고등학교 미적분에서 여러 인수가 복잡하게 곱해진 함수를 미분할 때 양변에 자연로그를 취해 $\big(\log f(x)\big)' = \frac{f'(x)}{f(x)}$로 계산하던 '로그미분법'을 기억할 것이다. 복소평면에서는 복소로그함수의 각도($2\pi i$ 주기)를 일일이 정의할 필요도 없이, 그냥 도함수 $f'(z)$를 원래 함수 $f(z)$로 나눈 유리형 함수 자체를 $f$의 **로그 도함수(Logarithmic derivative)라** 정의한다.

$$
(\text{로그 도함수}) := \frac{f'(z)}{f(z)}
$$

고등학교 곱의 미분법 $(f_1 f_2)' = f_1' f_2 + f_1 f_2'$와 몫의 미분법을 양변 $f_1 f_2$로 나누기만 하면 로그함수가 곱셈을 덧셈으로 바꾸던 성질이 한 치의 오차도 없이 재현된다.

$$
\frac{(f_1 f_2)'}{f_1 f_2} = \frac{f_1' f_2 + f_1 f_2'}{f_1 f_2} = \frac{f_1'}{f_1} + \frac{f_2'}{f_2}, \qquad \frac{(f_1 / f_2)'}{f_1 / f_2} = \frac{f_1'}{f_1} - \frac{f_2'}{f_2}
$$

특히 일차 인수의 거듭제곱 $f(z) = (z - \rho)^m$에 적용하면

$$
\frac{\big((z - \rho)^m\big)'}{(z - \rho)^m} = \frac{m(z - \rho)^{m-1}}{(z - \rho)^m} = \frac{m}{z - \rho}
$$

가 되어, 차수 $m$이 분자 위로 똑 떨어지면서 위수 $m$인 영점이 **위수 $1$인 단순극점** $\frac{m}{z - \rho}$으로 탈바꿈한다.

이 단순한 대수 법칙이 해석적 정수론에서 두 가지 마법을 동시에 일으킨다.
1. **소수들의 곱을 소수들의 합으로 변환**: $\mathrm{Re}(s) > 1$에서 오일러 곱 $L(s, \chi) = \prod_p (1 - \chi(p)p^{-s})^{-1}$에 $-\frac{L'}{L}$을 취하면 무한 곱이 모든 소수 $p$에 대한 깔끔한 급수 합으로 풀린다([`02_analytic_number_theory/02`단원](../02_analytic_number_theory/02_von_mangoldt_and_abel_summation.md)에서 상세 유도).
2. **주지표의 $s = 1$ 극점 분리 공식**: 주증명 제2.1절에서는 디리클레 $L$-함수의 유일한 극점($\chi = 1$일 때 $s = 1$에서의 단순극점)을 지우기 위해 전해석함수 $E_\chi(s)$를
   $$
   E_\chi(s) := \begin{cases} (s - 1)L(s, \chi), & \chi = 1 \text{ (주지표)}, \\ L(s, \chi), & \chi \neq 1 \text{ (비주지표)} \end{cases}
   $$
   로 정의한다. $\chi = 1$일 때 등식 $E_1(s) = (s - 1)L(s, 1)$에 방금 본 곱의 로그 도함수 공식을 적용해 보자.
   $$
   \frac{E_1'(s)}{E_1(s)} = \frac{(s - 1)'}{s - 1} + \frac{L'(s, 1)}{L(s, 1)} = \frac{1}{s - 1} + \frac{L'(s, 1)}{L(s, 1)}
   $$
   이항하여 $\chi \neq 1$인 경우($E_\chi = L(\cdot, \chi)$)와 한 줄로 합쳐 쓰면($\mathbf{1}_{\chi = 1}$은 $\chi = 1$일 때 $1$, 아니면 $0$):
   $$
   -\frac{L'(s, \chi)}{L(s, \chi)} = \frac{\mathbf{1}_{\chi = 1}}{s - 1} - \frac{E_\chi'(s)}{E_\chi(s)}
   $$
   이것이 바로 주증명 정리 2.1(1) 증명의 핵심 변환식이다.

### 2.2 단순극점에서의 유수(Residue)와 극한 공식

복소해석학 일반 교재에서는 고립 특이점 $\rho$ 주위를 작은 원으로 한 바퀴 적분했을 때 $\frac{1}{2\pi i}\oint_\gamma g(z)\,dz$로 남는 값(다른 모든 거듭제곱 $(z - \rho)^n$, $n \neq -1$은 한 바퀴 적분하면 $0$으로 사라지고 오직 $\frac{r}{z - \rho}$ 항만 $r$로 살아남기 때문에 '남은 찌꺼기'라는 뜻의 **유수, Residue** 라 부른다)으로 유수를 정의한다.

그런데 본 증명([`GRH_Proof_EN.tex`](../../GRH_Proof_EN.tex) 및 Lean 4 형식 검증본)이 택한 영리한 설계에 주목하자. 제2장에서 우리가 다루는 함수 $G_q(s)$와 $g(s)$는 우반평면에서 **기껏해야 단순극점($k = 1$)만을** 갖는다. [`01`단원 정리 1.3](./01_holomorphic_and_meromorphic.md)에서 확인했듯이 기껏해야 단순극점만 갖는 함수 $g(z) = \frac{r}{z - \rho} + h_0(z)$ ($h_0$는 $\rho$에서 정칙)에서는 복소 경로 적분을 전혀 동원하지 않고도 $(z - \rho)$를 곱해 극한만 취하면 상수 $r$가 즉시 튀어나온다.

$$
r(\rho) = \mathrm{Res}_{z = \rho}\,g(z) := \lim_{\substack{z \to \rho \\ z \neq \rho}} (z - \rho)g(z)
$$

실제로 $g(z) = \frac{r}{z - \rho} + h_0(z)$의 양변에 $(z - \rho)$를 곱하면 $(z - \rho)g(z) = r + (z - \rho)h_0(z)$이고, $h_0$는 $\rho$에서 연속(유한값 $h_0(\rho)$)이므로 $z \to \rho$일 때 $(z - \rho)h_0(z) \to 0 \cdot h_0(\rho) = 0$이 되어 극한값은 정확히 $r$가 된다. 극한의 기본 성질로부터 다음 두 계산 규칙도 자명하게 성립한다.

1. **선형성**: 유한 개의 함수 $g_1, \dots, g_N$과 상수 $c_1, \dots, c_N \in \mathbb{C}$에 대하여
   $$
   \lim_{\substack{z \to \rho \\ z \neq \rho}} (z - \rho)\sum_{j=1}^{N} c_j g_j(z) = \sum_{j=1}^{N} c_j \left(\lim_{\substack{z \to \rho \\ z \neq \rho}} (z - \rho)g_j(z)\right)
   $$
2. **정칙 인자 곱셈 법칙**: $\psi(z)$가 점 $\rho$에서 정칙(따라서 연속)인 함수이면
   $$
   \lim_{\substack{z \to \rho \\ z \neq \rho}} (z - \rho)\big(\psi(z)g(z)\big) = \psi(\rho) \cdot \lim_{\substack{z \to \rho \\ z \neq \rho}} (z - \rho)g(z)
   $$

### 2.3 로그 도함수의 극점·유수 정리

이제 정리 2.1의 국소 인수분해와 2.1~2.2절의 계산 규칙을 결합하면, 전해석함수의 영점 위수를 극한 하나로 읽어 내는 핵심 정리가 완성된다.

**정리 2.2 (로그 도함수의 단순극점과 영점 위수 공식)**
항등적으로 $0$이 아닌 전해석함수 $E : \mathbb{C} \to \mathbb{C}$ (또는 연결 열린집합 $D$ 위의 정칙함수 $E \not\equiv 0$)에 대하여, 로그 도함수 $\frac{E'(z)}{E(z)}$는 기껏해야 단순극점만을 갖는 유리형 함수이며, **모든 복소수 $\rho \in \mathbb{C}$에 대하여** 다음 등식이 성립한다.

$$
\lim_{\substack{z \to \rho \\ z \neq \rho}} (z - \rho)\frac{E'(z)}{E(z)} = \mathrm{ord}_\rho E
$$

특히 $E(\rho) \neq 0$이면 $\frac{E'}{E}$는 $\rho$에서 정칙이어서 극한값이 $0$이고, $E(\rho) = 0$이면 $\frac{E'}{E}$는 $\rho$에서 유수가 자연수 $\mathrm{ord}_\rho E \ge 1$인 단순극점을 갖는다.

**증명.**
임의의 점 $\rho \in \mathbb{C}$를 고정하고 $m := \mathrm{ord}_\rho E \in \{0, 1, 2, \dots\}$이라 놓자. 정리 2.1(1)에 의해 $\rho$ 중심의 열린 원판 위에서 $h(\rho) \neq 0$인 정칙함수 $h(z)$가 존재하여

$$
E(z) = (z - \rho)^m h(z)
$$

로 인수분해된다. 구멍 뚫린 작은 원판 $0 < |z - \rho| < r_0$ 위에서 $E(z) \neq 0$ (정리 2.1(2))이고 $h(z) \neq 0$이므로, 양변에 2.1절의 곱의 로그 도함수 공식을 적용하면

$$
\frac{E'(z)}{E(z)} = \frac{m}{z - \rho} + \frac{h'(z)}{h(z)}
$$

이다($m = 0$일 때도 첫째항이 $0$으로 똑같이 성립한다). 여기서 분모 $h(z)$는 중심점 $z = \rho$에서도 $h(\rho) \neq 0$이므로, 몫의 미분법에 의해 $\frac{h'(z)}{h(z)}$는 점 $\rho$를 포함한 근방 전체에서 미분가능한 **정칙함수(따라서 $\rho$에서 연속함수)이다.** 이제 양변에 $(z - \rho)$를 곱하고 $z \to \rho$ ($z \neq \rho$) 극한을 취하면

$$
\lim_{\substack{z \to \rho \\ z \neq \rho}} (z - \rho)\frac{E'(z)}{E(z)} = \lim_{\substack{z \to \rho \\ z \neq \rho}} \left(m + (z - \rho)\frac{h'(z)}{h(z)}\right) = m + 0 \cdot \frac{h'(\rho)}{h(\rho)} = m = \mathrm{ord}_\rho E
$$

를 얻는다. 또한 [`01`단원 정리 1.3](./01_holomorphic_and_meromorphic.md)에 의해 유한 극한 $m$이 존재하므로 $\frac{E'}{E}$는 기껏해야 단순극점만 갖는다. $\square$

![영점의 위수와 로그 도함수의 단순극점 유수 변환](../../img/01_complex_analysis/02_log_derivative_residues.png)

> **그림 2.1**: 다항식 $E(z) = (z + 1)(z - 1.5)^3$을 통해 본 로그 도함수 변환의 직관. (a) 원래 함수 크기 $|E(x)|$에서는 단순영점 $x = -1$ ($m = 1$)과 삼중영점 $x = 1.5$ ($m = 3$)가 모두 바닥 높이 $0$에 닿아 있다. (b) 로그 도함수 $\frac{E'(z)}{E(z)}$를 취하면 두 영점이 단순극점으로 치솟고, $(z - \rho)\frac{E'(z)}{E(z)}$ 극한을 취하는 순간 각 점의 영점 위수 $m = 1$, $m = 3$, 그리고 무영점 지점($x = 0$)의 $m = 0$이 정수 눈금처럼 정확히 판독된다.

---

## 3. 실전 연습: 주증명 정리 2.1(3)의 유수 공식 직접 유도하기

지금까지 배운 정리 2.2와 유수의 선형성·정칙 인자 곱셈 법칙만으로 주증명 제2.1절 정리 2.1(3)에 등장하는 핵심 유수 공식을 처음부터 끝까지 우리의 손으로 직접 유도해 보자. 특히 **중간에 부호가 한 번 뒤집히는 대목이** 제2장 전체의 성패를 가르므로 눈여겨보자.

주증명 제2.1절에서 평균 로그 도함수 $G_q(z)$와 이동 라플라스 변환 함수 $g(z)$는 다음과 같이 정의된다($c_q \in \mathbb{R}$는 상수):

$$
G_q(z) := \frac{1}{\varphi(q)}\left[\sum_{\psi \bmod q}\left(\frac{E_{\psi\chi_K}'}{E_{\psi\chi_K}}(z) - \frac{E_\psi'}{E_\psi}(z)\right) - 1\right], \qquad g(z) := \frac{G_q(z)/z - c_q}{z - 1}
$$

이제 $\mathrm{Re}(\rho) > 0$이고 $\rho \neq 1$인 임의의 복소수 $\rho$에서 $g(z)$의 유수 $\lim_{z \to \rho,\, z \neq \rho}(z - \rho)g(z)$를 구해 보자.

- **1단계 ($G_q(z)$의 유수 계산)**:
  각 $E_\psi$와 $E_{\psi\chi_K}$는 항등적으로 $0$이 아닌 전해석함수이다. $G_q(z)$에 $(z - \rho)$를 곱해 $z \to \rho$ 극한을 취하면, 상수항 $-1$에 곱해진 $-(z - \rho)$는 $0$으로 사라지고 각 로그 도함수 항은 정리 2.2에 의해 정확히 영점 위수로 수렴한다.
  $$
  \lim_{\substack{z \to \rho \\ z \neq \rho}} (z - \rho)G_q(z) = \frac{1}{\varphi(q)}\sum_{\psi \bmod q}\big(\mathrm{ord}_\rho E_{\psi\chi_K} - \mathrm{ord}_\rho E_\psi\big)
  $$
  여기까지는 $\mathrm{ord}_\rho E_{\psi\chi_K}$가 앞(양수)에, 우리가 찾고 싶은 $\mathrm{ord}_\rho E_\psi$가 뒤(음수)에 놓여 있다.

- **2단계 ($g(z)$의 유수 계산과 $1 - \rho$ 부호 반전)**:
  가정에서 $\mathrm{Re}(\rho) > 0$이므로 $\rho \neq 0$이고, $\rho \neq 1$이므로 분모 $\rho - 1 \neq 0$이다. 따라서 함수 $\frac{1}{z}$과 $\frac{1}{z - 1}$은 둘 다 점 $z = \rho$에서 정칙이며 연속이다. $(z - \rho)g(z)$를 풀어서 극한을 취하면($(z - \rho)c_q \to 0$이므로):
  $$
  \begin{aligned}
  \lim_{\substack{z \to \rho \\ z \neq \rho}} (z - \rho)g(z) &= \lim_{\substack{z \to \rho \\ z \neq \rho}} \frac{\frac{(z - \rho)G_q(z)}{z} - (z - \rho)c_q}{z - 1} \\
  &= \frac{\frac{1}{\rho}\cdot \frac{1}{\varphi(q)}\sum_{\psi \bmod q}\big(\mathrm{ord}_\rho E_{\psi\chi_K} - \mathrm{ord}_\rho E_\psi\big) - 0}{\rho - 1}
  \end{aligned}
  $$
  이다. 여기서 분모의 $\rho - 1$을 **$-(1 - \rho)$로 바꾸어 마이너스 부호를 분자에 올려 주면**, 분자의 두 영점 위수 순서가 깨끗하게 뒤집힌다.
  $$
  \lim_{\substack{z \to \rho \\ z \neq \rho}} (z - \rho)g(z) = \frac{\sum_{\psi \bmod q}\big(\mathrm{ord}_\rho E_\psi - \mathrm{ord}_\rho E_{\psi\chi_K}\big)}{\varphi(q)\,\rho(1 - \rho)}
  $$

왜 분모를 $\rho(\rho - 1)$로 두지 않고 굳이 $\rho(1 - \rho)$로 정리했을까? 우리가 감시해야 하는 임계띠 오른쪽 실수 구간 $\frac{1}{2} < \beta < x < 1$ 위의 실수 $x$를 대입해 보라. $x > 0$이고 $1 - x > 0$이므로 **분모 $\varphi(q)\,x(1 - x)$가 엄격한 양수($> 0$)가 된다.** 덕분에 방해꾼 $\mathrm{ord}_x E_{\psi\chi_K} = 0$만 치워 내면 분자 $\sum_{\psi} \mathrm{ord}_x E_\psi \ge 0$과 양수 분모가 만나 **실수축 유수 $r(x) \ge 0$이라는 단측 부호 조건이** 저절로 완성되는 것이다.

---

## 4. 이 단원을 마치면 바로 읽을 수 있는 주증명(`main_proof/`) 대목

1. **[제2장 2.1절 정리 2.1(1) 및 2.1(3) 증명 전체](../../main_proof/02_analytic_reduction.md)**:
   - 2.1절에서 유도한 $-\frac{L'}{L}(s, \chi) = \frac{\mathbf{1}_{\chi=1}}{s - 1} - \frac{E_\chi'}{E_\chi}(s)$ 공식과 3절에서 직접 계산한 $g(z)$의 유수 공식이 원문의 한 글자도 빠짐없이 그대로 등장한다.
2. **[제2장 2.2절 정리 2.3 (단측 무영점 판정법) 증명](../../main_proof/02_analytic_reduction.md)**:
   - 이차 비틀림 극점 분리(보조정리 2.2(1))로 관심 직사각형 안에서 $\mathrm{ord}_s E_{\chi\chi_K} = 0$을 만든 뒤 $n(s) := \sum_{\chi \bmod q_0} \mathrm{ord}_s E_\chi \in \mathbb{N}$으로 놓으면 유수가 $r(s) = \frac{n(s)}{\varphi(q_0)\,s(1 - s)}$로 단순화된다.
   - 실수 $x > \beta$에서 $\beta < x < 1$이면 $x(1 - x) > 0, n(x) \ge 0 \implies r(x) \ge 0$이고, $x \ge 1$이면 무영점성에 의해 $n(x) = 0 \implies r(x) = 0$임을 확인한 뒤 단측 란다우 보조정리로 $r(\rho) = 0 \implies n(\rho) = 0 \implies \mathrm{ord}_\rho E_\psi = 0 \implies L(\rho, \psi) \neq 0$을 얻는 전 과정을 막힘없이 따라갈 수 있다.

다음 단원인 [`03_gamma_and_laplace_mellin.md`](./03_gamma_and_laplace_mellin.md)에서는 제1장의 함수방정식을 완성하는 감마함수 $\Gamma(s)$와, 실수 세계의 나머지항 $R_q(y)$를 복소함수 $g(s)$로 들어 올리는 이동 라플라스 변환 및 토넬리 정리를 살펴본다.
