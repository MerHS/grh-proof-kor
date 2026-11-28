# 04. 선형대수학 핵심과 복소 에르미트 공간·행렬식 부등식

> **상위 목차**: [`textbook/00_bridge/`](./README.md) | **이전 단원**: [`03_sets_groups_rings_fields.md`](./03_sets_groups_rings_fields.md) | **다음 파트**: [`01_complex_analysis/`](../01_complex_analysis/README.md)

## 단원 개요

고등학교 기하와 벡터에서는 2차원 평면이나 3차원 공간 위의 화살표 벡터 $\vec{u}, \vec{v}$를 더하고 실수배하며, 내적 $\vec{u} \cdot \vec{v}$로 길이와 각도를 재고 평행사변형의 넓이나 평행육면체의 부피를 구한다. 대학 선형대수학은 이 기하학적 직관을 **임의의 유한차원 복소수 공간으로** 그대로 확장한다.

주증명 제3장부터 제7장까지 등장하는 모든 대수적 보형 형식(Modular form)들은 **유한차원 복소 내적공간 $V$ 안에 사는 벡터로** 다루어진다. 특히 제3장과 제4장이 주 부등식 $m \cdot \mathrm{rem} \le f a \log^5 b$를 이끌어 내는 결정적 순간은 "$n$개의 짧은 벡터들이 만드는 평행육면체의 부피는 각 변의 길이들의 곱을 절대 넘을 수 없다"는 **아다마르(Hadamard)·피셔(Fischer) 행렬식 부등식** 위에서 작동한다. 본 단원에서는 기저와 차원, 복소 에르미트 내적공간과 정부호·부정부호 부호수, 그리고 그람 행렬식과 부피 부등식까지 주증명의 기하학적 엔진을 완성한다.

---

## 1. 벡터공간, 기저와 차원, 선형사상의 치역과 여차원

### 1.1 화살표를 넘어선 복소 벡터공간: 생성, 선형독립, 기저, 차원

집합 $V$의 원소들 사이에 덧셈 $u + v$와 복소수 상수배(스칼라배) $c v$ ($c \in \mathbb{C}$)가 정의되어 교환·결합·분배법칙을 자연스럽게 만족할 때, $V$를 **복소 벡터공간(Complex vector space)이라** 부른다. $\mathbb{C}^d = \{(z_1, \dots, z_d)^\top : z_j \in \mathbb{C}\}$ 같은 열벡터뿐만 아니라, 유한집합이나 대수군 위에서 정의된 복소수 값 함수들의 모임(주증명의 보형 형식 공간 $V_X, V_Y$)도 함수끼리 더하고 복소수를 곱할 수 있으므로 훌륭한 복소 벡터공간이 된다.

벡터공간을 다루는 다섯 가지 핵심 어휘를 정리하자.
1. **선형결합(Linear combination)** 및 **생성 공간(Span)**: 부분집합 $S \subseteq V$에서 유한 개의 벡터 $v_1, \dots, v_k \in S$를 뽑아 복소수 계수를 곱해 더한 식 $c_1 v_1 + \dots + c_k v_k$ ($c_i \in \mathbb{C}$)를 선형결합이라 한다. $S$의 모든 가능한 선형결합을 모아 놓은 부분공간을 $\mathrm{span}_{\mathbb{C}}(S)$라 쓴다(공집합의 생성 공간은 영벡터만 있는 $\{0\}$이다).
2. **선형독립(Linearly independent)**: 벡터 튜플 $(y_1, \dots, y_n)$에서 선형결합이 영벡터가 되는 경우($c_1 y_1 + \dots + c_n y_n = 0$)가 오직 모든 계수가 $0$일 때($c_1 = \dots = c_n = 0$)뿐이면, 이 벡터들은 서로 선형독립이라 한다. 즉, 어느 벡터도 나머지 벡터들의 조합으로 중복 표현되지 않고 새로운 방향을 개척한다는 뜻이다.
3. **기저(Basis)와 차원(Dimension)**: 선형독립이면서 동시에 공간 전체 $V$를 생성하는($\mathrm{span}_{\mathbb{C}}\{w_1, \dots, w_d\} = V$) 벡터 튜플 $w = (w_1, \dots, w_d)$를 $V$의 **기저라** 한다. 한 벡터공간의 어떤 기저를 택하든 기저 벡터의 개수 $d$는 항상 똑같은 불변량이며, 이를 $V$의 복소 **차원** $\dim_{\mathbb{C}} V := d$라 부른다.
4. **부분공간들의 합공간($\bigvee_{s \in S} W_s$)**: 여러 부분공간 $W_s \subseteq V$ ($s \in S$)들을 모두 포함하는 가장 작은 부분공간, 즉 합집합이 생성하는 공간 $\mathrm{span}_{\mathbb{C}}\!\left(\bigcup_{s \in S} W_s\right) = \sum_{s \in S} W_s$를 주증명 제4장과 제6장에서는 격자 합 기호를 빌려 $\bigvee_{s \in S} W_s$로 표기한다.
5. **여차원(Codimension)**: 유한차원 공간 $V$ 안의 부분공간 $W \subseteq V$가 전체 차원에서 얼마나 모자라는지를 나타내는 차이 $\dim_{\mathbb{C}} V - \dim_{\mathbb{C}} W$를 $V$에서 $W$의 **여차원이라** 부른다. 예를 들어 3차원 공간 안의 평면(2차원)은 여차원이 $3 - 2 = 1$이다.

### 1.2 생성 집합에서의 기저 추출과 기저 보완 정리

주증명 제4.3절 정리 4.2 증명과 제7.4절 정리 C 증명에서 쓰이는 기본 기저 조작 정리를 확인하자.

**정리 4.1 (생성 집합에서의 기저 추출 및 기저 보완 정리)**
유한차원 복소 벡터공간 $V$ ($\dim_{\mathbb{C}} V = d$)에 대하여 다음이 성립한다.
1. **선형사상과 생성 공간 보존**: 선형사상 $T : U \to V$ ($T(au + bv) = aT(u) + bT(v)$)와 부분집합 $A_0 \subseteq U$에 대하여 $\mathrm{span}_{\mathbb{C}}(A_0) = U$이면, 상 집합 $T(A_0)$가 생성하는 공간은 정확히 $T$의 치역 $\mathrm{range}(T) := T(U)$와 같다: $\mathrm{span}_{\mathbb{C}}(T(A_0)) = \mathrm{range}(T)$.
2. **생성 집합에서 기저 뽑기**: 유한차원 부분공간 $W = \mathrm{span}_{\mathbb{C}}(A) \subseteq V$ ($n := \dim_{\mathbb{C}} W$)에 대하여, 새로운 벡터를 밖에서 만들 필요 없이 **원래 생성 집합 $A$의 원소들만으로 이루어진** $W$의 기저 $(y_1, \dots, y_n)$ ($y_i \in A$)을 항상 추출할 수 있다.
3. **기저 보완 정리(Basis extension theorem)**: $V$ 안의 임의의 선형독립 튜플 $(y_1, \dots, y_n)$ ($n \le d$)에 대하여, 부족한 여차원 개수 $n' := d - n$만큼의 보조 벡터 $z_1, \dots, z_{n'} \in V$를 보충하여 전체 공간 $V$의 완비 기저 $w = (y_1, \dots, y_n, z_1, \dots, z_{n'})$을 만들 수 있다.

**증명.**
(1) 선형성에 의해 $\sum c_i T(a_i) = T(\sum c_i a_i)$이므로 $\mathrm{span}_{\mathbb{C}}(T(A_0)) = T(\mathrm{span}_{\mathbb{C}}(A_0)) = T(U) = \mathrm{range}(T)$이다.
(2) $W = \{0\}$이면 빈 튜플($n = 0$)이 기저이다. $W \neq \{0\}$이면 $0 \neq y_1 \in A$를 뽑는다. 이미 뽑은 선형독립 원소들 $\{y_1, \dots, y_k\} \subseteq A$가 아직 $W$ 전체를 생성하지 못한다면, $A$ 전체가 $\mathrm{span}\{y_1, \dots, y_k\}$ 안에 들어갈 수 없으므로(만약 다 들어간다면 $\mathrm{span}(A) = W$도 그 안에 들어가 버리므로) $y_{k+1} \in A \setminus \mathrm{span}\{y_1, \dots, y_k\}$가 존재한다. 그러면 $(y_1, \dots, y_{k+1})$은 여전히 선형독립이다. 선형독립 튜플의 길이는 $\dim_{\mathbb{C}} W = n$을 넘을 수 없으므로 정확히 $n$단계 만에 멈추어 $W$의 기저를 이룬다.
(3) 역시 $(y_1, \dots, y_n)$이 아직 $V$ 전체를 생성하지 못하는 동안 $V$에서 기존 생성 공간 바깥의 원소 $z_1, \dots, z_{n'}$를 하나씩 추가하면 정확히 $n + n' = d$개에서 $V$의 기저가 완성된다. $\square$

> **주증명 제4.3절 연결**: 정리 4.2 증명(2)~(3)에서 정리 A(1)은 짧은 적분 형식들의 모임 $\mathrm{short}$가 $\mathrm{span}_{\mathbb{C}}(\mathrm{short}) = V_X^{\mathrm{ram}}$을 만족함을 알려 준다. 그러면 정리 4.1(1)에 의해 합집합 $\bigcup_{s \in S} \mathcal{P}_s(\mathrm{short})$가 생성하는 공간은 $\bigvee_{s \in S} \mathrm{range}(\mathcal{P}_s)$와 같고, 정리 4.1(2)에 의해 **모든 원소가 짧은 상 $\mathcal{P}_s(\mathrm{short})$에 속하는 선형독립 기저 $y = (y_1, \dots, y_n)$을** 그대로 뽑아낼 수 있다.

### 1.3 차원 정리와 연산자 곱의 치역 여차원 부등식

선형사상 $T : V \to W$에 대하여 영벡터로 가는 원소들의 부분공간을 **핵(Kernel)** $\ker T := \{v \in V : Tv = 0\}$라 하고, 화살표가 도달하는 부분공간을 **치역(Range 또는 Image)** $\mathrm{im}\, T = \mathrm{range}(T) := \{Tv : v \in V\}$라 한다. 선형대수학의 기본 정리인 **차원 정리(Rank-nullity theorem)는** 유한차원 공간 $V$에서 출발 공간의 차원이 '죽는 차원(핵)'과 '살아남는 차원(치역)'의 합으로 정확히 보존됨을 말해 준다.

$$
\dim_{\mathbb{C}} V = \dim_{\mathbb{C}}(\ker T) + \dim_{\mathbb{C}}(\mathrm{im}\, T)
$$

즉, 자기 자신으로 가는 선형연산자 $T : V \to V$의 치역 여차원 $\dim_{\mathbb{C}} V - \dim_{\mathbb{C}}(\mathrm{im}\, T)$는 정확히 핵 차원 $\dim_{\mathbb{C}}(\ker T)$와 같다. 여러 개의 연산자를 연달아 합성했을 때 치역이 얼마나 줄어들 수 있는지 계산해 보자.

**정리 4.2 (연산자 합성의 핵 차원 및 치역 여차원 부등식)**
유한차원 복소 벡터공간 $V$ 위의 선형연산자들 $T_1, T_2, \dots, T_f : V \to V$에 대하여 합성 연산자 $T := T_1 T_2 \cdots T_f$는 다음 부등식을 만족한다.

$$
\dim_{\mathbb{C}} V - \dim_{\mathbb{C}}(\mathrm{im}\, T) = \dim_{\mathbb{C}}(\ker T) \le \sum_{w=1}^{f} \dim_{\mathbb{C}}(\ker T_w)
$$

**증명.**
먼저 두 연산자의 합성 $AB$ ($A, B : V \to V$)를 보자. 벡터 $x \in \ker(AB)$는 정의상 $A(Bx) = 0$, 즉 $Bx \in \ker A$를 만족한다. 따라서 부분공간 $\ker(AB)$에 제한한 선형사상 $\widetilde{B} : \ker(AB) \to \ker A$, $\widetilde{B}(x) := Bx$가 잘 정의된다. $\widetilde{B}$의 핵은 $\{x \in \ker(AB) : Bx = 0\} = \ker B$이고, 치역 $\mathrm{im}\,\widetilde{B}$는 $\ker A$의 부분공간이므로 $\dim_{\mathbb{C}}(\mathrm{im}\,\widetilde{B}) \le \dim_{\mathbb{C}}(\ker A)$이다. $\widetilde{B}$에 차원 정리를 적용하면
$$
\dim_{\mathbb{C}}\big(\ker(AB)\big) = \dim_{\mathbb{C}}(\ker\widetilde{B}) + \dim_{\mathbb{C}}(\mathrm{im}\,\widetilde{B}) \le \dim_{\mathbb{C}}(\ker B) + \dim_{\mathbb{C}}(\ker A)
$$
이다. 이를 $f$개의 연산자 곱 $T_1 \cdots T_f$에 귀납적으로 적용하면 $\dim_{\mathbb{C}}(\ker T) \le \sum_{w=1}^{f} \dim_{\mathbb{C}}(\ker T_w)$를 얻고, 왼쪽 등식은 $T : V \to V$ 자체에 대한 차원 정리이다. $\square$

주증명 제5.4절 명제 5.6(1) 증명을 보면, 분기 부분공간이 $V_X^{\mathrm{ram}} = \mathrm{im}\prod_{w=1}^{f}(1 - z_w)$로 주어지고 각 인자의 핵 차원이 $\dim_{\mathbb{C}}\ker(1 - z_w) \le \frac{1}{N - 1} D_X$ ($D_X = \dim_{\mathbb{C}} V_X$)로 눌린다. 정리 4.2를 바로 대입하면 왜 $D_X - \dim_{\mathbb{C}} V_X^{\mathrm{ram}} \le \frac{f}{N - 1} D_X \le b^{-8} D_X$가 성립하여 분기 부분공간이 전체 공간 차원의 거의 $100\%$를 차지하는지 단번에 확인된다.

---

## 2. 복소 에르미트 내적공간과 정부호·부정부호 부호수

### 2.1 왜 복소 벡터의 내적에는 켤레복소수가 들어가는가?

실수 열벡터 $x = (x_1, x_2)^\top \in \mathbb{R}^2$의 길이 제곱은 표준 내적 $x^\top x = x_1^2 + x_2^2$으로 구한다. 만약 복소수 열벡터 $u = (u_1, u_2)^\top \in \mathbb{C}^2$에도 켤레복소수 없이 똑같이 $u_1^2 + u_2^2$을 쓰면 어떤 참사가 일어날까? 영벡터가 아닌 $u = (1, i)^\top \neq 0$을 대입하는 순간 $1^2 + i^2 = 1 - 1 = 0$이 되어, **영벡터도 아닌데 길이가 $0$이거나 제곱이 음수가 되는 모순이** 발생한다.

[`01`단원 1.3절](./01_complex_plane_and_euler.md)에서 복소수 $z$의 크기 제곱이 $z^2$이 아니라 $\bar{z} z = |z|^2 \ge 0$이었음을 떠올려 보자. 복소 열벡터(또는 일반 행렬 $A$)의 모든 성분에 켤레복소수를 취하면서 동시에 행과 열을 뒤집는(전치, Transpose) 연산을 **켤레전치(Conjugate transpose)** 또는 에르미트 전치라 부르고 별표 기호 $A^* := \overline{A}^\top$로 표기한다. 예를 들어 열벡터 $u = (u_1, \dots, u_d)^\top$에 대하여 $u^* = (\bar{u}_1, \dots, \bar{u}_d)$는 행벡터이며,

$$
u^* u = \sum_{j=1}^{d} \bar{u}_j u_j = \sum_{j=1}^{d} |u_j|^2 \ge 0
$$

은 $u = 0$일 때를 제외하고 항상 엄격한 양수가 된다.

### 2.2 에르미트 형식과 부호수 $(p, q)$: 구면(정부호) 대 쌍곡면(부정부호)

정사각 복소행렬 $G \in M_d(\mathbb{C})$가 켤레전치를 취해도 자기 자신과 같을 때, 즉

$$
G^* = G \qquad \big(\forall i, j,\; G_{ji} = \overline{G_{ij}}\big)
$$

를 만족할 때 $G$를 **에르미트 행렬(Hermitian matrix)이라** 한다(실수 대칭행렬의 정확한 복소수 확장이다). 에르미트 행렬 $G$는 복소 벡터쌍 $u, v \in \mathbb{C}^d$에 대하여 **에르미트 형식(Hermitian form)**

$$
\langle u, v \rangle_G := u^* G v = \sum_{i,j=1}^{d} \bar{u}_i G_{ij} v_j
$$

를 정의한다.

> **선형성 부호 관례 (왼쪽 반선형 · 오른쪽 선형)**: 본 프로젝트와 원문 `GRH_Proof_EN.tex`(제3.3절 등)에서는 물리학 및 보형 형식 이론의 표준 관례에 따라 $\langle u, v \rangle = u^* G v$로 정의하므로, **첫 번째(왼쪽) 변수에서는 켤레복소수가 튀어나오는 반선형**($\langle cu, v \rangle = \bar{c}\langle u, v \rangle$)이고 **두 번째(오른쪽) 변수에서는 그대로 나오는 선형**($\langle u, cv \rangle = c\langle u, v \rangle$)이다. 또한 $\langle v, u \rangle = \overline{\langle u, v \rangle}$이므로 자기 자신과의 내적 $\langle u, u \rangle = \overline{\langle u, u \rangle} \in \mathbb{R}$은 항상 **실수값을** 갖는다.

선형대수학의 스펙트럼 정리와 **실베스터 관성 법칙(Sylvester's law of inertia)에** 따르면, 비퇴화($\det G \neq 0$) 에르미트 행렬 $G$는 적당한 기저 변환 아래 대각행렬 $\mathrm{diag}(+1, \dots, +1, -1, \dots, -1)$로 표준화되며, 이때 $+1$의 개수 $p$와 $-1$의 개수 $q$ ($p + q = d$)는 기저 선택에 무관한 공간 고유의 불변량이다. 이 순서쌍 $(p, q)$를 에르미트 공간의 **부호수(Signature)라** 부르며, 기하학적 성질이 극명하게 다른 두 세계로 나뉜다.

1. **완전 정부호 / 양정부호(Totally definite / Positive definite, 부호수 $(d, 0)$)**:
   영벡터가 아닌 모든 $u \neq 0$에 대하여 $\langle u, u \rangle > 0$이다(표준형 $|u_1|^2 + \dots + |u_d|^2$). 이 공간에서 거리 제곱이 일정한 집합 $\langle u, u \rangle = R$은 유계이고 닫힌 **구면(Sphere)이므로**, 그 위에 놓인 정수 격자점의 개수가 항상 **유한 개이며** 대칭군(유니타리 군 $U(X_j)$)도 콤팩트하여 다루기가 매우 좋다. 이때의 에르미트 형식을 **복소 내적(Complex inner product)이라** 부르고 노름(길이)을 $\|u\| := \sqrt{\langle u, u \rangle} \ge 0$로 정의한다.
2. **부정부호(Indefinite, 부호수 $(p, q)$, $p > 0, q > 0$)**:
   양의 방향과 음의 방향이 섞여 있어(예: $|u_1|^2 - |u_2|^2$), 영벡터가 아닌데도 $\langle u, u \rangle = 0$이 되는 **등방 벡터(Isotropic vector)**(예: $(1, 1)^\top$)가 존재하고, $\langle u, u \rangle = R$을 만족하는 점들이 쌍곡면(Hyperboloid)을 따라 무한히 멀리 뻗어 나간다.

[`main_proof` 제3.1절과 제5.2절](../../main_proof/README.md)에 등장하는 두 공간 사슬 $X_0 \to \dots \to X_m$과 $Y_0 \to \dots \to Y_m$의 역할 분담이 바로 여기에 있다. 부정부호 공간 $Y_0$ 위에서는 스펙트럼 해석과 푸앵카레 급수 덮개(정리 B)가 잘 작동하는 반면, 완전 정부호 공간 사슬 $X_0 \to \dots \to X_m$ 위에서는 합이 유한해져 정밀한 $p$-진 가분성 계산(정리 A)이 가능하며, 반복 시소 항등식(정리 5.3)이 이 두 세계를 하나로 이어 준다.

![완전 정부호 구면과 부정부호 쌍곡면의 격자점 기하학 비교](../../img/00_bridge/04_definite_vs_indefinite.png)

> **그림 4.1**: 실수 단면 위에서 비교한 정부호 공간과 부정부호 공간의 기하학. (a) 완전 정부호 형식 $x_1^2 + x_2^2 = 5$는 유계이고 닫힌 구면을 이루어 그 위에 놓인 정수 격자점이 유한 개($8$개)뿐이므로 유한 합과 $p$-진 가분성 추적(주증명 $X_j$ 사슬)이 가능하다. (b) 부정부호 형식 $x_1^2 - x_2^2$에는 영벡터가 아닌데도 노름 제곱이 $0$이 되는 등방 격자점(예: $(1, 1)^\top$)이 등방 원뿔 $x_1 = \pm x_2$를 따라 무수히 놓여 있고, 등고선 $x_1^2 - x_2^2 = 3$ 역시 비콤팩트 쌍곡면을 따라 무한히 뻗어 나간다(주증명 $Y_j$ 사슬).

### 2.3 코시-슈바르츠 부등식, 평행사변형 법칙, 수반 연산자와 직교 사영

양정부호 복소 내적공간 $(V, \langle \cdot, \cdot \rangle)$에서 성립하는 네 가지 필수 도구를 확인하자.

**정리 4.3 (코시-슈바르츠 부등식, 평행사변형 법칙, 수반 연산자와 피타고라스 부등식)**
유한차원 복소 내적공간 $(V, \langle \cdot, \cdot \rangle)$의 임의의 벡터 $u, v \in V$에 대하여 다음이 성립한다.
1. **코시-슈바르츠 부등식(Cauchy–Schwarz inequality)**:
   $$
   |\langle u, v \rangle|^2 \le \|u\|^2 \|v\|^2
   $$
   (등호는 $u$와 $v$ 중 하나가 다른 하나의 상수배일 때만 성립한다.)
2. **평행사변형 법칙(Parallelogram law)과 차의 노름 상계**:
   $$
   \|u - v\|^2 + \|u + v\|^2 = 2\|u\|^2 + 2\|v\|^2, \qquad \|u - v\|^2 \le 2\|u\|^2 + 2\|v\|^2
   $$
   특히 선형연산자 $z_w : V \to V$가 길이를 보존하는 등거리 변환($\|z_w u\| = \|u\|$)이면 $\|(1 - z_w)u\|^2 \le 4\|u\|^2$이다.
3. **수반 연산자(Adjoint operator)**: 두 복소 내적공간 사이의 선형사상 $\Theta : V \to S$에 대하여, 모든 $v \in V, w \in S$에서
   $$
   \langle \Theta v, w \rangle_S = \langle v, \Theta^* w \rangle_V
   $$
   를 만족하는 유일한 선형사상 $\Theta^* : S \to V$가 존재한다(표준 직교기저에서 $\Theta$의 행렬이 $A$이면 $\Theta^*$의 행렬은 켤레전치 $A^*$이다).
4. **직교 사영(Orthogonal projection)과 피타고라스 부등식**: 부분공간 $Z \subseteq V$에 대하여 모든 $v \in V$는 $v = \mathrm{pr}_Z v + v^\perp$ ($\mathrm{pr}_Z v \in Z$, 모든 $z \in Z$에 대해 $\langle z, v^\perp \rangle = 0$)로 유일하게 직교 분해되며,
   $$
   \|v\|^2 = \|\mathrm{pr}_Z v\|^2 + \|v^\perp\|^2 \ge \|\mathrm{pr}_Z v\|^2
   $$
   가 성립한다.

**증명.**
(1) $v = 0$이면 양변이 $0$으로 같다. $v \neq 0$일 때 실수배가 아닌 복소수 상수 $t := \frac{\langle v, u \rangle}{\|v\|^2}$를 택하여 $0 \le \|u - tv\|^2 = \langle u - tv, u - tv \rangle$를 전개하면(왼쪽 반선형·오른쪽 선형에 유의하자)
$$
\begin{aligned}
0 \le \|u - tv\|^2 &= \|u\|^2 - t\langle u, v \rangle - \bar{t}\langle v, u \rangle + |t|^2 \|v\|^2 \\
&= \|u\|^2 - \frac{|\langle u, v \rangle|^2}{\|v\|^2} - \frac{|\langle u, v \rangle|^2}{\|v\|^2} + \frac{|\langle u, v \rangle|^2}{\|v\|^4}\|v\|^2 = \|u\|^2 - \frac{|\langle u, v \rangle|^2}{\|v\|^2}
\end{aligned}
$$
이므로 양변에 $\|v\|^2 > 0$을 곱하면 $|\langle u, v \rangle|^2 \le \|u\|^2 \|v\|^2$이다.
(2) $\|u \pm v\|^2 = \|u\|^2 \pm 2\mathrm{Re}\,\langle u, v \rangle + \|v\|^2$의 두 식을 변변 더하면 교차항 $\pm 2\mathrm{Re}\,\langle u, v \rangle$가 정확히 상쇄되어 평행사변형 법칙을 얻는다. 여기서 $\|u + v\|^2 \ge 0$을 버리면 $\|u - v\|^2 \le 2\|u\|^2 + 2\|v\|^2$이고, $v = z_w u$ ($\|z_w u\| = \|u\|$)를 대입하면 $\|(1 - z_w)u\|^2 \le 2\|u\|^2 + 2\|u\|^2 = 4\|u\|^2$이다(주증명 제5.4절 명제 5.6(1)에서 $f$개의 인자 $\prod_{w=1}^f (1 - z_w)$를 거칠 때 노름 제곱이 최대 $4^f$배 증폭된다는 계산이 바로 이 부등식을 $f$번 반복한 결과이다).
(3), (4) 그람-슈미트 정규직교화(Gram–Schmidt process)로 정규직교기저를 잡으면 $\Theta^*$는 켤레전치 행렬 $A^*$로 즉시 구성되며, $Z$의 정규직교기저 $e_1, \dots, e_r$에 대해 $\mathrm{pr}_Z v := \sum_{j=1}^r \langle e_j, v \rangle e_j$로 두면 $v^\perp := v - \mathrm{pr}_Z v$가 $Z$와 수직이 되어 $\langle \mathrm{pr}_Z v, v^\perp \rangle = 0$으로부터 $\|v\|^2 = \|\mathrm{pr}_Z v\|^2 + \|v^\perp\|^2 \ge \|\mathrm{pr}_Z v\|^2$를 얻는다. $\square$

---

## 3. 그람 행렬식과 아다마르·피셔 부등식

### 3.1 행렬식 $\det A$의 기하학적 의미와 기본 법칙

$2 \times 2$ 실수 행렬 $\begin{pmatrix} a & b \\ c & d \end{pmatrix}$의 행렬식 $ad - bc$는 두 열벡터가 만드는 평행사변형의 부호 있는 넓이이고, $3 \times 3$ 행렬식은 평행육면체의 부호 있는 부피이다. 일반 $d \times d$ 정사각 복소행렬 $A \in M_d(\mathbb{C})$의 **행렬식(Determinant)** $\det A \in \mathbb{C}$ 역시 $d$차원 부피 측정기로서 다음 세 가지 대수 법칙으로 완전히 특징지어진다.

1. **다중선형성(Multilinearity)과 기본 행·열 연산**: 한 행(또는 한 열)에 상수 $\lambda$를 곱하면 행렬식도 $\lambda$배가 된다(따라서 $d$개 열 전체에 $\lambda$를 곱한 $\lambda A$의 행렬식은 $\det(\lambda A) = \lambda^d \det A$이다). 또한 **한 열의 상수배를 다른 열에 더해도 밑변과 높이가 유지되므로 행렬식은 전혀 변하지 않는다.**
   - *주증명 미리 보기*: 제3.3절 명제 3.2(3) 증명에서 단위행렬 $I_n$의 $p$번째 열 대각 성분을 $a$로 바꾸고 나머지 행 성분을 $-c_i$로 바꾼 행렬 $m$이 왜 $\det m = a$를 만족하는지 보자. $p$번째 열을 기준으로 여인수 전개(또는 행 교환)를 하면 삼각행렬 구조에 의해 대각 성분들의 곱 $1 \cdots 1 \cdot a \cdot 1 \cdots 1 = a$가 바로 나오는 것이다.
2. **곱셈 보존 성질(Multiplicativity)**: 두 $d \times d$ 행렬 $A, B$에 대하여 $\det(AB) = \det(A)\det(B)$이며, 켤레전치에 대해서는 $\det(A^*) = \overline{\det(A)}$이다.
3. **가역성 판정**: $\det A \neq 0 \iff A$의 역행렬 $A^{-1}$이 존재한다 $\iff A$의 $d$개 열벡터들이 선형독립이다.

### 3.2 그람 행렬과 그람 행렬식(Gram Determinant): 평행육면체 부피의 제곱

만약 우리가 $100$차원 공간 $S$ 안에 놓인 $3$개의 벡터 $w_1, w_2, w_3$이 만드는 $3$차원 평행육면체의 부피를 재고 싶다면 어떻게 해야 할까? $100 \times 3$ 행렬은 정사각 행렬이 아니어서 $\det$를 바로 취할 수 없다.

고등학교 기하에서 두 실수 벡터 $w_1, w_2$가 이루는 각이 $\theta$일 때 평행사변형 넓이 $S$의 제곱 $S^2$을 구하던 공식을 떠올려 보자.

$$
S^2 = \|w_1\|^2 \|w_2\|^2 \sin^2\theta = \|w_1\|^2 \|w_2\|^2 (1 - \cos^2\theta) = \|w_1\|^2 \|w_2\|^2 - \langle w_1, w_2 \rangle^2 = \det\begin{pmatrix} \langle w_1, w_1 \rangle & \langle w_1, w_2 \rangle \\ \langle w_2, w_1 \rangle & \langle w_2, w_2 \rangle \end{pmatrix}
$$

바깥 공간의 차원이 몇 차원이든 상관없이, **벡터들끼리의 내적만 모아 놓은 $2 \times 2$ 정사각 행렬의 행렬식이** 정확히 넓이의 제곱을 계산해 낸다.

이를 그대로 일반화하여, 복소 내적공간 $(V, \langle \cdot, \cdot \rangle)$ 안의 임의의 벡터 $m$-튜플 $w = (w_1, \dots, w_m)$에 대하여 내적표로 만든 $m \times m$ 에르미트 행렬 $M(w) := \big(\langle w_i, w_k \rangle\big)_{1 \le i,k \le m}$을 **그람 행렬(Gram matrix)이라** 하고, 그 행렬식을 **그람 행렬식(Gram determinant)이라** 부른다.

$$
\mathrm{Gram}(w) := \det\big(\langle w_i, w_k \rangle\big)_{1 \le i,k \le m}
$$

임의의 계수 열벡터 $c = (c_1, \dots, c_m)^\top \in \mathbb{C}^m$에 대하여 왼쪽 반선형·오른쪽 선형성을 쓰면

$$
c^* M(w) c = \sum_{i,k=1}^{m} \bar{c}_i \langle w_i, w_k \rangle c_k = \left\langle \sum_{i=1}^{m} c_i w_i, \sum_{k=1}^{m} c_k w_k \right\rangle = \left\|\sum_{i=1}^{m} c_i w_i\right\|^2 \ge 0
$$

이므로 그람 행렬 $M(w)$는 모든 고유값이 $0$ 이상인 **양반정부호(Positive semidefinite)** 에르미트 행렬이며, 따라서 항상 실수 부등식 $\mathrm{Gram}(w) \ge 0$을 만족한다. 특히 $w_1, \dots, w_m$이 선형독립일 필요충분조건은 $c \neq 0 \implies \sum c_i w_i \neq 0$, 즉 $M(w)$가 양정부호여서 $\mathrm{Gram}(w) > 0$인 것이다.

### 3.3 단사 선형사상 아래의 그람 행렬식 변환 공식

주증명 제3.3절 비틀린 격자 곱 공식(정리 3.4) 증명 Step 1의 첫 줄을 지탱하는 핵심 항등식을 직접 유도해 보자.

**정리 4.4 (단사 선형사상 아래의 그람 행렬식 인수분해)**
$d$차원 복소 내적공간 $V$의 기저 $w = (w_1, \dots, w_d)$와, 다른 복소 내적공간 $S$로 가는 **단사(Injective, $\ker\Theta = \{0\}$)** 선형사상 $\Theta : V \to S$가 주어졌다고 하자. 그러면 $V$ 위의 연산자 $\Theta^* \Theta : V \to V$의 행렬식 $Z := \det(\Theta^* \Theta)$는 기저 선택에 무관한 양의 실수($Z > 0$)이며, 다음 등식이 정확히 성립한다.

$$
\det\big(\langle \Theta w_i, \Theta w_k \rangle_S\big)_{1 \le i,k \le d} = \det(\Theta^* \Theta) \cdot \det\big(\langle w_i, w_k \rangle_V\big)_{1 \le i,k \le d}
$$

**증명.**
$V$에 정규직교기저 $e_1, \dots, e_d$ ($\langle e_a, e_b \rangle_V = \delta_{ab}$)를 하나 고정하자. 기저 벡터 $w_k$를 $w_k = \sum_{a=1}^{d} C_{ak} e_a$로 전개하여 계수 행렬 $C = (C_{ak}) \in M_d(\mathbb{C})$를 만들면, $(w_1, \dots, w_d)$가 기저이므로 $\det C \neq 0$이고
$$
\langle w_i, w_k \rangle_V = \sum_{a=1}^{d} \overline{C_{ai}} C_{ak} = (C^* C)_{ik}
$$
이다. 한편 수반 연산자 정의(정리 4.3(3))에 의해 $\langle \Theta w_i, \Theta w_k \rangle_S = \langle w_i, \Theta^* \Theta w_k \rangle_V$이다. 정규직교기저에서 연산자 $\Theta^* \Theta : V \to V$의 표현 행렬을 $A := \big(\langle e_a, \Theta^* \Theta e_b \rangle_V\big)_{1 \le a,b \le d}$라 하면(선형대수학에서 연산자의 행렬식 $\det(\Theta^* \Theta)$는 기저에 무관하게 $\det A$로 정의된다),
$$
\langle \Theta w_i, \Theta w_k \rangle_S = \sum_{a,b=1}^{d} \overline{C_{ai}} \langle e_a, \Theta^* \Theta e_b \rangle_V C_{bk} = (C^* A C)_{ik}
$$
이다. 양변에 행렬식을 취하고 곱셈 보존 성질 $\det(XY) = \det(X)\det(Y)$와 복소수 곱셈 교환법칙을 쓰면
$$
\det\big(\langle \Theta w_i, \Theta w_k \rangle_S\big) = \det(C^* A C) = \det(C^*)\det(A)\det(C) = \det(A)\det(C^* C) = \det(\Theta^* \Theta) \cdot \det\big(\langle w_i, w_k \rangle_V\big)
$$
를 얻는다. 마지막으로 $0 \neq v \in V$이면 $\Theta$가 단사이므로 $\Theta v \neq 0$이고, 따라서 $\langle v, \Theta^* \Theta v \rangle_V = \|\Theta v\|_S^2 > 0$이다. 즉 $A$는 양정부호 에르미트 행렬이므로 모든 고유값이 양의 실수여서 $Z = \det(\Theta^* \Theta) = \det A > 0$이다. $\square$

> **왜 이 공식이 제3.3절 정리 3.4에서 기적을 일으키는가?**: 비틀린 격자에는 비틀림 지표 $\xi \in T$마다 서로 다른 사상 $\Theta_\xi : V \to S(\xi)$가 달려 있다. 출발 공간 $V$의 추상적 기저 부피 $D_0 := \det(\langle w_i, w_k \rangle_V) > 0$는 직접 계산하기 어렵지만 **$\xi$에 전혀 의존하지 않는다.** 따라서 정리 4.4에 의해 $\mathrm{Gram}(1) = Z(1) D_0$와 $\mathrm{Gram}(\xi) = Z(\xi) D_0$를 나누는 순간 미지의 $D_0$가 통째로 약분되어 $\mathrm{Gram}(1) = \mathrm{Gram}(\xi) \cdot \frac{Z(1)}{Z(\xi)}$라는 깔끔한 비례식만 남게 된다.

### 3.4 아다마르 부등식, 피셔 블록 부등식, 외거듭제곱 코시-슈바르츠

직사각형의 네 변 길이가 고정되어 있을 때 옆으로 비스듬히 찌그러뜨려 평행사변형을 만들면 높이가 낮아져 넓이가 줄어든다. $n$차원 공간에서도 벡터들의 길이가 정해져 있을 때, 벡터들이 서로 수직일 때만 평행육면체 부피가 최대(변의 길이들의 곱)가 되고 조금이라도 기울어지면 부피는 그보다 작아진다. 이 기하학적 상식을 행렬식으로 표현한 고전 정리 세 가지를 소개한다.

**정리 4.5 (피셔 블록 부등식 · 아다마르 부등식 · 외거듭제곱 코시-슈바르츠)** *(J. Hadamard, 1893; E. Fischer, 1908 — 완전한 증명 해설은 [`appendix/02` 아다마르·피셔 부등식 문서](../../appendix/02_algebra_and_geometry_theorems/hadamard_and_fischer_inequalities.md) 참고)*
1. **피셔 블록 부등식(Fischer's inequality)**: 양반정부호 에르미트 행렬 $M \in M_{n+n'}(\mathbb{C})$를 $n \times n$ 블록 $A$와 $n' \times n'$ 블록 $D$로 분할하여 $M = \begin{pmatrix} A & B \\ B^* & D \end{pmatrix}$로 쓰면, 다음 부등식이 성립한다.
   $$
   \det\begin{pmatrix} A & B \\ B^* & D \end{pmatrix} \le \det(A)\det(D)
   $$
   기하학적으로 $(y_1, \dots, y_n)$과 $(z_1, \dots, z_{n'})$을 합쳐 만든 $(n + n')$차원 평행육면체의 부피 제곱은 각 묶음의 부피 제곱을 곱한 값을 넘지 못한다.
2. **아다마르 행렬식 부등식(Hadamard's inequality)**: 복소 내적공간의 임의의 벡터 $z_1, \dots, z_{n'}$에 대하여 그람 행렬식은 각 벡터 노름 제곱들의 곱 이하이다(피셔 부등식을 $1 \times 1$ 대각 성분까지 귀납 적용한 결과).
   $$
   \det\big(\langle z_i, z_k \rangle\big)_{1 \le i,k \le n'} \le \prod_{i=1}^{n'} \|z_i\|^2
   $$
3. **외거듭제곱 코시-슈바르츠 부등식(Exterior-power Cauchy–Schwarz inequality)**: 양정부호 유리수 대칭행렬 $G_0 \in M_{d_0}(\mathbb{Q})$와 임의의 두 복소 행렬 $X, Y \in M_{d_0 \times n}(\mathbb{C})$에 대하여 다음이 성립한다.
   $$
   \big|\det(X^* G_0 Y)\big|^2 \le \det(X^* G_0 X)\det(Y^* G_0 Y)
   $$

![그람 행렬식과 아다마르 및 피셔 부등식의 부피 기하학](../../img/00_bridge/04_gram_hadamard_fischer.png)

> **그림 4.2**: 그람 행렬식과 부피 부등식의 기하학적 원리. (a) 아다마르 부등식: 변의 길이 $\|w_1\|, \|w_2\|$가 고정되어 있을 때 넓이는 두 벡터가 직교할 때 최대($\|w_1\|\|w_2\|$)가 되며, 각도 $\theta$로 기울어지면 수직 높이 $\|w_2^\perp\| = \|w_2\|\sin\theta$만 기여하여 넓이 $\sqrt{\mathrm{Gram}(w_1, w_2)}$가 줄어든다. (b) 피셔 블록 부등식: 부분공간 $W_y = \mathrm{span}(y)$의 밑면(부피 제곱 $\det A$) 위에 보완 기저 $z$를 합칠 때, 전체 평행육면체 부피에는 $W_y$ 바깥으로 솟은 수직 높이 성분 $z^\perp$(부피 제곱 $\det(D - B^* A^{-1} B) \le \det D$)만 기여하므로 $\det M \le \det(A)\det(D)$가 성립한다.

### 3.5 주증명 직접 검산 연습: 명제 3.3(2)의 공부피 상계 $\mathrm{cov}$와 켤레 쌍대성

이제 [`03`단원 2.2절](./03_sets_groups_rings_fields.md)에서 배운 복소 자기동형사상 $\sigma \in \mathrm{Aut}(\mathbb{C})$와 정리 4.5를 결합하여, [`main_proof` 제3.3절 명제 3.3(2)와 제4.3절 정리 4.2(4)](../../main_proof/README.md)의 증명 전체를 직접 검산해 보자.

주증명 제3.3절에서 자명한 비틀림 공간 $S(1)$에는 좌표 선형사상 $\mathrm{coord} : S(1) \to \mathbb{C}^{d_0}$와 양정부호 유리수 행렬 $G_0 \in M_{d_0}(\mathbb{Q})$가 주어져 $\langle \varphi, \varphi' \rangle_{\mathbb{C}} = (\mathrm{coord}\,\varphi)^* G_0 (\mathrm{coord}\,\varphi')$를 만족한다. 각 $\sigma \in \mathrm{Aut}(\mathbb{C})$에 대하여 $\mathrm{coord}_\sigma(v) := \sigma \circ \mathrm{coord}(\Theta_1 v) \in \mathbb{C}^{d_0}$로 쓰고, 켤레 노름 제곱을

$$
\|\Theta_1 v\|_\sigma^2 := \mathrm{coord}_\sigma(v)^* G_0 \mathrm{coord}_\sigma(v) \ge 0
$$

로 정의한다. 그리고 벡터 튜플 $y = (y_1, \dots, y_n)$이 **공부피 상계(Covolume bound)** $\mathrm{cov}(y) \le c$를 만족한다는 것은 모든 $\sigma \in \mathrm{Aut}(\mathbb{C})$에서 그람 행렬식 $\det\big(\mathrm{coord}_\sigma(y_i)^* G_0 \mathrm{coord}_\sigma(y_k)\big) \le e^c$임을 뜻한다.

1. **아다마르 상계 ($\mathrm{cov}(z) \le n'h$ 및 정리 4.2(4))**:
   만약 $z = (z_1, \dots, z_{n'})$의 각 벡터가 모든 $\sigma \in \mathrm{Aut}(\mathbb{C})$에서 $\|\Theta_1 z_i\|_\sigma^2 \le e^h$를 만족한다면, $G_0$-내적에 대한 정리 4.5(2)(아다마르 부등식)에 의해
   $$
   \det\big(\mathrm{coord}_\sigma(z_i)^* G_0 \mathrm{coord}_\sigma(z_k)\big)_{1 \le i,k \le n'} \le \prod_{i=1}^{n'} \|\Theta_1 z_i\|_\sigma^2 \le (e^h)^{n'} = e^{n'h}
   $$
   이므로 즉시 $\mathrm{cov}(z) \le n'h$를 얻는다. 제4.3절 정리 4.2 증명(4)에서 $n$개의 짧은 기저 $y_1, \dots, y_n$이 각각 $\|\Theta_1 y_i\|_\sigma^2 \le \exp(\mathcal{M} - m\cdot\mathrm{rem} + \mathcal{L})$을 만족할 때 $\mathrm{cov}(y) \le n(\mathcal{M} - m\cdot\mathrm{rem} + \mathcal{L})$이 나오는 이유가 바로 이 한 줄이다.
2. **피셔 블록 결합 ($\mathrm{cov}(y, z) \le c + n'h$)**:
   $\mathrm{cov}(y) \le c$이고 $\mathrm{cov}(z) \le n'h$일 때, 합친 기저 $(y, z) = (y_1, \dots, y_n, z_1, \dots, z_{n'})$의 $(n + n') \times (n + n')$ 그람 행렬은 위쪽 대각 블록이 $y$의 그람 행렬 $A$, 아래쪽 대각 블록이 $z$의 그람 행렬 $D$인 양반정부호 에르미트 블록 행렬이다. 따라서 정리 4.5(1)(피셔 부등식)에 의해 행렬식이 $\det(A)\det(D) \le e^c \cdot e^{n'h} = e^{c + n'h}$ 이하로 눌려 $\mathrm{cov}(y, z) \le c + n'h$가 성립한다.
3. **미묘하지만 결정적인 켤레 쌍대성 ($\sigma'(z) := \overline{\sigma(\bar{z})}$)**:
   명제 3.3(2)를 읽다 보면 *"왜 이미 $\mathrm{cov}(y) \le c$인데 $|\sigma(\det(\langle \Theta_1 y_i, \Theta_1 y_k \rangle_{\mathbb{C}}))| \le e^c$를 보이기 위해 또 외거듭제곱 코시-슈바르츠를 쓰는가?"* 라는 의문이 생길 수 있다. 이유는 일반적인 체 자기동형사상 $\sigma \in \mathrm{Aut}(\mathbb{C})$가 켤레복소수 연산 $z \mapsto \bar{z}$와 **교환하지 않을 수도 있기 때문이다**($\sigma(\bar{z}) \neq \overline{\sigma(z)}$일 수 있음).
   실제로 내적 $\langle \Theta_1 v, \Theta_1 w \rangle_{\mathbb{C}} = \overline{\mathrm{coord}(\Theta_1 v)}^\top G_0 \mathrm{coord}(\Theta_1 w)$ 전체에 $\sigma$를 씌우면, 유리수 행렬 $G_0 \in M_{d_0}(\mathbb{Q})$의 성분들은 $\sigma(G_0) = G_0$로 불변이지만 왼쪽 벡터에는 $\sigma(\overline{z})$가 걸린다. 이때 새로운 사상 $\sigma'(z) := \overline{\sigma(\bar{z})}$를 정의하면, $\sigma'$는 세 자기동형사상의 합성이므로 **역시 $\mathrm{Aut}(\mathbb{C})$의 당당한 원소이며** $\overline{\sigma'(z)} = \sigma(\bar{z})$를 만족한다. 따라서
   $$
   \sigma\big(\langle \Theta_1 v, \Theta_1 w \rangle_{\mathbb{C}}\big) = \overline{\sigma'\big(\mathrm{coord}(\Theta_1 v)\big)}^\top G_0 \,\sigma\big(\mathrm{coord}(\Theta_1 w)\big) = \mathrm{coord}_{\sigma'}(v)^* G_0 \mathrm{coord}_\sigma(w)
   $$
   가 된다. 즉, $\mathrm{coord}_{\sigma'}(y_i)$들을 열로 모은 행렬을 $X$, $\mathrm{coord}_\sigma(y_k)$들을 열로 모은 행렬을 $Y$라 하면 $\sigma\big(\det(\langle \Theta_1 y_i, \Theta_1 y_k \rangle)\big) = \det\big(\sigma\langle \Theta_1 y_i, \Theta_1 y_k \rangle\big) = \det(X^* G_0 Y)$이다. 가정 $\mathrm{cov}(y) \le c$는 $\mathrm{Aut}(\mathbb{C})$의 **모든** 원소에 대해 성립하므로 $\sigma'$와 $\sigma$ 둘 다에 적용되어 $\det(X^* G_0 X) \le e^c$이고 $\det(Y^* G_0 Y) \le e^c$이다. 여기에 정리 4.5(3)을 대입하면
   $$
   \Big|\sigma\big(\det(\langle \Theta_1 y_i, \Theta_1 y_k \rangle)\big)\Big|^2 = \big|\det(X^* G_0 Y)\big|^2 \le \det(X^* G_0 X)\det(Y^* G_0 Y) \le e^c \cdot e^c = e^{2c}
   $$
   이므로 양변에 제곱근을 취해 $|\sigma(\det(\langle \Theta_1 y_i, \Theta_1 y_k \rangle))| \le e^c$가 한 치의 빈틈도 없이 증명된다.

---

## 예비 과정(`00_bridge`) 완주를 축하하며 — 다음 발걸음 안내

이로써 고등학교 이과 수학에서 출발하여 리만 가설 증명의 무대로 건너가는 네 개의 다리([`01` 복소평면과 오일러 공식](./01_complex_plane_and_euler.md), [`02` 합동식과 르장드르 기호](./02_modular_arithmetic_and_primes.md), [`03` 군·환·체와 베렌트 구성](./03_sets_groups_rings_fields.md), `04` 에르미트 공간과 행렬식 부등식)를 모두 건넜다.

이제 본격적인 1단계 등반 트랙인 **[`01_complex_analysis/` (복소해석학 입문)](../01_complex_analysis/README.md)** 으로 넘어갈 준비가 완료되었다. 그곳에서 정칙함수와 로그 도함수 유수, 라플라스 변환을 익히고 나면 곧바로 주증명 제1장과 제2장의 단측 무영점 판정법을 완독하게 될 것이다.
