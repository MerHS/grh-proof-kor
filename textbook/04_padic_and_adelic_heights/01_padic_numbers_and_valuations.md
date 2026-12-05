# 01. 수를 재는 새로운 자: $p$-진 부치, $\overline{\mathbb{Q}}_\ell$, 그리고 유리수 곱 공식

> **상위 목차**: [`textbook/04_padic_and_adelic_heights/`](./README.md) | **선수 단원**: [`00_bridge/03`단원](../00_bridge/03_sets_groups_rings_fields.md), [`03_algebraic_number_theory/01`단원](../03_algebraic_number_theory/01_quadratic_and_cyclotomic_cm_fields.md) | **다음 단원**: [`02_modules_colength_and_smith_form.md`](./02_modules_colength_and_smith_form.md)

## 단원 개요

일상에서 사용하는 수직선 위의 절댓값 $|x|$는 원점 $0$으로부터의 물리적 거리를 측정한다. 이 기준에서는 $1000$이 $1$보다 큰 수이다. 그러나 정수론에서는 "주어진 수가 고정된 소수 $p$의 거듭제곱으로 얼마나 많이 나누어떨어지는가?"라는 산술적 기준으로 수의 크기를 재는 것이 매우 유용하다. 예를 들어 $1000 = 2^3 \cdot 5^3$은 $2$와 $5$의 세제곱을 인수로 품고 있으므로, $2$-진 또는 $5$-진 관점에서는 $1$보다 $0$에 더 가까운 작은 수로 취급된다.

이 단원에서는 각 소수 $p$마다 독립된 거리 체계를 부여하는 **$p$-진 부치($p$-adic valuation)** 와 **$p$-진 절댓값($p$-adic absolute value)** 을 정의하고, 덧셈에서 상수 배의 크기 손실이 발생하지 않는 **초거리 삼각부등식(Ultrametric triangle inequality)** 및 **르장드르의 팩토리얼 부치 공식** 을 유도한다. 이어서 복소수체 $\mathbb{C}$와 $\overline{\mathbb{Q}}_\ell$ 사이의 체 동형사상 $\iota : \mathbb{C} \xrightarrow{\sim} \overline{\mathbb{Q}}_\ell$ 및 부치환 $\mathcal{O}_\iota$를 살펴보고, 유리수의 유일 소인수분해를 로그 항등식으로 나타낸 **유리수 곱 공식(Product formula)** 과 대수적 수의 체 노름 투영 성질을 증명한다.

---

## 1. $p$-진 부치($v_p$), 초거리 삼각부등식, 그리고 $\iota$-부치환 $\mathcal{O}_\iota$

### 1.1 소인수의 지수를 세는 자: $p$-진 부치 $v_p(x)$와 $p$-진 절댓값 $|x|_p$

소수 $p$를 하나 고정하자. 산술의 기본 정리([`00_bridge/02`단원](../00_bridge/02_modular_arithmetic_and_primes.md))에 의해 $0$이 아닌 모든 유리수 $x \in \mathbb{Q}^\times$는 분자와 분모에서 소수 $p$의 거듭제곱을 모두 밖으로 묶어 내어

$$
x = p^k \frac{a}{b} \qquad (k \in \mathbb{Z},\; a, b \in \mathbb{Z},\; p \nmid a,\; p \nmid b)
$$

의 형태로 유일하게 나타낼 수 있다. 이를 바탕으로 $p$-진 부치와 $p$-진 절댓값을 다음과 같이 정의한다.

**정의 ($p$-진 부치와 $p$-진 절댓값)**
고정된 소수 $p$와 유리수 $x \in \mathbb{Q}$에 대하여:
1. **$p$-진 부치($p$-adic valuation)** $v_p : \mathbb{Q} \to \mathbb{Z} \cup \{+\infty\}$는 $x = p^k \frac{a}{b}$ ($p \nmid ab$)일 때 $v_p(x) := k$로 정의하고, $x = 0$일 때는 모든 $p^k$으로 나누어떨어지므로 $v_p(0) := +\infty$로 정한다.
2. **$p$-진 절댓값($p$-adic absolute value)** $|\cdot|_p : \mathbb{Q} \to \mathbb{R}_{\ge 0}$는 다음과 같이 정의한다.
   $$
   |x|_p := \begin{cases} p^{-v_p(x)}, & x \neq 0, \\ 0, & x = 0. \end{cases}
   $$

구체적인 숫자로 정의를 확인해 보자. 유리수 $q = -\frac{12}{35} = -2^2 \cdot 3^1 \cdot 5^{-1} \cdot 7^{-1}$에 대하여 각 소수에서의 부치와 절댓값은 다음과 같다.
- $p = 2$: 분자에 $2^2$이 들어 있으므로 $v_2(q) = 2$이고, $|q|_2 = 2^{-2} = \frac{1}{4}$이다.
- $p = 3$: 분자에 $3^1$이 들어 있으므로 $v_3(q) = 1$이고, $|q|_3 = 3^{-1} = \frac{1}{3}$이다.
- $p = 5, 7$: 분모에 $5^1$과 $7^1$이 들어 있으므로 $v_5(q) = -1$, $v_7(q) = -1$이고, $|q|_5 = 5$, $|q|_7 = 7$이다.
- $p \ge 11$인 모든 소수: 분자와 분모 어느 쪽도 나누지 않으므로 $v_p(q) = 0$이고, $|q|_p = p^0 = 1$이다.

이 정의를 쓰면 정수론의 합동식을 두 점 사이의 기하학적 거리 $|x - y|_p$로 바꾸어 읽을 수 있다. 두 정수 $x, y \in \mathbb{Z}$에 대하여

$$
x \equiv y \pmod{p^k} \iff p^k \mid (x - y) \iff v_p(x - y) \ge k \iff |x - y|_p \le p^{-k}
$$

가 성립한다. 즉, 두 수의 차가 $p$의 높은 거듭제곱으로 나누어떨어질수록 $p$-진 거리에서는 두 수가 서로 가까워진다.

보통의 실수·복소수 절댓값은 삼각부등식 $|x + y| \le |x| + |y|$를 만족하여, 크기가 $1$ 이하인 두 수를 더하면 크기가 $2$까지 커질 수 있다. 반면 $p$-진 절댓값은 두 수를 더해도 크기가 두 수 중 큰 쪽을 넘지 않는 더 강한 부등식을 만족한다.

**정리 1.1 ($p$-진 절댓값의 기본 성질과 초거리 삼각부등식)**
소수 $p$와 임의의 유리수 $x, y \in \mathbb{Q}$에 대하여 다음 세 성질이 성립한다.
1. **양정부호성**: $|x|_p \ge 0$이며, $|x|_p = 0 \iff x = 0$이다.
2. **완전 곱셈성**: $v_p(xy) = v_p(x) + v_p(y)$이며, 따라서 $|xy|_p = |x|_p |y|_p$이다.
3. **초거리 삼각부등식(Ultrametric / Strong triangle inequality)**:
   $$
   v_p(x + y) \ge \min\big(v_p(x),\, v_p(y)\big), \qquad |x + y|_p \le \max\big(|x|_p,\, |y|_p\big).
   $$
   특히 $|x|_p \neq |y|_p$이면 부등식에서 항상 등호 $|x + y|_p = \max(|x|_p, |y|_p)$가 성립한다.

**증명.**
(1)은 지수함수 $p^{-k} > 0$의 성질과 정의로부터 바로 따르며, (2)는 $x = p^k \frac{a}{b}$, $y = p^m \frac{c}{d}$ ($p \nmid abcd$)일 때 $xy = p^{k+m}\frac{ac}{bd}$이고 소수 $p$의 성질에 의해 $p \nmid acbd$이므로 $v_p(xy) = k + m$이 되어 성립한다.

(3)을 보이자. $x = 0$, $y = 0$, 또는 $x + y = 0$이면 부등식이 자명하므로 모두 $0$이 아니라고 하자. 대칭성에 의해 $k := v_p(x) \le v_p(y) =: m$ ($k \le m$)이라 가정하고 $x = p^k \frac{a}{b}$, $y = p^m \frac{c}{d}$ ($p \nmid abcd$)로 쓰자. 두 수를 통분하여 $p^k$으로 묶으면

$$
x + y = p^k \left(\frac{a}{b} + p^{m - k}\frac{c}{d}\right) = p^k \cdot \frac{ad + p^{m - k}bc}{bd}
$$

이다. $m - k \ge 0$이므로 분자 $ad + p^{m - k}bc$는 정수이고, 분모 $bd$는 $p$로 나누어떨어지지 않는다($p \nmid bd$). 분자에서 $p$의 인수가 추가로 더 생길 수는 있어도 줄어들지는 않으므로 $v_p(x + y) \ge k = \min(v_p(x), v_p(y))$이며, 밑이 $1$보다 작은 $p^{-1}$을 거듭제곱하면 부등호 방향이 바뀌어 $|x + y|_p \le \max(|x|_p, |y|_p)$를 얻는다.
또한 $|x|_p \neq |y|_p$여서 $k < m$ ($m - k \ge 1$)이면 $p \mid p^{m-k}bc$인 반면 $p \nmid ad$이므로 분자 $ad + p^{m-k}bc$ 역시 $p$로 나누어떨어지지 않는다. 따라서 정확히 $v_p(x + y) = k$가 되어 등호 $|x + y|_p = |x|_p = \max(|x|_p, |y|_p)$가 성립한다. $\square$

> **용어 참고 (아르키메데스 자리와 비-아르키메데스 자리)**:
> 보통의 복소수 절댓값 $|\cdot|$에서는 $1$을 여러 번 더한 $|1 + 1 + \dots + 1| = N$이 임의로 커진다(아르키메데스 성질). 반면 $p$-진 절댓값에서는 정리 1.1(3)을 반복 적용하면 $|1 + 1 + \dots + 1|_p \le |1|_p = 1$이 되어 자연수들의 크기가 모두 $1$ 이하에 머문다. 이 때문에 복소수 절댓값 쪽을 **아르키메데스 자리(Archimedean place, 또는 무한 자리)** 라 부르고, 소수 $p$에 대응하는 $p$-진 절댓값들을 **비-아르키메데스 자리(Non-Archimedean place, 또는 유한 자리)** 라 부른다.

### 1.2 완비체 $\mathbb{Q}_\ell$, 대수적 폐포 $\overline{\mathbb{Q}}_\ell$, 그리고 $\iota$-부치환 $\mathcal{O}_\iota$

유리수체 $\mathbb{Q}$에는 $\sqrt{2}$나 $\pi$ 같은 수열의 극한값이 비어 있어, 보통 거리 $|x - y|$에 대해 수렴하는 수열(코시 수열)의 극한을 모두 메워 완비화(Completion)하면 실수체 $\mathbb{R}$이 만들어진다. 이어서 $\mathbb{R}$에 $i = \sqrt{-1}$을 덧붙여 모든 다항식이 근을 갖도록 대수적 폐포(Algebraic closure)를 취하면 복소수체 $\mathbb{C}$에 도달한다.

소수 $\ell$에 대한 비-아르키메데스 거리 $|x - y|_\ell$을 사용해도 이와 평행한 확장 과정을 거칠 수 있다.

1. **$\ell$-진수체 $\mathbb{Q}_\ell$과 $\ell$-진 정수환 $\mathbb{Z}_\ell$**: 유리수체 $\mathbb{Q}$를 거리 $|x - y|_\ell$에 대하여 완비화한 체를 **$\ell$-진수체($\ell$-adic field)** $\mathbb{Q}_\ell$이라 한다. 연속성으로 확장된 절댓값 $|\cdot|_\ell$ 아래에서 크기가 $1$ 이하인 원소들의 집합
   $$
   \mathbb{Z}_\ell := \big\{x \in \mathbb{Q}_\ell : |x|_\ell \le 1\big\}
   $$
   은 덧셈과 곱셈에 대해 닫혀 있는 부분환을 이루며, 이를 **$\ell$-진 정수환($\ell$-adic ring of integers)** 이라 부른다. 유리수가 $\mathbb{Z}_\ell$에 속한다는 것($\mathbb{Q} \cap \mathbb{Z}_\ell$)은 기약분수로 썼을 때 분모가 $\ell$로 나누어떨어지지 않는다는 뜻이다.
2. **대수적 폐포 $\overline{\mathbb{Q}}_\ell$과 절댓값의 유일 확장**: 체 $\mathbb{Q}_\ell$ 계수를 갖는 모든 영 아닌 다항식의 근들을 덧붙여 만든 대수적으로 닫힌 체를 $\overline{\mathbb{Q}}_\ell$이라 쓴다. 대수적 정수론의 기본 정리에 의해, $\mathbb{Q}_\ell$ 위의 절댓값 $|\cdot|_\ell$은 $\overline{\mathbb{Q}}_\ell$ 전체로 확장하는 방법이 유일하다. 구체적으로 $\alpha \in \overline{\mathbb{Q}}_\ell$이 $\mathbb{Q}_\ell$ 위에서 차수 $d = [\mathbb{Q}_\ell(\alpha) : \mathbb{Q}_\ell]$인 유한 확장을 생성할 때, 유일하게 확장된 절댓값은 상대 노름을 이용해
   $$
   \|\alpha\|_{\overline{\mathbb{Q}}_\ell} := \big|N_{\mathbb{Q}_\ell(\alpha)/\mathbb{Q}_\ell}(\alpha)\big|_\ell^{1/d}
   $$
   로 주어지며 역시 초거리 삼각부등식 $\|\alpha + \beta\|_{\overline{\mathbb{Q}}_\ell} \le \max(\|\alpha\|_{\overline{\mathbb{Q}}_\ell}, \|\beta\|_{\overline{\mathbb{Q}}_\ell})$을 만족한다. (참고로 지수에 분수 $\frac{1}{d}$이 등장하므로, $\overline{\mathbb{Q}}_\ell^\times$의 절댓값들은 정수 지수 $\ell^{\mathbb{Z}}$가 아니라 유리수 지수 전체 $\ell^{\mathbb{Q}}$를 채운다. 또한 제5장 명제 5.1에 등장하는 $\mathbb{C}_p$는 $\overline{\mathbb{Q}}_p$를 이 절댓값에 대해 한 번 더 완비화한 체이며, $\mathcal{O}_{\mathbb{C}_p}$는 그 안의 노름 $1$ 이하인 부분환이다.)
3. **체 동형사상 $\iota : \mathbb{C} \xrightarrow{\sim} \overline{\mathbb{Q}}_\ell$과 $\iota$-부치환 $\mathcal{O}_\iota$**: 복소수체 $\mathbb{C}$와 $\overline{\mathbb{Q}}_\ell$은 위상적 성질(연속성)은 서로 다르지만, 순수하게 덧셈·뺄셈·곱셈·나눗셈만 보는 체(Field)의 관점에서는 둘 다 표수가 $0$이고 집합의 크기(기수)가 같은 대수적으로 닫힌 체이다. 따라서 현대대수학의 초월기저 확장 정리(선택 공리 사용)에 의해 두 체 사이에는 체 동형사상
   $$
   \iota : \mathbb{C} \xrightarrow{\sim} \overline{\mathbb{Q}}_\ell
   $$
   이 항상 존재한다. 주증명 [제3장 3.3절](../../main_proof/03_admissible_data_and_lattice_heights.md)에서는 소수 $\ell$에 대한 이러한 체 동형사상을 **$\iota \mid \ell$** 로 표기하고 다음 기호들을 정의한다.
   - **켤레 동형사상**: $\bar{\iota}(z) := \iota(\bar{z})$ ($\bar{\iota}$ 역시 $\mathbb{C} \xrightarrow{\sim} \overline{\mathbb{Q}}_\ell$인 체 동형사상이므로 $\bar{\iota} \mid \ell$이다).
   - **$\iota$-절댓값**: 복소수 $x \in \mathbb{C}$에 대하여 $\|x\|_\iota := \|\iota(x)\|_{\overline{\mathbb{Q}}_\ell}$. (만약 $x = q \in \mathbb{Q}$이면 임의의 체 동형사상이 유리수를 고정하므로 $\iota(q) = q$이고, 따라서 $\iota$의 선택과 무관하게 $\|q\|_\iota = |q|_\ell$이다.)
   - **$\iota$-부치환($\iota$-valuation ring)**:
     $$
     \mathcal{O}_\iota := \big\{z \in \mathbb{C} : \|z\|_\iota \le 1\big\}.
     $$

왜 $\mathcal{O}_\iota$가 유용한가? 보형 형식은 원래 복소수체 $\mathbb{C}$ 위에서 정의된 함수들이지만, 동형사상 $\iota \mid \ell$을 하나 고정하면 복소수 전체에 $\ell$-진 크기를 부여하여 "$\ell$-진 분모가 없는 복소수들의 환 $\mathcal{O}_\iota$"를 바로 다룰 수 있기 때문이다. 특히 [`03_algebraic_number_theory/02`단원](../03_algebraic_number_theory/02_ideals_splitting_and_class_group.md)에서 다룬 모든 **대수적 정수**(최고차항 계수가 $1$인 정수 계수 다항식 $\alpha^m + c_{m-1}\alpha^{m-1} + \dots + c_0 = 0$의 근)는 어떤 $\iota \mid \ell$에 대해서도 자동으로 $\mathcal{O}_\iota$에 속한다. 실제로 만약 $\|\alpha\|_\iota > 1$이라고 가정하면, 모든 정수 계수는 $\|c_j\|_\iota = |c_j|_\ell \le 1$이므로 초거리 삼각부등식에 의해

$$
\|\alpha\|_\iota^m = \|\alpha^m\|_\iota = \big\|-(c_{m-1}\alpha^{m-1} + \dots + c_0)\big\|_\iota \le \max_{0 \le j \le m-1} \|c_j\|_\iota \|\alpha\|_\iota^j \le \|\alpha\|_\iota^{m-1}
$$

이 되어 $\|\alpha\|_\iota \le 1$이라는 모순이 생기기 때문이다.

이제 초거리 삼각부등식이 다항 합과 행렬식 계산을 어떻게 단순화하는지 정리하자.

**정리 1.2 (유한 합의 초거리 부등식과 $\mathcal{O}_\iota$-성분 행렬식 상계)**
소수 $\ell$ 위의 체 동형사상 $\iota \mid \ell$에 대하여 다음이 성립한다.
1. 임의의 유한 개 복소수 $x_1, \dots, x_N \in \mathbb{C}$에 대하여
   $$
   \left\|\sum_{k=1}^{N} x_k\right\|_\iota \le \max_{1 \le k \le N} \|x_k\|_\iota
   $$
   이다.
2. 정사각 행렬 $A = (A_{ij}) \in M_{n \times n}(\mathcal{O}_\iota)$ (즉 모든 성분이 $\|A_{ij}\|_\iota \le 1$)에 대하여
   $$
   \|\det A\|_\iota \le 1 \qquad (\text{즉, } \det A \in \mathcal{O}_\iota)
   $$
   이 성립한다.

**증명.**
(1)은 정리 1.1(3)의 두 항 부등식 $\|x + y\|_\iota \le \max(\|x\|_\iota, \|y\|_\iota)$에 $N$에 대한 수학적 귀납법을 적용하면 바로 얻어진다.
(2) 행렬식의 라이프니츠 전개 공식([`00_bridge/04`단원 3.1절](../00_bridge/04_linear_algebra_and_hermitian_spaces.md))에 의해 대칭군 $S_n$의 $n!$개 순열에 대한 합으로

$$
\det A = \sum_{\pi \in S_n} \mathrm{sgn}(\pi) \prod_{i=1}^{n} A_{i, \pi(i)}
$$

라 쓸 수 있다. 부호 $\mathrm{sgn}(\pi) = \pm 1$은 $\|\pm 1\|_\iota = 1$이므로, 각 순열 $\pi$에 해당하는 곱의 크기는 완전 곱셈성에 의해 $\prod_{i=1}^n \|A_{i, \pi(i)}\|_\iota \le 1^n = 1$이다. 이제 $N = n!$개의 항 전체에 (1)을 적용하면 항의 개수 $n!$이 곱해지지 않고

$$
\|\det A\|_\iota \le \max_{\pi \in S_n} \left\|\mathrm{sgn}(\pi)\prod_{i=1}^{n} A_{i, \pi(i)}\right\|_\iota \le 1
$$

을 얻는다. $\square$

> **주증명 제3.3절 정리 3.4 Step 2와의 연결**:
> 보통의 복소수 절댓값에서는 모든 성분이 $|A_{ij}| \le 1$인 $n \times n$ 행렬의 행렬식이 아다마르 부등식([`00_bridge/04`단원 정리 4.5](../00_bridge/04_linear_algebra_and_hermitian_spaces.md))에 의해 $n^{n/2}$까지 커질 수 있다. 반면 비-아르키메데스 자리 $\iota \mid \ell$에서는 정리 1.2(2)에 의해 차원 $n$에 의존하는 여분의 계수가 전혀 붙지 않고 상계가 정확히 $1$로 유지된다. 주증명 정리 3.4의 Step 2에서 변환된 내적 행렬 $\overline{v'}\,M_\xi\,v^\top$의 모든 성분이 $\|\langle \varphi, \varphi' \rangle_{\mathbb{C}}\|_\iota \le 1$을 만족할 때 곧바로 $\|\det v'\|_{\bar{\iota}} \cdot \|\mathrm{Gram}(\xi)\|_\iota \cdot \|\det v\|_\iota \le 1$을 얻는 근거가 바로 정리 1.2(2)이다(여기서 $\|\overline{w}\|_\iota = \|\iota(\overline{w})\|_{\overline{\mathbb{Q}}_\ell} = \|\bar{\iota}(w)\|_{\overline{\mathbb{Q}}_\ell} = \|w\|_{\bar{\iota}}$를 함께 쓴다).

### 1.3 르장드르의 팩토리얼 부치 공식 (Legendre's Formula)

함수의 고계 미분과 테일러 급수 $f(z) = \sum_{m=0}^\infty \frac{f^{(m)}(0)}{m!} z^m$를 다룰 때는 분모에 계승 $m! = 1 \cdot 2 \cdots m$이 나타난다. $m!$이 소수 $p$를 몇 번 인수로 갖는지 세면 분모 $m!$ 때문에 줄어드는 $p$-진 부치 손실을 정밀하게 계산할 수 있다. 이 공식은 1808년 아드리앵마리 르장드르(Adrien-Marie Legendre)가 확립하였다.

**정리 1.3 (르장드르의 팩토리얼 부치 공식)**
임의의 자연수 $m \ge 1$과 소수 $p$에 대하여, $m$을 $p$-진법으로 전개한 $m = \sum_{j=0}^r d_j p^j$ ($d_j \in \{0, 1, \dots, p - 1\}$)의 자릿수 합을 $s_p(m) := \sum_{j=0}^r d_j \ge 1$이라 하자. 그러면

$$
v_p(m!) = \sum_{k=1}^{\infty} \left\lfloor \frac{m}{p^k} \right\rfloor = \frac{m - s_p(m)}{p - 1} < \frac{m}{p - 1}
$$

이 성립한다. 따라서 $p$-진 절댓값은 $|m!|_p = p^{-(m - s_p(m))/(p - 1)} > p^{-m/(p - 1)}$을 만족한다.

**증명.**
1. **계단 합 공식 유도**: 부치의 곱셈성에 의해 $v_p(m!) = \sum_{n=1}^m v_p(n)$이다. 각 자연수 $n \in \{1, \dots, m\}$에 대해 $v_p(n)$은 "$p^k \mid n$을 만족하는 양의 정수 $k \ge 1$의 개수"와 같으므로, 지시함수의 합 $v_p(n) = \sum_{k=1}^\infty \mathbf{1}_{p^k \mid n}$으로 쓸 수 있다($p^k > m$이면 모든 항이 $0$인 유한 합이다). 합의 순서를 바꾸고 $1$부터 $m$까지 자연수 중 $p^k$의 배수의 개수가 정확히 $\lfloor m / p^k \rfloor$개임을 대입하면(아래 **그림 1.1(a)** 참고)
   $$
   v_p(m!) = \sum_{n=1}^{m} \sum_{k=1}^{\infty} \mathbf{1}_{p^k \mid n} = \sum_{k=1}^{\infty} \sum_{n=1}^{m} \mathbf{1}_{p^k \mid n} = \sum_{k=1}^{\infty} \left\lfloor \frac{m}{p^k} \right\rfloor
   $$
   를 얻는다.
2. **$p$-진법 자릿수 합 표현 유도**: $m = \sum_{j=0}^r d_j p^j$ ($0 \le d_j \le p - 1$)를 $p^k$ ($1 \le k \le r$)으로 나누면, $j \ge k$인 항들의 합 $\sum_{j=k}^r d_j p^{j-k}$는 정수이고 나머지 부분 $\sum_{j=0}^{k-1} d_j p^{j-k}$는 등비수열 합 상계 $\sum_{j=0}^{k-1}(p - 1)p^j = p^k - 1 < p^k$에 의해 $0$ 이상 $1$ 미만의 분수이다. 따라서 가우스 기호를 취하면 $\left\lfloor \frac{m}{p^k} \right\rfloor = \sum_{j=k}^r d_j p^{j-k}$이다. 이를 $k = 1$부터 $r$까지 더하고 $j$에 대해 묶어 등비급수 합 공식 $\sum_{k=1}^j p^{j-k} = \frac{p^j - 1}{p - 1}$을 적용하면
   $$
   v_p(m!) = \sum_{k=1}^{r} \sum_{j=k}^{r} d_j p^{j-k} = \sum_{j=1}^{r} d_j \left(\sum_{k=1}^{j} p^{j-k}\right) = \sum_{j=0}^{r} d_j \frac{p^j - 1}{p - 1} = \frac{1}{p - 1}\left(\sum_{j=0}^{r} d_j p^j - \sum_{j=0}^{r} d_j\right) = \frac{m - s_p(m)}{p - 1}
   $$
   이 된다($j = 0$일 때 $\frac{p^0 - 1}{p - 1} = 0$이므로 포함해도 값이 같다). $m \ge 1$이면 최고차 자릿수가 $1$ 이상이어서 $s_p(m) \ge 1$이므로 $v_p(m!) < \frac{m}{p - 1}$이다. $\square$

예를 들어 $p = 2$, $m = 12$일 때 $12 = 8 + 4 = (1100)_2$이므로 자릿수 합은 $s_2(12) = 1 + 1 + 0 + 0 = 2$이다. 정리 1.3에 대입하면 $\lfloor 12/2 \rfloor + \lfloor 12/4 \rfloor + \lfloor 12/8 \rfloor = 6 + 3 + 1 = 10 = \frac{12 - 2}{2 - 1}$로 두 식이 일치한다. 주증명 제5장 명제 5.1(3)에서는 CM 타원곡선 세타 함수의 스케일 인자 $c_\varpi = \varpi^{p+1}/p$를 거듭제곱할 때 나오는 $p$-진 이득과 테일러 분모 $m!$의 부치 손실 $\frac{m}{p - 1}$이 서로 균형을 맞추어 양의 가분성 잉여를 남기게 된다.

![초거리 삼각부등식, 르장드르 팩토리얼 부치 공식과 유리수 곱 공식](../../img/04_padic_and_adelic_heights/01_padic_ultrametric_and_legendre.png)

> **그림 1.1**: (a) $p = 2, m = 12$에서 각 자연수 $n$이 품은 $2$의 소인수 층을 가로줄($2^1, 2^2, 2^3$의 배수)로 세는 르장드르 공식 $v_2(12!) = 6 + 3 + 1 = 10$과 초거리 부등식의 원리. (b) 대수적 수 $\eta \in \overline{\mathbb{Q}}^\times$의 모든 켤레들을 곱해 유리수 노름 $q = N_{F/\mathbb{Q}}(\eta) \in \mathbb{Q}^\times$로 내린 뒤 유리수 로그 곱 공식 $\log|q| + \sum_p \log|q|_p = 0$을 적용하는 구조.

---

## 2. 유리수 곱 공식(Product Formula)과 대수적 수 판정

### 2.1 유리수 로그 곱 공식

앞에서 살펴본 분수 $q = -\frac{12}{35} = -2^2 \cdot 3^1 \cdot 5^{-1} \cdot 7^{-1}$의 보통 절댓값 $|q| = \frac{12}{35}$와 모든 소수에서의 $p$-진 절댓값들을 한자리에 모아 전부 곱해 보자.

$$
|q| \cdot |q|_2 \cdot |q|_3 \cdot |q|_5 \cdot |q|_7 \cdot \prod_{p \ge 11} |q|_p = \frac{2^2 \cdot 3}{5 \cdot 7} \cdot \frac{1}{2^2} \cdot \frac{1}{3} \cdot 5 \cdot 7 \cdot 1 = 1
$$

보통 절댓값 $|q|$에서 분자를 키웠던 소인수 $2^2, 3$은 $|q|_2, |q|_3$에서 역수로 약분되고, 분모를 키워 $|q|$를 작게 만들었던 소인수 $5, 7$은 $|q|_5, |q|_7$에서 분자로 올라와 약분된다. 양변에 자연로그를 취하면 모든 자리의 로그 절댓값 합이 $0$이 되는 항등식을 얻는다.

**정리 1.4 (유리수 곱 공식, Product Formula on $\mathbb{Q}^\times$)**
$0$이 아닌 임의의 유리수 $q \in \mathbb{Q}^\times$를 기약분수 $q = \frac{q_{\mathrm{num}}}{q_{\mathrm{den}}}$ ($q_{\mathrm{num}} \in \mathbb{Z} \setminus \{0\}$, $q_{\mathrm{den}} \in \mathbb{Z}_{\ge 1}$, $\gcd(|q_{\mathrm{num}}|, q_{\mathrm{den}}) = 1$)로 나타내자. 그러면 $M > |q_{\mathrm{num}}| + q_{\mathrm{den}}$을 만족하는 임의의 실수 $M$에 대하여, $p \ge M$인 모든 소수에서 $|q|_p = 1$ ($\log|q|_p = 0$)이며 다음 **로그 곱 공식(Logarithmic product formula)** 이 성립한다.

$$
\log |q| + \sum_{p < M} \log |q|_p = 0
$$

**증명.**
만약 어떤 소수 $p$에 대해 $v_p(q) \neq 0$이라면, $p$는 $|q_{\mathrm{num}}| \ge 1$ 또는 $q_{\mathrm{den}} \ge 1$ 중 하나를 나누어야 하므로 $p \le \max(|q_{\mathrm{num}}|, q_{\mathrm{den}}) < |q_{\mathrm{num}}| + q_{\mathrm{den}} < M$이다. 따라서 $p \ge M$인 모든 소수에서는 $v_p(q) = 0$, 즉 $|q|_p = 1$이다.
이제 산술의 기본 정리에 의해 양의 유리수 $|q|$를 소수들의 유한 곱으로 전개하면

$$
|q| = \prod_{p < M} p^{v_p(q)}
$$

이다. 한편 정의상 $|q|_p = p^{-v_p(q)}$이므로 양변에 자연로그를 취하면 $\log |q| = \sum_{p < M} v_p(q)\log p$이고 $\log |q|_p = -v_p(q)\log p$이다. 두 식을 더하면 모든 소인수의 항이 소거되어 $\log |q| + \sum_{p < M} \log |q|_p = 0$이 성립한다. $\square$

정리 1.4는 디오판토스 근사와 아델 높이 이론의 기초가 되는 보존 법칙이다. 만약 $0$이 아닌 유리수 $q$가 여러 소수 $p$의 높은 거듭제곱으로 나누어떨어져 $\sum \log|q|_p$가 큰 음수가 되었다면, 합이 $0$을 유지하기 위해 아르키메데스 로그 크기 $\log|q|$는 반드시 그 절댓값 이상으로 커져야 한다. 특히 $q \in \mathbb{Z} \setminus \{0\}$인 정수라면 모든 소수에서 $|q|_p \le 1$ ($\log|q|_p \le 0$)이므로 $\log|q| = -\sum_p \log|q|_p \ge 0$, 즉 $|q| \ge 1$이라는 익숙한 사실이 복원된다.

### 2.2 유계 $\iota$-노름에 의한 대수성 판정과 체 노름 투영

주증명 제3.3절 명제 3.3(1)에서는 유리수가 아닌 일반 복소수 승수 $\eta \in \mathbb{C}^\times$에 정리 1.4를 적용하기 위해 두 단계를 거친다. 먼저 $\eta$의 $\iota$-절댓값이 유계라는 조건으로부터 $\eta$가 초월수가 아닌 **대수적 수** 임을 확인하고, 이어서 유한 확장 수체 $F = \mathbb{Q}(\eta)$의 상대 노름 $N_{F/\mathbb{Q}}(\eta) \in \mathbb{Q}^\times$를 취해 유리수로 내려보낸다. 이 과정을 보조정리로 명확히 정리해 두자.

복소수 $\eta \in \mathbb{C}$가 어떤 영 아닌 유리수 계수 다항식 $P(X) \in \mathbb{Q}[X] \setminus \{0\}$의 근($P(\eta) = 0$)일 때 $\eta$를 **대수적 수(Algebraic number)** 라 부르며, 모든 대수적 수들의 집합 $\overline{\mathbb{Q}} \subset \mathbb{C}$는 그 자체로 체를 이룬다. 반대로 어떤 영 아닌 유리수 계수 다항식의 근도 되지 않는 복소수(예: $e, \pi$)를 **초월수(Transcendental number)** 라 한다.

**정리 1.5 (유계 $\iota$-노름 대수성 판정과 유리수 체 노름 부등식)**
$0$이 아닌 복소수 $\eta \in \mathbb{C}^\times$에 대하여 다음 두 성질이 성립한다.
1. **유계 $\iota$-노름 대수성 판정**: 만약 어떤 고정된 소수(예: $\ell = 2$)와 양수 $C > 0$가 존재하여, $2$ 위의 **모든** 체 동형사상 $\iota : \mathbb{C} \xrightarrow{\sim} \overline{\mathbb{Q}}_2$ ($\iota \mid 2$)에 대해 $\|\eta\|_\iota \le C$가 성립한다면, $\eta$는 반드시 대수적 수이다($\eta \in \overline{\mathbb{Q}}^\times$).
2. **체 노름 투영 부등식**: $\eta \in \overline{\mathbb{Q}}^\times$라 하고 수체 $F := \mathbb{Q}(\eta)$의 확장 차수를 $n := [F : \mathbb{Q}] \ge 1$이라 하자([`03_algebraic_number_theory/01`단원 1.1절](../03_algebraic_number_theory/01_quadratic_and_cyclotomic_cm_fields.md)). 유리수 체 노름 $q := N_{F/\mathbb{Q}}(\eta) \in \mathbb{Q}^\times$에 대하여 다음이 성립한다.
   - 만약 모든 $\sigma \in \mathrm{Aut}(\mathbb{C})$에서 $|\sigma(\eta)| \le e^{r_0}$이면, $\log |q| \le n r_0$이다.
   - 만약 소수 $\ell$ 위의 모든 $\iota \mid \ell$에서 $\|\eta\|_\iota \le \ell^{h(\ell)}$이면, $\log |q|_\ell \le n h(\ell)\log \ell$이다.

**증명.**
(1) 대우명제를 보이기 위해 $\eta \in \mathbb{C}^\times$가 $\mathbb{Q}$ 위에서 초월수라고 가정하자. 먼저 $2$ 위의 체 동형사상 $\iota_0 : \mathbb{C} \xrightarrow{\sim} \overline{\mathbb{Q}}_2$를 하나 고정하면, $\eta \neq 0$이므로 $\|\eta\|_{\iota_0} > 0$이다.
한편 $\eta$가 초월수이므로 $\eta$의 유리식들로 이루어진 부분체 $\mathbb{Q}(\eta)$는 $1$변수 유리함수체 $\mathbb{Q}(X)$와 동형이다($\eta$가 만족하는 다항식 관계식이 없기 때문이다). 따라서 임의의 자연수 $m \ge 1$에 대하여 변수 $\eta$를 $2^{-m}\eta$로 치환하는 사상은 $\mathbb{Q}(\eta)$에서 자기 자신으로 가는 체 자기동형사상을 정의하며, 초월기저와 대수적 폐포의 확장 성질에 의해 복소수체 전체의 자기동형사상 $\tau_m \in \mathrm{Aut}(\mathbb{C})$ ($\tau_m(\eta) = 2^{-m}\eta$)로 확장된다.
이제 합성 사상 $\iota_m := \iota_0 \circ \tau_m : \mathbb{C} \xrightarrow{\sim} \overline{\mathbb{Q}}_2$를 생각하자. $\iota_m$ 역시 두 체 사이의 체 동형사상($\iota_m \mid 2$)인데, 여기에서 $\eta$의 $\iota_m$-절댓값을 계산하면($\iota_0(2^{-m}) = 2^{-m}$이고 $|2^{-m}|_2 = 2^m$이므로)

$$
\|\eta\|_{\iota_m} = \big\|\iota_0(\tau_m(\eta))\big\|_{\overline{\mathbb{Q}}_2} = \big\|\iota_0(2^{-m}\eta)\big\|_{\overline{\mathbb{Q}}_2} = |2^{-m}|_2 \cdot \|\eta\|_{\iota_0} = 2^m \|\eta\|_{\iota_0}
$$

이다. $2^m \|\eta\|_{\iota_0} > C$가 되도록 충분히 큰 자연수 $m$을 택하면 가정 $\|\eta\|_{\iota_m} \le C$에 모순이므로, $\eta$는 초월수일 수 없고 반드시 $\eta \in \overline{\mathbb{Q}}^\times$이다.

(2) 차수가 $n = [F : \mathbb{Q}]$인 대수적 원소 $\eta$의 $\mathbb{Q}$ 위 기약다항식(최소다항식)을 $P(X) = X^n + c_{n-1}X^{n-1} + \dots + c_0 \in \mathbb{Q}[X]$라 하자. 표수 $0$인 체 위에서 기약다항식은 중근을 갖지 않으므로, 대수적으로 닫힌 체 $\mathbb{C}$ 안에서 $P(X) = \prod_{j=1}^n (X - \alpha_j)$로 서로 다른 $n$개의 근으로 분해되며, 상수항 비교와 체 노름의 정의에 의해 $q = N_{F/\mathbb{Q}}(\eta) = (-1)^n c_0 = \prod_{j=1}^n \alpha_j \in \mathbb{Q}^\times$이다($\eta \neq 0$이고 $P$가 기약이므로 $c_0 \neq 0$).
- **아르키메데스 상계**: 각 근 $\alpha_j \in \mathbb{C}$ ($1 \le j \le n$)마다 $\eta \mapsto \alpha_j$로 보내는 $\mathbb{Q}$-매장 $F \hookrightarrow \mathbb{C}$가 존재하며, 각 매장은 복소 자기동형사상 $\sigma_j \in \mathrm{Aut}(\mathbb{C})$ ($\sigma_j(\eta) = \alpha_j$)로 확장된다. 따라서
  $$
  |q| = \prod_{j=1}^{n} |\alpha_j| = \prod_{j=1}^{n} |\sigma_j(\eta)| \le \prod_{j=1}^{n} e^{r_0} = e^{n r_0} \implies \log |q| \le n r_0
  $$
  이다.
- **비-아르키메데스 상계**: 완전히 같은 이유로 대수적으로 닫힌 체 $\overline{\mathbb{Q}}_\ell$ 안에서도 $P(X) = \prod_{j=1}^n (X - \beta_j)$로 분해되어 $q = \prod_{j=1}^n \beta_j$이며, 각 근 $\beta_j \in \overline{\mathbb{Q}}_\ell$로 $\eta$를 보내는 $\mathbb{Q}$-매장 $F \hookrightarrow \overline{\mathbb{Q}}_\ell$은 체 동형사상 $\iota_j : \mathbb{C} \xrightarrow{\sim} \overline{\mathbb{Q}}_\ell$ ($\iota_j \mid \ell$, $\iota_j(\eta) = \beta_j$)로 확장된다. 따라서
  $$
  |q|_\ell = \|q\|_{\overline{\mathbb{Q}}_\ell} = \prod_{j=1}^{n} \|\beta_j\|_{\overline{\mathbb{Q}}_\ell} = \prod_{j=1}^{n} \|\eta\|_{\iota_j} \le \prod_{j=1}^{n} \ell^{h(\ell)} = \ell^{n h(\ell)} \implies \log |q|_\ell \le n h(\ell)\log \ell
  $$
  이 성립한다(**그림 1.1(b)** 참고). $\square$

---

## 단원 학습 점검 및 다음 연결

이 단원에서 확립한 도구들이 주증명에서 쓰이는 위치를 정리하면 다음과 같다.
- **초거리 행렬식 상계(정리 1.2)**: [제3장 3.3절 정리 3.4(Step 2)](../../main_proof/03_admissible_data_and_lattice_heights.md)에서 내적 적분성 $\|\langle \varphi, \varphi' \rangle_{\mathbb{C}}\|_\iota \le 1$으로부터 차원 손실 없이 행렬식 상계 $\|\det v'\|_{\bar{\iota}}\|\mathrm{Gram}(\xi)\|_\iota\|\det v\|_\iota \le 1$을 유도한다.
- **르장드르 팩토리얼 공식(정리 1.3)**: 제5장 5.1절 명제 5.1(3)에서 테일러 계수 분모 $m!$의 $p$-진 부치 손실 $v_p(m!) < \frac{m}{p - 1}$을 평가한다.
- **유리수 곱 공식과 체 노름 투영(정리 1.4, 1.5)**: [`03`단원](./03_adelic_heights_and_twisted_lattices.md) 및 [제3장 명제 3.3(1)](../../main_proof/03_admissible_data_and_lattice_heights.md)에서 아델 높이의 근본 하계 $\mathrm{ht}(1) \le c \implies c \ge 0$을 증명한다.

이제 다음 단원 [`02_modules_colength_and_smith_form.md`](./02_modules_colength_and_smith_form.md)에서는 방금 도입한 부치환 $\mathcal{O}_\iota$ 위의 가군(Module)에서 부분가군의 상대적 크기를 행렬식의 약수 관계로 측정하는 **공길이 가분성(Colength divisibility)** 과 **스미스 표준형(Smith normal form)** 을 학습한다.
