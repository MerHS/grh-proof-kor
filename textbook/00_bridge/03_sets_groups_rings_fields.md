# 03. 현대대수 최소 생존 키트: 군, 환, 체, 준동형사상

> **상위 목차**: [`textbook/00_bridge/`](./README.md) | **이전 단원**: [`02_modular_arithmetic_and_primes.md`](./02_modular_arithmetic_and_primes.md) | **다음 단원**: [`04_linear_algebra_and_hermitian_spaces.md`](./04_linear_algebra_and_hermitian_spaces.md)

## 단원 개요

대학 이상의 순수수학 논문을 처음 펼쳤을 때 많은 독자가 가장 먼저 부딪히는 벽은 '군(Group)', '환(Ring)', '체(Field)', '핵(Kernel)', '중심 멱등원(Central idempotent)'과 같은 추상대수학 어휘들이다. 언뜻 낯설게 보이지만, 이 개념들은 우리가 이미 잘 알고 있는 정수 $\mathbb{Z}$의 덧셈, 유리수 $\mathbb{Q}$의 나눗셈, 앞 단원([`02`단원](./02_modular_arithmetic_and_primes.md))에서 배운 기약잉여계 $(\mathbb{Z}/q\mathbb{Z})^\times$의 곱셈, 그리고 행렬 연산이 공유하는 **공통의 연산 규칙에 간결한 이름표를 붙인 것에** 지나지 않는다.

공통 규칙에 이름을 붙여 두면 일일이 원소의 구체적인 생김새를 따지지 않고도 구조 전체에 성립하는 보편 법칙을 단번에 적용할 수 있다. 본 단원에서는 주증명 제3장~제7장을 막힘없이 읽는 데 꼭 필요한 추상대수의 최소 생존 어휘를 익히고, 마지막 절에서는 비둘기집 원리와 진법 전개가 결합하여 주증명 제3.2절의 구면 베렌트(Behrend) 희소 집합을 만들어 내는 핵심 원리까지 직접 확인한다.

---

## 1. 군(Group)과 준동형사상: 대칭과 연산의 뼈대

### 1.1 군과 아벨군의 정의, 그리고 왼쪽 곱셈 전단사 성질

시계 바늘 돌리기([`01`단원](./01_complex_plane_and_euler.md)의 단위근 회전), 기약잉여계 $(\mathbb{Z}/q\mathbb{Z})^\times$의 곱셈, 가역 행렬들의 곱셈은 다루는 대상이 전혀 다르지만 똑같은 네 가지 연산 뼈대를 공유한다. 비어 있지 않은 집합 $G$와 그 위의 이항연산 $(g, h) \mapsto g \cdot h$ (보통 곱셈 기호를 생략해 $gh$로 표기)가 다음 네 가지 조건을 만족할 때, $(G, \cdot)$를 **군(Group)이라** 부른다.

1. **닫힘성(Closure)**: 임의의 $g, h \in G$에 대하여 $gh \in G$이다.
2. **결합법칙(Associativity)**: 임의의 $g, h, k \in G$에 대하여 $(gh)k = g(hk)$이다.
3. **항등원(Identity element)**: 모든 $g \in G$에 대하여 $1 \cdot g = g \cdot 1 = g$를 만족하는 유일한 원소 $1 \in G$ (덧셈으로 쓸 때는 $0$)가 존재한다.
4. **역원(Inverse element)**: 각 $g \in G$마다 $g g^{-1} = g^{-1} g = 1$을 만족하는 유일한 역원 $g^{-1} \in G$ (덧셈으로 쓸 때는 $-g$)가 존재한다.

여기에 더해 연산의 순서를 바꾸어도 결과가 같은 교환법칙($gh = hg$)까지 성립하면, 이 군을 노르웨이 수학자 닐스 헨리크 아벨의 이름을 따서 **아벨군(Abelian group)** 또는 가환군이라 부른다.

| 구체적인 집합과 연산 | 항등원 | $g$의 역원 | 아벨군 여부 |
| :--- | :---: | :---: | :---: |
| 정수 전체의 덧셈 $(\mathbb{Z}, +)$ | $0$ | $-g$ | 아벨군 |
| $0$ 아닌 유리수의 곱셈 $(\mathbb{Q}^\times, \cdot)$ | $1$ | $1/g$ | 아벨군 |
| 법 $q_1$의 기약잉여계 $((\mathbb{Z}/q_1\mathbb{Z})^\times, \cdot)$ | $1 \bmod q_1$ | $g^{-1} \bmod q_1$ (정리 2.1) | 아벨군 |
| $n \times n$ 가역 복소행렬군 $GL_n(\mathbb{C})$ ($n \ge 2$) | 단위행렬 $I_n$ | 역행렬 $g^{-1}$ | 비가환군 ($AB \neq BA$) |

역원이 항상 존재한다는 사실 하나로부터 원소의 개수를 셀 때 결정적으로 쓰이는 일대일 대응 성질이 즉시 도출된다.

**정리 3.1 (군의 왼쪽 곱셈 전단사 성질)**
군 $G$의 한 원소 $u \in G$를 고정하자. $G$의 각 원소 $\tau$에 왼쪽에서 $u$를 곱하는 사상 $L_u : G \to G$, $L_u(\tau) := u\tau$는 일대일 대응(**전단사 사상, Bijection**)이다. 따라서 임의의 유한 부분집합 $A \subseteq G$에 대하여 평행이동된 집합 $uA := \{ua : a \in A\}$의 원소 개수는 원래 집합과 정확히 같다($|uA| = |A|$).

**증명.**
역원 $u^{-1} \in G$를 왼쪽에서 곱하는 사상 $L_{u^{-1}}(\sigma) := u^{-1}\sigma$를 생각하자. 모든 $\tau, \sigma \in G$에 대하여 결합법칙에 의해
$$
L_{u^{-1}}\big(L_u(\tau)\big) = u^{-1}(u\tau) = (u^{-1}u)\tau = 1 \cdot \tau = \tau, \qquad L_u\big(L_{u^{-1}}(\sigma)\big) = u(u^{-1}\sigma) = \sigma
$$
이므로 $L_{u^{-1}}$은 $L_u$의 정확한 역함수이다. 역함수를 갖는 함수는 전단사이므로 임의의 유한 부분집합 $A$의 크기를 그대로 보존한다. $\square$

### 1.2 부분군, 잉여류, 라그랑주 정리, 몫군

군 $G$의 부분집합 $H \subseteq G$가 항등원 $1$을 포함하고 $H$ 안에서 곱셈과 역원 연산에 대해 닫혀 있어 그 자체로 군을 이룰 때, $H$를 $G$의 **부분군(Subgroup)이라** 하고 $H \le G$로 쓴다.

부분군 $H \le G$가 주어졌을 때, 바깥 원소 $g \in G$를 왼쪽에서 곱해 얻은 집합 $gH := \{gh : h \in H\}$를 $H$의 **왼쪽 잉여류(Left coset)라** 부른다. 정리 3.1에 의해 모든 잉여류 $gH$는 원래 부분군 $H$와 똑같은 원소 개수($|gH| = |H|$)를 갖는다. 게다가 두 잉여류 $g_1 H$와 $g_2 H$는 **완전히 일치하거나, 아니면 공통 원소가 단 하나도 없다**(만약 공통 원소 $g_1 h_1 = g_2 h_2$가 하나라도 있으면 $g_1 = g_2(h_2 h_1^{-1})$이므로 임의의 $g_1 h = g_2(h_2 h_1^{-1} h) \in g_2 H$가 되어 두 집합 전체가 같아지기 때문이다).

따라서 유한군 $G$ 전체는 크기가 모두 $|H|$로 똑같은 서로소인 잉여류 방들로 빈틈없이 분할된다. 이 잉여류 방의 개수를 $G$에서 $H$의 **지표(Index)라** 부르고 $[G : H]$로 표기하면, 군론의 가장 기본적인 크기 공식이 탄생한다.

**정리 3.2 (라그랑주 정리, Lagrange's theorem)**
유한군 $G$와 임의의 부분군 $H \le G$에 대하여 다음 등식이 성립한다.

$$
|G| = [G : H] \cdot |H|
$$

특히 부분군의 크기 $|H|$와 지표 $[G : H]$는 항상 전체 군의 크기 $|G|$의 약수이다.

만약 부분군 $N \le G$가 모든 $g \in G$에 대해 왼쪽 잉여류와 오른쪽 잉여류가 일치하는 조건($gN = Ng$, 즉 $gNg^{-1} = N$)을 만족하면 $N$을 **정규부분군(Normal subgroup)이라** 한다(아벨군에서는 교환법칙 덕분에 **모든 부분군이 자동으로 정규부분군이다**). 이때는 잉여류 방들 자체를 하나의 원소처럼 취급하여 $(g_1 N)(g_2 N) := (g_1 g_2)N$으로 곱셈을 잘 정의할 수 있으며, 이렇게 잉여류들이 이루는 새로운 군을 **몫군(Quotient group)** $G/N$이라 부른다. 예를 들어 정수 덧셈군 $(\mathbb{Z}, +)$에서 $q$의 배수들의 부분군 $q\mathbb{Z}$로 만든 몫군 $\mathbb{Z}/q\mathbb{Z}$가 바로 앞 단원의 법 $q$ 시계 산술이다.

### 1.3 군 준동형사상, 핵과 상, 제1 동형 정리

두 군 $G$와 $G'$ 사이의 함수 $\pi : G \to G'$가 군의 연산을 그대로 보존할 때, 즉 모든 $g, h \in G$에 대하여

$$
\pi(gh) = \pi(g)\pi(h)
$$

를 만족할 때 $\pi$를 **군 준동형사상(Group homomorphism)이라** 부른다. 준동형사상은 자동으로 항등원을 항등원으로($\pi(1) = 1$), 역원을 역원으로($\pi(g^{-1}) = \pi(g)^{-1}$) 보낸다. 전사(위로의 함수)인 준동형사상은 두 개의 화살표 머리를 써서 $\pi : G \twoheadrightarrow G'$로 표기하며, 전단사(일대일 대응)인 준동형사상을 **동형사상(Isomorphism)이라** 부르고 $\pi : G \xrightarrow{\sim} G'$ 또는 $G \cong G'$로 표기한다(두 군이 동형이라는 것은 원소의 이름표만 다를 뿐 대수적 구조가 완전히 똑같은 쌍둥이라는 뜻이다).

준동형사상 $\pi : G \to G'$에 대하여 가장 중요한 두 부분군은 다음과 같다.
- **핵(Kernel)**: 목표 군의 항등원 $1$로 찌부러지는 원소들의 모임 $\ker\pi := \{g \in G : \pi(g) = 1\} \le G$
- **상(Image)**: 실제로 화살표를 맞는 목표 원소들의 모임 $\mathrm{im}\,\pi := \{\pi(g) : g \in G\} \le G'$

**정리 3.3 (제1 동형 정리와 전사 준동형사상의 섬유 크기 공식)**
유한군 사이의 전사 준동형사상 $\pi : G \twoheadrightarrow G'$가 주어졌을 때, $\ker\pi$는 $G$의 정규부분군이고 몫군 동형 $G / \ker\pi \cong G'$가 성립한다. 특히 목표 군의 각 원소 $y \in G'$로 떨어지는 역상(섬유) $\pi^{-1}(y) = \{g \in G : \pi(g) = y\}$는 모두 $\ker\pi$의 잉여류로서 크기가 $|\ker\pi|$로 동일하며, 따라서 다음 공식이 성립한다.

$$
|\ker\pi| = \frac{|G|}{|G'|}
$$

**증명.**
$\pi$가 전사이므로 임의의 $y \in G'$에 대하여 $\pi(g_y) = y$인 원소 $g_y \in G$를 하나 고를 수 있다. 그러면 임의의 $g \in G$에 대하여
$$
\pi(g) = y \iff \pi(g) = \pi(g_y) \iff \pi(g_y^{-1} g) = \pi(g_y)^{-1}\pi(g) = 1 \iff g_y^{-1} g \in \ker\pi \iff g \in g_y \ker\pi
$$
이다. 즉, 역상 $\pi^{-1}(y)$는 정확히 잉여류 $g_y \ker\pi$ 하나와 일치하며 정리 3.1에 의해 그 원소 개수는 $|\ker\pi|$이다. 서로 다른 $y \in G'$의 역상들은 $G$ 전체를 $|G'|$개의 똑같은 크기 방으로 분할하므로 $|G| = |G'| \cdot |\ker\pi|$, 즉 $|\ker\pi| = |G| / |G'|$이다. $\square$

### 1.4 주증명 직접 검산 연습: 무한 자리 군 $\Phi$와 명제 4.1(2)의 원소 개수 계산

방금 익힌 정리 3.1과 정리 3.3을 이용하면, [`main_proof` 제3.1절과 제4.1절 명제 4.1(2)](../../main_proof/README.md)에 나오는 대수적 원소 개수 계산을 한 줄도 빠짐없이 이해할 수 있다.

1. **제3.1절의 부분군 $\Phi_a$ 크기 계산**:
   주증명 제3.1절에서 원분 CM 체 $E = K(\zeta_{q_1})$의 무한 자리 집합 $\Phi$는 기약잉여계 $(\mathbb{Z}/q_1\mathbb{Z})^\times$와 동형인 아벨군($\Phi \cong (\mathbb{Z}/q_1\mathbb{Z})^\times$)이며, 전체 원소 개수는 [`02`단원 정리 2.3(2)](./02_modular_arithmetic_and_primes.md)에서 확인했듯 $f = |\Phi| = \varphi(q_1) = \varphi(q_0) T(s)$이다.
   $q_0 \mid q_1$이므로 법 $q_1$의 나머지를 더 작은 법 $q_0$의 나머지로 읽는 자연스러운 축소 사상 $\pi_{q_0} : \Phi \twoheadrightarrow (\mathbb{Z}/q_0\mathbb{Z})^\times$는 전사 군 준동형사상이 된다($q_1 = q_0 T(s)$와 $q_0$는 소인수 집합이 완전히 같으므로, $\gcd(a, q_0) = 1$인 임의의 정수 $a$는 자동으로 $\gcd(a, q_1) = 1$을 만족해 $(\mathbb{Z}/q_1\mathbb{Z})^\times$의 원소를 정의하기 때문이다).
   이때 $\Phi_a := \{\tau \in \Phi : \pi_{q_0}(\tau) = 1\}$는 정의상 정확히 준동형사상 $\pi_{q_0}$의 **핵** $\ker\pi_{q_0}$이다. 따라서 정리 3.3에 의해
   $$
   |\Phi_a| = |\ker\pi_{q_0}| = \frac{|\Phi|}{\big|(\mathbb{Z}/q_0\mathbb{Z})^\times\big|} = \frac{\varphi(q_0) T(s)}{\varphi(q_0)} = T(s)
   $$
   임을 즉시 얻는다.
2. **제4.1절 명제 4.1(2) 증명의 교집합 개수 계산**:
   제3.1절에서 희소 부분집합 $\Phi_b \subseteq \Phi$는 모든 원소 $\sigma \in \Phi_b$가 $\pi_{q_0}(\sigma) = -1 \bmod q_0$를 만족하도록 선택된다(즉, $\Phi_b$는 잉여류 $\pi_{q_0}^{-1}(-1)$ 안에 통째로 들어 있다). 이제 자연수 $\nu \in \{1, \dots, a\}$를 고정했을 때, $\tau \in \Phi_a$이면서 동시에 $(-\nu)\tau := u(-\nu)\tau \in \Phi_b$를 만족하는 원소 $\tau$의 개수를 세어 보자.
   - 만약 $\gcd(\nu, q_1) > 1$(따라서 $\gcd(\nu, q_0) > 1$이고 $\nu \not\equiv 1 \pmod{q_0}$)이면, 제3.1절 정의에 의해 $u(-\nu) = 1 \in \Phi$이다. 그러면 모든 $\tau \in \Phi_a$에 대해 $\pi_{q_0}(u(-\nu)\tau) = 1 \cdot 1 = 1 \neq -1 \pmod{q_0}$ ($q_0 \ge 18480 > 2$)이므로 $u(-\nu)\tau$는 절대 $\Phi_b$에 들어갈 수 없다(개수 $0$).
   - 이제 $\gcd(\nu, q_1) = 1$이라 하자. 그러면 $\pi_{q_0}(u(-\nu)) = -\nu \bmod q_0$이고 $\tau \in \Phi_a$는 $\pi_{q_0}(\tau) = 1$이므로, 준동형사상 성질에 의해
     $$
     \pi_{q_0}\big(u(-\nu)\tau\big) = \pi_{q_0}\big(u(-\nu)\big)\pi_{q_0}(\tau) = (-\nu \bmod q_0) \cdot 1 = -\nu \bmod q_0
     $$
     이다. 이 값이 $\Phi_b$에 속하려면 반드시 $-\nu \equiv -1 \pmod{q_0}$, 즉 **$\nu \equiv 1 \pmod{q_0}$이어야** 한다. 따라서 $\nu \not\equiv 1 \pmod{q_0}$이면 조건을 만족하는 $\tau$의 개수는 $0$이다.
   - 반대로 $\nu \equiv 1 \pmod{q_0}$일 때는 $\pi_{q_0}(u(-\nu)) = -1$이다. 이때 임의의 $\sigma \in \Phi_b$를 뽑아 왼쪽에서 역원 $u(-\nu)^{-1}$을 곱하면 $\pi_{q_0}(u(-\nu)^{-1}\sigma) = (-1)^{-1}(-1) = 1$이므로 $u(-\nu)^{-1}\sigma$는 자동으로 $\Phi_a$에 속한다. 따라서 조건 $\{\tau \in \Phi_a : u(-\nu)\tau \in \Phi_b\}$는 정확히 평행이동 집합 $u(-\nu)^{-1}\Phi_b$와 일치하며, 정리 3.1(왼쪽 곱셈 전단사)에 의해 그 원소 개수는 **정확히 $|\Phi_b|$개이다.**

결론적으로 $|\{\tau \in \Phi_a : (-\nu)\tau \in \Phi_b\}| = |\Phi_b|\mathbf{1}_{\nu \equiv 1 \pmod{q_0}}$가 되어, 법 $q_0$에서 $1$과 합동인 등차수열 조건이 마법처럼 분리되어 나오는 것이다.

![전사 준동형사상의 잉여류 섬유 분할과 평행이동](../../img/00_bridge/03_coset_fibers_and_shift.png)

> **그림 3.1**: 전사 준동형사상 $\pi_{q_0} : \Phi \twoheadrightarrow (\mathbb{Z}/q_0\mathbb{Z})^\times$는 전체 아벨군 $\Phi$를 똑같은 크기 $T(s)$를 갖는 $\varphi(q_0)$개의 잉여류 방(섬유)으로 균등 분할한다. 왼쪽 곱셈 $u(-\nu)$는 핵 부분군 $\Phi_a = \ker\pi_{q_0}$를 잉여류 $\pi_{q_0}^{-1}(-\nu)$로 전단사 평행이동시키므로, $\nu \not\equiv 1 \pmod{q_0}$일 때는 $\Phi_b$와 만나지 못하고 $\nu \equiv 1 \pmod{q_0}$일 때만 목표 방 $\pi_{q_0}^{-1}(-1)$ 전체를 일대일로 덮어 정확히 $|\Phi_b|$개의 원소가 적중한다.

---

## 2. 환(Ring), 아이디얼(Ideal), 체(Field), 그리고 군환의 멱등원

### 2.1 가환환과 가역원 군, 아이디얼

군에는 연산이 하나뿐이었지만, 우리가 쓰는 수 체계에는 **덧셈($+$)과 곱셈($\cdot$) 두 가지 연산이** 함께 어우러져 있다. 집합 $R$ 위에 덧셈과 곱셈이 정의되어 다음 세 조건을 만족할 때 $R$을 (단위원 $1$을 갖는) **가환환(Commutative ring)이라** 부른다.

1. $(R, +)$는 항등원 $0$을 갖는 아벨군이다(덧셈, 뺄셈 자유).
2. 곱셈은 결합법칙과 교환법칙($ab = ba$)을 만족하며 곱셈 항등원 $1 \in R$을 갖는다.
3. 덧셈과 곱셈을 잇는 분배법칙 $a(b + c) = ab + ac$가 성립한다.

정수 전체의 집합 $\mathbb{Z}$가 가장 대표적인 가환환이며, 정수 계수 다항식들의 모임 $\mathbb{Z}[X]$, 법 $q$ 잉여류 모임 $\mathbb{Z}/q\mathbb{Z}$, 가우스 정수 $\mathbb{Z}[i] = \{a + bi : a, b \in \mathbb{Z}\}$ 역시 모두 가환환이다.

환에서는 덧셈 역원($-a$)은 늘 있지만 **곱셈 역원($a^{-1}$)은 있을 수도 있고 없을 수도 있다.** 예를 들어 정수환 $\mathbb{Z}$에서 $2$의 역수 $\frac{1}{2}$은 정수가 아니다. 가환환 $R$ 안에서 곱셈 역원이 실제로 존재하는 원소들만 따로 모아 놓으면 곱셈에 대한 아벨군을 이루는데, 이를 $R$의 **가역원 군(Group of units)이라** 하고 $R^\times$로 표기한다. 예를 들어 $\mathbb{Z}^\times = \{1, -1\}$이고, $(\mathbb{Z}/q\mathbb{Z})$의 가역원 군이 바로 앞 단원의 기약잉여계 $(\mathbb{Z}/q\mathbb{Z})^\times$이다.

가환환 $R$의 부분집합 $I \subseteq R$가 덧셈 부분군이면서, **환의 어떤 원소 $r \in R$을 곱해도 다시 $I$ 안으로 빨려 들어가는 흡수 성질**(모든 $r \in R, x \in I$에 대해 $rx \in I$)을 가질 때 $I$를 $R$의 **아이디얼(Ideal)이라** 부른다. 가장 친숙한 예는 고정된 원소 $a \in R$의 배수들을 모두 모은 **주 아이디얼(Principal ideal)** $(a) := aR = \{ar : r \in R\}$이다(예: 정수환 $\mathbb{Z}$에서 짝수 전체의 집합 $(2) = 2\mathbb{Z}$). 일반 수체(예: $K = \mathbb{Q}(\sqrt{-d})$)의 정수환에서는 소인수분해의 유일성이 원소 수준에서 깨질 수 있는데, 에른스트 쿠머와 리하르트 데데킨트가 원소 대신 이 아이디얼을 기본 단위로 삼아 유일 소인수분해를 되살려 낸 이야기는 [`03_algebraic_number_theory`](../03_algebraic_number_theory/README.md)에서 본격적으로 다룬다.

### 2.2 체(Field)와 복소 자기동형군 $\mathrm{Aut}(\mathbb{C})$

가환환 $F$에서 $1 \neq 0$이고 **$0$을 제외한 모든 원소가 곱셈 역원을 가질 때**($F^\times = F \setminus \{0\}$), 즉 덧셈·뺄셈·곱셈·나눗셈 사칙연산이 완전히 자유로운 수 체계를 **체(Field)라** 부른다.

- 유리수체 $\mathbb{Q}$, 실수체 $\mathbb{R}$, 복소수체 $\mathbb{C}$는 무한히 많은 원소를 가진 체이다.
- 소수 $p$에 대하여 법 $p$의 나머지 환 $\mathbb{F}_p := \mathbb{Z}/p\mathbb{Z}$는 $0$ 아닌 원소 $1, 2, \dots, p - 1$이 모두 $p$와 서로소이므로 [`02`단원 정리 2.1(3)](./02_modular_arithmetic_and_primes.md)에 의해 전부 곱셈 역원을 갖는다. 따라서 $\mathbb{F}_p$는 원소가 $p$개인 **유한체(Finite field)를** 이룬다.

체 $F$에서 자기 자신으로 가는 일대일 대응 $\sigma : F \to F$가 덧셈과 곱셈을 모두 보존할 때($\sigma(x + y) = \sigma(x) + \sigma(y)$, $\sigma(xy) = \sigma(x)\sigma(y)$), $\sigma$를 체 $F$의 **자기동형사상(Field automorphism)이라** 부르며, 이들의 모임 $\mathrm{Aut}(F)$는 함수의 합성 아래 군을 이룬다.

주증명 제3.3절부터 제7장까지 거의 모든 크기 조건에는 **"모든 $\sigma \in \mathrm{Aut}(\mathbb{C})$에 대하여 $|\sigma(z)| \le e^c$"** 라는 문구가 따라붙는다. 왜 그냥 $|z| \le e^c$라고 하지 않고 모든 복소 자기동형사상 $\sigma \in \mathrm{Aut}(\mathbb{C})$를 다 확인하는 것일까?

1. 임의의 $\sigma \in \mathrm{Aut}(\mathbb{C})$는 $\sigma(0) = 0$, $\sigma(1) = 1$을 만족하므로, $1$을 반복해서 더하고 빼서 만든 모든 정수 $n \in \mathbb{Z}$와 그 나눗셈인 **모든 유리수 $q \in \mathbb{Q}$를 제자리에 그대로 고정한다**($\sigma(q) = q$).
2. 반면 유리수가 아닌 대수적 수들은 갈루아 켤레(Galois conjugate)로 이동할 수 있다. 가장 친숙한 예는 [`01`단원](./01_complex_plane_and_euler.md)의 켤레복소수 사상 $z \mapsto \bar{z}$ ($i \mapsto -i$)이다. 더 일반적으로 $\sigma \in \mathrm{Aut}(\mathbb{C})$는 $X^2 + d = 0$의 근 $\sqrt{-d}$를 $\pm\sqrt{-d}$로 보내고, $q_1$차 원시 단위근 $\zeta_{q_1}$을 다른 원시 단위근 $\zeta_{q_1}^k$ ($\gcd(k, q_1) = 1$)로 치환한다.
3. 따라서 어떤 대수적 수 $\alpha$에 대해 모든 $\sigma \in \mathrm{Aut}(\mathbb{C})$에서 $|\sigma(\alpha)|$가 유계라는 것은, **$\alpha$ 자신뿐만 아니라 $\alpha$의 모든 대수적 켤레 형제들의 복소수 크기를 한꺼번에 통제한다는** 뜻이다. 제3.3절 명제 3.3(1)에서 이 켤레들을 모두 곱해 유리수 노름 $q = N_{F/\mathbb{Q}}(\eta) \in \mathbb{Q}^\times$로 내려보낼 때 이 동시 통제가 핵심 열쇠로 쓰인다.

### 2.3 군환 $\mathbb{C}[\mathfrak{G}]$와 중심 멱등원(Central Idempotent) $e_0$

유한군 $\mathfrak{G}$가 어떤 복소 벡터공간 $V$ 위에 대칭 변환으로 작용하고 있다고 하자. 군의 원소들 $s \in \mathfrak{G}$를 기저처럼 삼아 복소수 계수 $c_s \in \mathbb{C}$를 붙여 만든 형식적 선형결합

$$
x = \sum_{s \in \mathfrak{G}} c_s s \qquad (c_s \in \mathbb{C})
$$

들의 모임을 **군환(Group algebra)** $\mathbb{C}[\mathfrak{G}]$라 부른다. 덧셈은 같은 원소 앞의 계수끼리 더하고, 곱셈은 분배법칙으로 전개한 뒤 군의 곱셈 규칙 $s \cdot t = st$를 적용한다.

군환 안에는 전체 공간 $V$에서 우리가 원하는 대칭 성질을 가진 부분공간만 칼같이 오려 내는 마법의 스위치 원소가 들어 있다. 제곱해도 자기 자신이 그대로 나오는 원소 $e_0 \in \mathbb{C}[\mathfrak{G}]$ ($e_0^2 = e_0$)를 **멱등원(Idempotent)이라** 하고, 여기에 더해 군의 모든 원소와 교환법칙($e_0 s = s e_0$, $\forall s \in \mathfrak{G}$)까지 만족하면 **중심 멱등원(Central idempotent)이라** 부른다.

가장 간단한 예를 들어 보자. 원소가 두 개인 군 $\mathfrak{G} = \{1, \tau\}$ ($\tau^2 = 1$, 예: 좌우 반사)의 군환 $\mathbb{C}[\mathfrak{G}]$에서 $e_+ := \frac{1 + \tau}{2}$를 제곱해 보면

$$
e_+^2 = \frac{1 + 2\tau + \tau^2}{4} = \frac{1 + 2\tau + 1}{4} = \frac{1 + \tau}{2} = e_+
$$

이므로 $e_+$는 중심 멱등원이다(마찬가지로 $e_- := 1 - e_+ = \frac{1 - \tau}{2}$도 멱등원이다). 임의의 함수에 $e_+$를 걸어 주면 짝함수(대칭 성분)만 살아남고 홀함수 성분은 즉시 $0$으로 지워진다.

**정리 3.4 (중심 멱등원에 의한 부분공간 사영과 보존)**
유한군 $\mathfrak{G}$가 선형으로 작용하는 복소 벡터공간 $V$와 중심 멱등원 $e_0 \in \mathbb{C}[\mathfrak{G}]$ ($e_0^2 = e_0$, $e_0 s = s e_0$)에 대하여 다음이 성립한다.
1. 임의의 벡터 $v \in V$는 $v = e_0 v + (1 - e_0)v$로 유일하게 쪼개지며, $V = e_0 V \oplus (1 - e_0)V$이다.
2. 치역 부분공간 $V_Y := e_0 V$에 속한 모든 원소 $w \in V_Y$에 대하여 $e_0 w = w$이다(즉, $e_0$는 $V_Y$ 위에서 항등사상이다).
3. 중심성($e_0 s = s e_0$)에 의해 모든 $s \in \mathfrak{G}$와 $v \in V$에 대하여 $s(e_0 v) = e_0(sv) \in V_Y$이므로, $\mathfrak{G}$의 작용은 부분공간 $V_Y$를 자기 자신 안으로 보존한다.

**증명.**
(1), (2) 임의의 $w = e_0 v \in e_0 V$에 $e_0$를 한 번 더 작용시키면 $e_0 w = e_0^2 v = e_0 v = w$이다. 만약 $u \in e_0 V \cap (1 - e_0)V$라면, $u \in e_0 V$이므로 $e_0 u = u$인 동시에 $u = (1 - e_0)v'$ 꼴이므로 $e_0 u = (e_0 - e_0^2)v' = 0$이어서 $u = 0$이다. 따라서 모든 $v = e_0 v + (1 - e_0)v$ 분해는 유일하며 직합 $V = e_0 V \oplus (1 - e_0)V$를 이룬다. (3)은 $s(e_0 v) = (s e_0)v = (e_0 s)v = e_0(sv) \in e_0 V$로 즉시 확인된다. $\square$

> **주증명 제4.1~4.2절 연결**: 주증명에서는 부정부호 유니타리 군 위의 전체 형식 공간에서 초첨점(Supercuspidal) 성질을 갖는 '좋은 형식(Good forms)'들만 추려 내기 위해 중심 멱등원 $e_0 \in \mathbb{C}[\mathfrak{G}]$를 작용시켜 목표 공간 $V_Y = e_0 V_{\mathrm{prin}}$를 정의한다. 그리고 제4.2절에서 사영 푸앵카레 사상을 $\mathcal{P}_s^{(0)}(\varphi) := |\mathfrak{G}| e_0 s(\mathcal{P}(c_{\mathrm{ss}}^{-1}\varphi))$로 정의할 때 앞에 군의 크기 $|\mathfrak{G}|$를 굳이 곱해 주는 이유도 방금 본 예시 $e_+ = \frac{1 + \tau}{2}$에서 힌트를 얻을 수 있다. 유한군 표현론에서 중심 멱등원의 계수 분모에는 항상 $|\mathfrak{G}|$의 약수만 나타나므로, $|\mathfrak{G}| e_0$를 곱해 주면 분모가 완전히 약분된 정수 계수 군환 원소가 되어 제5장에서 $p$-진 적분성(정수 격자 보존 성질)이 깨지지 않는다.

---

## 3. 비둘기집 원리와 구면 베렌트 구성의 핵심 트릭

### 3.1 비둘기집 원리(Pigeonhole Principle)

디리클레가 정수론에 본격 도입한 **비둘기집 원리(Pigeonhole principle)**(서랍 원리)는 고등학교 경우의 수에서도 친숙하다.

- **기본형**: $N$마리의 비둘기가 $M$개의 비둘기집에 나누어 들어갈 때 $N > M$이면, 적어도 하나의 집에는 $2$마리 이상의 비둘기가 들어간다.
- **평균값(밀도) 형태**: 유한집합 $X$의 원소들을 $M$개의 상자로 분류하면, 적어도 하나의 상자에는 $\frac{|X|}{M}$개 이상의 원소가 들어 있다(만약 모든 상자에 $\frac{|X|}{M}$개 미만으로 들어 있다면 전체 합이 $M \cdot \frac{|X|}{M} = |X|$보다 작아져 모순이기 때문이다).

비둘기집 원리는 구체적으로 몇 번 상자인지 일일이 지목하지 않고도 **원하는 성질을 만족하는 밀집된 부분집합이나 쌍이 반드시 존재함을** 단숨에 보증한다. 예를 들어 주증명 제3.2절 정리 3.1(3)에서는 유수(아이디얼 유군의 방 개수)가 $h_K$개일 때 서로 다른 소수 $h_K + 1$개를 뽑아 비둘기집 원리로 반드시 같은 방에 들어가는 두 소수 $p_i \neq p_j$를 찾아내어 주레벨 $M = p_i p_j$를 구성한다.

### 3.2 진법 전개의 마법: 합동식 $\equiv \pmod o$를 정확한 등식 $=$으로 격상하기

이제 이 단원의 클라이맥스로서, 1946년 펠릭스 베렌트(Felix Behrend)가 고안하고 [`main_proof` 제3.2절 정리 3.1 증명(1)](../../main_proof/README.md)의 첫 문단을 그대로 이루는 **구면 베렌트 구성(Spherical Behrend construction)을** 완전히 해부해 보자(수체 문맥에서의 추가 역할은 [`03_algebraic_number_theory/03`단원](../03_algebraic_number_theory/03_behrend_sets_and_siegel_walfisz.md)에서도 이어진다).

먼저 $10$진법의 원리를 일반화한 **$B$-진법 전개($B \ge 2$)를** 떠올려 보자. 각 자릿수 $d_l$이 $0 \le d_l \le B - 1$ 범위에 있을 때, $n$자리 $B$-진법 수 $\sum_{l=0}^{n-1} d_l B^l$의 최댓값은 모든 자리에 $B - 1$을 채웠을 때이므로 등비수열 합에 의해

$$
0 \le \sum_{l=0}^{n-1} d_l B^l \le (B - 1)\sum_{l=0}^{n-1} B^l = (B - 1)\cdot\frac{B^n - 1}{B - 1} = B^n - 1 < B^n
$$

이다. 그리고 $0 \le d_l, d'_l < B$인 두 진법 전개가 $\sum_{l=0}^{n-1} d_l B^l = \sum_{l=0}^{n-1} d'_l B^l$로 같으면, $B$로 나눈 나머지와 몫을 차례로 비교할 때 **모든 자릿수가 $d_l = d'_l$ ($0 \le l \le n - 1$)로 일치해야만** 한다(진법 표현의 유일성).

여기서 베렌트의 기발한 아이디어는 **자릿수 상한 $H$ 앞에 여유 배수 $L$을 곱해 밑을 $B = LH$로 크게 잡고, 법 $o$를 $(LH)^n \le o$가 되도록 더 크게 잡는 것이다.**

양의 정수 $n, H, L, o$가 $(LH)^n \le o$를 만족한다고 하자. 자릿수가 $0$ 이상 $H - 1$ 이하인 세 개의 $n$차원 정수 벡터 $u, v, w \in \{0, 1, \dots, H - 1\}^n$를 밑 $LH$로 전개하여 세 정수 $e_1, e_2, e_3 \in [0, o)$를 만든다.

$$
e_1 := \sum_{l=0}^{n-1} u_l (LH)^l, \qquad e_2 := \sum_{l=0}^{n-1} v_l (LH)^l, \qquad e_3 := \sum_{l=0}^{n-1} w_l (LH)^l
$$

만약 양의 정수 가중치 $\alpha, \alpha' > 0$ ($\alpha + \alpha' \le L$)에 대하여 법 $o$에서의 합동식

$$
(\alpha + \alpha')e_2 \equiv \alpha e_1 + \alpha' e_3 \pmod o
$$

가 성립하면 어떤 일이 벌어질까?
1. 각 자리 $l$의 새 계수를 살펴보면 $0 \le u_l, v_l, w_l \le H - 1$이고 $\alpha + \alpha' \le L$이므로
   $$
   0 \le (\alpha + \alpha')v_l \le L(H - 1) < LH, \qquad 0 \le \alpha u_l + \alpha' w_l \le (\alpha + \alpha')(H - 1) \le L(H - 1) < LH
   $$
   이다. 즉, **어느 한 자리에서도 받아올림(Carry)이 절대 발생하지 않는다.**
2. 따라서 좌변 $(\alpha + \alpha')e_2$와 우변 $\alpha e_1 + \alpha' e_3$는 둘 다 밑 $LH$에 대한 합법적인 $n$자리 수이며, 앞서 본 부등식에 의해 두 수 모두 $0$ 이상이고 $(LH)^n \le o$보다 **엄격히 작다.**
3. $0$ 이상 $o$ 미만인 두 정수가 법 $o$로 합동이면 두 수의 차이는 $o$보다 작은 $o$의 배수이므로 $0$일 수밖에 없다. 즉, 법 $o$ 합동식이 **정확한 정수 등식** $(\alpha + \alpha')e_2 = \alpha e_1 + \alpha' e_3$으로 격상(Upgrade)되며, 진법 표현의 유일성에 의해 모든 자리 $l \in \{0, \dots, n - 1\}$에서 동시에
   $$
   (\alpha + \alpha')v_l = \alpha u_l + \alpha' w_l
   $$
   이라는 완벽한 선형 등식이 성립한다.

### 3.3 구면 비둘기집 하계와 엄격 볼록성(3항 가중 등차수열 회피 증명)

이제 마지막 퍼즐 조각을 맞추자. 벡터 $u, v, w$를 아무렇게나 뽑지 않고 **똑같은 반지름을 가진 $n$차원 구면 위에서만** 뽑으면 어떻게 될까? 둥글게 휘어진 구면 위에는 일직선 위에 놓인 서로 다른 세 점이 절대 존재할 수 없다(구면의 엄격 볼록성). 이를 3.1절의 비둘기집 원리와 결합하면 주증명 제3.2절의 첫 번째 정리가 완성된다.

**정리 3.5 (구면 베렌트 집합의 밀도 하계와 가중 3항 관계 회피)**
양의 정수 $n, H, L, o \ge 1$이 $(LH)^n \le o$를 만족한다고 하자.
1. 격자 상자 $\{0, 1, \dots, H - 1\}^n$ 안에는 원소 개수가 적어도 $\frac{H^n}{n H^2}$ 이상이면서 모든 원소의 좌표 제곱합 $\sum_{l=0}^{n-1} v_l^2 = R$이 일정한 구면 부분집합 $\mathcal{S}_R$이 존재한다.
2. $\mathcal{S}_R$의 원소들을 밑 $LH$ 전개 $v \mapsto \sum_{l=0}^{n-1} v_l (LH)^l$로 대응시켜 얻은 부분집합 $S \subseteq [0, o)$는 $|S| = |\mathcal{S}_R| \ge \frac{H^n}{n H^2}$을 만족하며, 임의의 $e_1, e_2, e_3 \in S$와 양의 정수 $\alpha, \alpha' > 0$ ($\alpha + \alpha' \le L$)에 대하여
   $$
   (\alpha + \alpha')e_2 \equiv \alpha e_1 + \alpha' e_3 \pmod o \implies e_1 = e_2 = e_3
   $$
   가 성립한다(특히 $\alpha = \alpha' = 1$, $L \ge 2$를 넣으면 $2e_2 \equiv e_1 + e_3 \pmod o \implies e_1 = e_2 = e_3$이므로 자명하지 않은 3항 등차수열을 단 하나도 포함하지 않는다).

**증명.**
(1) 상자 $\{0, 1, \dots, H - 1\}^n$의 전체 격자점(비둘기) 개수는 $H^n$개이다. 각 격자점 $v = (v_0, \dots, v_{n-1})$에 대하여 좌표 제곱합 $\|v\|^2 := \sum_{l=0}^{n-1} v_l^2$을 계산하면, $0 \le v_l \le H - 1$이므로
$$
0 \le \sum_{l=0}^{n-1} v_l^2 \le n(H - 1)^2 \le n H^2 - 1
$$
이다($H \ge 1, n \ge 1$일 때 $(H - 1)^2 \le H^2 - 1$이 항상 성립한다). 즉, 가능한 제곱합 정수값(비둘기집)은 $0$부터 $nH^2 - 1$까지 많아야 $nH^2$개뿐이다. 따라서 3.1절의 비둘기집 원리에 의해 적어도 하나의 정수 $R$이 존재하여 $|\mathcal{S}_R| \ge \frac{H^n}{n H^2}$개의 벡터가 같은 구면 $\sum_{l=0}^{n-1} v_l^2 = R$ 위에 놓인다.
(2) 진법 전개의 유일성에 의해 사상 $v \mapsto \sum_{l=0}^{n-1} v_l (LH)^l$은 단사이므로 $|S| = |\mathcal{S}_R| \ge \frac{H^n}{n H^2}$이다. 이제 $e_1, e_2, e_3 \in S$(대응하는 구면 벡터 $u, v, w \in \mathcal{S}_R$)가 $(\alpha + \alpha')e_2 \equiv \alpha e_1 + \alpha' e_3 \pmod o$를 만족한다고 하자. 3.2절에서 증명했듯 받아올림이 없고 $(LH)^n \le o$이므로 모든 자리 $0 \le l \le n - 1$에서 $(\alpha + \alpha')v_l = \alpha u_l + \alpha' w_l$이다.
이제 각 자리 $l$에서 다음 이차식 전개 항등식을 직접 확인하자.
$$
\begin{aligned}
(\alpha + \alpha')\big(\alpha u_l^2 + \alpha' w_l^2\big) - \big((\alpha + \alpha')v_l\big)^2
&= (\alpha + \alpha')\big(\alpha u_l^2 + \alpha' w_l^2\big) - (\alpha u_l + \alpha' w_l)^2 \\
&= \big(\alpha^2 u_l^2 + \alpha\alpha' u_l^2 + \alpha\alpha' w_l^2 + (\alpha')^2 w_l^2\big) - \big(\alpha^2 u_l^2 + 2\alpha\alpha' u_l w_l + (\alpha')^2 w_l^2\big) \\
&= \alpha\alpha'(u_l - w_l)^2
\end{aligned}
$$
양변을 $l = 0$부터 $n - 1$까지 모두 더하고, 세 벡터 $u, v, w$가 모두 똑같은 반지름 제곱 $\sum_l u_l^2 = \sum_l v_l^2 = \sum_l w_l^2 = R$을 갖는다는 사실을 대입하면
$$
\sum_{l=0}^{n-1} \alpha\alpha'(u_l - w_l)^2 = (\alpha + \alpha')(\alpha R + \alpha' R) - (\alpha + \alpha')^2 R = (\alpha + \alpha')^2 R - (\alpha + \alpha')^2 R = 0
$$
이 된다. $\alpha > 0$, $\alpha' > 0$이고 실수의 제곱 $(u_l - w_l)^2 \ge 0$들의 합이 $0$이므로, 모든 $l$에 대하여 $u_l = w_l$이어야 한다. 이를 $(\alpha + \alpha')v_l = \alpha u_l + \alpha' w_l$에 넣으면 $v_l = u_l$도 성립하여 $u = v = w$, 즉 $e_1 = e_2 = e_3$이 증명된다. $\square$

방금 읽은 정리 3.5의 증명 수식은 원문 `GRH_Proof_EN.tex` 제3.2절 정리 3.1 증명 첫 단락을 글자 하나 바꾸지 않고 그대로 풀어쓴 것이다. 고등학교 다항식 전개와 비둘기집 원리만으로도 최전선 연구 논문의 핵심 구성을 바닥부터 완벽히 이해할 수 있음을 직접 확인하였다.

![구면 베렌트 구성의 엄격 볼록성과 무받아올림 진법 전개](../../img/00_bridge/03_spherical_behrend.png)

> **그림 3.2**: 구면 베렌트 구성(정리 3.5)을 지탱하는 두 가지 원리. (a) 격자 상자 $\{0, \dots, 5\}^2$에서 구면 껍질 $v_0^2 + v_1^2 = 25$ 위의 서로 다른 두 점 $u = (0, 5)$와 $w = (4, 3)$을 이으면, 그 중점 $v = (2, 4)$는 $\|v\|^2 = 20 < 25$가 되어 구면 안쪽으로 빠져나가므로 구면 집합 $\mathcal{S}_{25}$ 안에서는 자명하지 않은 등차수열이 절대 생길 수 없다. (b) 밑을 $B = LH$로 넓게 잡으면 가중합 $\alpha u_l + \alpha' w_l$ ($\alpha + \alpha' \le L$)이 상한 $L(H - 1) < LH$ 아래에 머물러 이웃 자리로의 받아올림(Carry)이 차단되고, $(LH)^n \le o$ 조건에 의해 법 $o$ 합동식이 자리별 정확한 정수 등식으로 격상된다.

이제 `00_bridge`의 마지막 단원인 [`04_linear_algebra_and_hermitian_spaces.md`](./04_linear_algebra_and_hermitian_spaces.md)로 건너가, 주증명 제3장과 제4장의 부피 부등식을 지탱하는 복소 에르미트 내적공간과 그람 행렬식을 살펴보자.
