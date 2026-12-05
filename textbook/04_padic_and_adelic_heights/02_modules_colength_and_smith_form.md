# 02. 가군의 공길이(Colength) 미적분과 스미스 표준형

> **상위 목차**: [`textbook/04_padic_and_adelic_heights/`](./README.md) | **이전 단원**: [`01_padic_numbers_and_valuations.md`](./01_padic_numbers_and_valuations.md) | **다음 단원**: [`03_adelic_heights_and_twisted_lattices.md`](./03_adelic_heights_and_twisted_lattices.md)

## 단원 개요

정수 격자 $\mathbb{Z}^n$ 안에서 같은 차원의 부분격자 $L \subseteq \mathbb{Z}^n$이 얼마나 성기게 들어 있는지(지표 $[\mathbb{Z}^n : L]$)는 기저 변환 행렬의 행렬식 절댓값으로 잴 수 있다. 그러나 앞 단원 [`01_padic_numbers_and_valuations.md`](./01_padic_numbers_and_valuations.md)에서 도입한 복소 부치환 $\mathcal{O}_\iota = \{z \in \mathbb{C} : \|z\|_\iota \le 1\}$ 위에서는 부치 값들이 유리수 전체로 조밀하게 퍼져 있고, 다루어야 할 공간이 $\mathcal{O}_\iota$ 위에서 유한생성이 아닐 수도 있다.

주증명 [제3장 3.3절](../../main_proof/03_admissible_data_and_lattice_heights.md)은 이러한 환경에서도 부분가군의 상대적 크기를 일관되게 추적하기 위해, 유한 원소 묶음마다 행렬식의 약수 조건을 부과하는 **공길이 가분성(Colength divisibility)** 개념을 도입한다. 이 단원에서는 가환환 위의 가군(Module) 개념부터 출발하여 공길이 가분성의 대수적 연산 법칙(명제 3.2(1)–(2)), 부치 정역 위의 피벗 소거와 스미스 표준형, 그리고 이산부치환(DVR)에서의 가군 길이 상계(명제 3.2(3))를 차례대로 살펴본다.

---

## 1. 가군(Module)과 공길이 가분성의 대수적 연산 법칙

### 1.1 벡터공간에서 가군으로, 그리고 왜 행렬식 약수 조건을 쓰는가

[`00_bridge/04`단원](../00_bridge/04_linear_algebra_and_hermitian_spaces.md)에서 다룬 벡터공간은 실수체 $\mathbb{R}$이나 복소수체 $\mathbb{C}$처럼 **$0$이 아닌 모든 스칼라로 나눗셈이 가능한 체(Field)** 위에 정의된 선형 공간이었다. 이제 스칼라의 자리에 체 대신 나눗셈이 자유롭지 않은 **가환환(Commutative ring)** $O$([`00_bridge/03`단원 2.1절](../00_bridge/03_sets_groups_rings_fields.md), 예: 정수환 $\mathbb{Z}$, $\ell$-진 정수환 $\mathbb{Z}_\ell$, 또는 $\iota$-부치환 $\mathcal{O}_\iota$)를 놓으면 **가군($O$-module)** 을 얻는다.

**정의 ($O$-가군, 부분가군, $O$-선형사상)**
단위원 $1$을 갖는 가환환 $O$에 대하여, 덧셈 아벨군 $(V, +)$ 위에 스칼라 곱 $O \times V \to V$, $(a, v) \mapsto av$가 정의되어 다음 네 공리(모든 $a, b \in O$ 및 $u, v \in V$)를 만족할 때 $V$를 **$O$-가군($O$-module)** 이라 부른다.
1. $a(u + v) = au + av$ 및 $(a + b)v = av + bv$ (분배법칙)
2. $(ab)v = a(bv)$ (스칼라 곱의 결합법칙)
3. $1 \cdot v = v$ (단위원 작용)

가군 $V$의 부분집합 $M \subseteq V$가 덧셈과 $O$-스칼라 곱에 대해 닫혀 있으면 **$O$-부분가군($O$-submodule)** 이라 한다. 또한 두 $O$-가군 $U, V$ 사이의 사상 $f : U \to V$가 모든 $a, b \in O$와 $x, y \in U$에 대해 $f(ax + by) = af(x) + bf(y)$를 만족할 때 **$O$-선형사상($O$-linear map)** 이라 하며 $f : U \to_O V$로 표기한다. 특히 자기 자신으로 가는 $O$-선형사상들의 모임을 $\mathrm{End}_O(V)$라 쓴다.

체 위의 벡터공간에서는 $2v \in W$이면 양변을 $2$로 나누어 $v \in W$를 얻을 수 있지만, 정수환 $\mathbb{Z}$ 위의 가군 $M = \mathbb{Z}^2$에서는 $\frac{1}{2} \notin \mathbb{Z}$이므로 부분가군 $N = 2\mathbb{Z} \oplus 3\mathbb{Z} \subsetneq M$처럼 스칼라 배만큼 줄어든 진부분가군이 무수히 나타난다. 이때 대각행렬 $m = \begin{pmatrix} 2 & 0 \\ 0 & 3 \end{pmatrix} \in M_{2 \times 2}(\mathbb{Z})$는 행렬식이 $\det m = 6$이면서 $M$의 임의의 두 원소 $\phi_1, \phi_2$에 대해 $2\phi_1 \in N$과 $3\phi_2 \in N$을 만족한다. 즉, 행렬식 $6$은 $M$의 원소들을 부분가군 $N$ 안으로 밀어 넣기 위해 치러야 하는 스칼라 부피 비용을 나타낸다.

왜 몫집합 $M/N$의 원소 개수나 계단 수를 직접 세지 않고 행렬식 조건을 사용할까? 앞 단원에서 살펴본 $\mathcal{O}_\iota = \{z \in \mathbb{C} : \|z\|_\iota \le 1\}$ 안에는 $2, 2^{1/2}, 2^{1/4}, 2^{1/8}, \dots$처럼 거듭제곱근들이 모두 들어 있어, 아이디얼 사슬

$$
(2) \subsetneq (2^{1/2}) \subsetneq (2^{1/4}) \subsetneq (2^{1/8}) \subsetneq \cdots \subsetneq \mathcal{O}_\iota
$$

이 무한히 잘게 쪼개진다. 따라서 중간에 끼어드는 부분가군의 최대 개수를 정수로 세는 고전적 가군 길이는 $\mathcal{O}_\iota$ 위에서 유한한 값을 주지 못한다. 반면 행렬식의 약수 관계만을 요구하는 다음 정의는 어떤 가환환 $O$와 어떤 크기의 가군 위에서도 잘 작동한다.

### 1.2 공길이 가분성의 정의와 연산 법칙 (명제 3.2(1)–(2))

주증명 제3.3절의 정의를 정확히 적어 보자(이 절에서 문자 $N$은 대역 레벨 소수가 아니라 국소 부분가군을 나타낸다).

**정의 (공길이 가분성과 법 $p^n$ 전사 공길이 상계)**
가환환 $O$와 $O$-가군 $V$, 두 부분가군 $M, N \subseteq V$, 그리고 원소 $z \in O$가 주어졌다고 하자.
1. **공길이 가분성(Colength divisibility)**: 모든 자연수 $n \in \mathbb{N}$과 $M$에서 뽑은 임의의 유한 원소 모임 $\phi_1, \dots, \phi_n \in M$마다, 다음 두 조건
   $$
   \det m \mid z \qquad \text{및} \qquad \sum_{k=1}^{n} m_{ik}\phi_k \in N \quad (\forall i \in \{1, \dots, n\})
   $$
   을 동시에 만족하는 정사각 행렬 $m = (m_{ik}) \in M_{n \times n}(O)$가 존재할 때, **"$N$은 $M$ 안에서 $z$를 나누는 공길이를 갖는다($N$ has colength dividing $z$ in $M$)"** 고 말한다(여기서 $a \mid b$는 $b = ac$인 $c \in O$가 존재함을 뜻하며, $n = 0$일 때는 빈 행렬의 행렬식 규약 $\det m = 1 \mid z$에 의해 자명하게 성립한다).
2. **법 $p^n$ 전사 공길이 상계**: 원소 $p \in O$와 음이 아닌 정수 $n, c$에 대하여, 자기준동형사상 $y \in \mathrm{End}_O(V)$가 $y(M) \subseteq M$을 만족하고 어떤 정수 $0 \le l \le c$에 대해 $y(M) + p^n M$이 $M$ 안에서 $p^l$을 나누는 공길이를 가질 때, **"$y$는 $M$을 보존하며 공길이 기껏해야 $c$ 이내에서 법 $p^n$ 전사(Surjective modulo $p^n$ within colength at most $c$)이다"** 라고 말한다.

이제 이 정의가 포함 사슬, 선형사상, 연산자 합성에 대해 만족하는 기본 연산 법칙들을 증명하자.

**정리 2.1 (공길이 가분성의 연산 법칙 — 주증명 명제 3.2(1)–(2))**
가환환 $O$ 위의 가군 $U, V$와 부분가군 $M, N, P \subseteq V$, $M', N' \subseteq U$, 그리고 원소 $z, z', a \in O$에 대하여 다음이 성립한다.
1. **단조성과 추이성**:
   - $M \subseteq N$이면 $N$은 $M$ 안에서 임의의 $z \in O$를 나누는 공길이를 갖는다.
   - $z \mid z'$이고 $N$이 $M$ 안에서 $z$를 나누는 공길이를 가지면, $N$은 $M$ 안에서 $z'$를 나누는 공길이도 갖는다.
   - $N$이 $M$ 안에서 $z$를 나누는 공길이를 갖고 $P$가 $N$ 안에서 $a$를 나누는 공길이를 가지면, $P$는 $M$ 안에서 $za$를 나누는 공길이를 갖는다.
2. **당김(Pullback), 밀어내기(Pushforward), 합성 덧셈성**:
   - **(i) 당김**: $O$-선형사상 $f : U \to_O V$가 $f(M') \subseteq M$과 $\forall x \in M'\big(f(x) \in N \implies x \in N'\big)$을 만족할 때, $N$이 $M$ 안에서 $z$를 나누는 공길이를 가지면 $N'$은 $M'$ 안에서 $z$를 나누는 공길이를 갖는다.
   - **(ii) 밀어내기**: $O$-선형사상 $f : V \to_O U$가 $M' \subseteq f(M) + N'$과 $f(N) \subseteq N'$을 만족할 때, $N$이 $M$ 안에서 $z$를 나누는 공길이를 가지면 $N'$은 $M'$ 안에서 $z$를 나누는 공길이를 갖는다.
   - **(iii) 합성 덧셈성**: 부분가군 $M$을 보존하는 유한 개 자기준동형사상 $T_1, \dots, T_r \in \mathrm{End}_O(V)$가 각각 공길이 기껏해야 $c_1, \dots, c_r$ 이내에서 법 $p^n$ 전사이면, 합성곱 $T_1 T_2 \cdots T_r$는 $M$을 보존하며 공길이 기껏해야 $c_1 + c_2 + \dots + c_r$ 이내에서 법 $p^n$ 전사이다.

**증명.**
1. **단조성과 추이성**:
   - $M \subseteq N$이면 임의의 $\phi_1, \dots, \phi_n \in M$에 대해 단위행렬 $m = I_n \in M_{n \times n}(O)$을 택하면 $\det I_n = 1 \mid z$ ($z = 1 \cdot z$)이고 $\sum_{k=1}^n (I_n)_{ik}\phi_k = \phi_i \in M \subseteq N$이다. 또한 $z \mid z'$일 때는 약수 관계의 추이성 $\det m \mid z \mid z' \implies \det m \mid z'$로부터 바로 성립한다.
   - 추이성을 보이기 위해 임의의 $\phi_1, \dots, \phi_n \in M$을 고르자. 첫째 가정에 의해 $\det m \mid z$이고 각 $\psi_k := \sum_{j=1}^n m_{kj}\phi_j \in N$ ($1 \le k \le n$)을 만족하는 행렬 $m \in M_{n \times n}(O)$가 존재한다. 이제 $N$의 원소들인 $\psi_1, \dots, \psi_n$에 둘째 가정을 적용하면 $\det m' \mid a$이고 모든 $i$에 대해 $\sum_{k=1}^n m'_{ik}\psi_k \in P$를 만족하는 행렬 $m' \in M_{n \times n}(O)$가 존재한다. 행렬 곱 $m'' := m'm \in M_{n \times n}(O)$을 취하면 행렬식의 곱셈성([`00_bridge/04`단원 3.1절](../00_bridge/04_linear_algebra_and_hermitian_spaces.md))에 의해
     $$
     \det(m'm) = (\det m')(\det m) \mid az = za
     $$
     이고, 모든 $i$에 대하여 $\sum_{j=1}^n (m'm)_{ij}\phi_j = \sum_{k=1}^n m'_{ik}\left(\sum_{j=1}^n m_{kj}\phi_j\right) = \sum_{k=1}^n m'_{ik}\psi_k \in P$이다(아래 **그림 2.1(a)** 참고).

2. **당김, 밀어내기, 합성 덧셈성**:
   - **(i) 당김**: 임의의 $\phi'_1, \dots, \phi'_n \in M'$에 대하여 가정 $f(M') \subseteq M$으로부터 $f(\phi'_1), \dots, f(\phi'_n) \in M$이다. 따라서 $\det m \mid z$이고 모든 $i$에 대해 $\sum_{k=1}^n m_{ik} f(\phi'_k) \in N$인 행렬 $m \in M_{n \times n}(O)$가 존재한다. $f$의 $O$-선형성에 의해 $f\big(\sum_{k=1}^n m_{ik}\phi'_k\big) = \sum_{k=1}^n m_{ik}f(\phi'_k) \in N$이고, $\sum_{k=1}^n m_{ik}\phi'_k \in M'$이므로 역상 조건에 의해 $\sum_{k=1}^n m_{ik}\phi'_k \in N'$이다.
   - **(ii) 밀어내기**: 임의의 $\phi'_1, \dots, \phi'_n \in M'$에 대하여 가정 $M' \subseteq f(M) + N'$으로부터 각 $\phi'_k$를 $\phi'_k = f(\phi_k) + \nu'_k$ ($\phi_k \in M$, $\nu'_k \in N'$)로 분해할 수 있다. $\phi_1, \dots, \phi_n \in M$에 가정을 적용하여 $\det m \mid z$이고 $\sum_{k=1}^n m_{ik}\phi_k \in N$인 행렬 $m \in M_{n \times n}(O)$를 택하자. 그러면 $f$의 선형성과 $N'$이 $O$-부분가군이라는 사실로부터
     $$
     \sum_{k=1}^{n} m_{ik}\phi'_k = f\left(\sum_{k=1}^{n} m_{ik}\phi_k\right) + \sum_{k=1}^{n} m_{ik}\nu'_k \in f(N) + N' \subseteq N'
     $$
     이 성립한다.
   - **(iii) 합성 덧셈성**: 두 연산자 $T_1, T_2$에 대해 보이면 유한 곱 전체는 귀납법으로 바로 확장된다. 가정에 의해 정수 $l_1 \le c_1$과 $l_2 \le c_2$가 존재하여 $T_1(M) + p^n M$은 $M$에서 $p^{l_1}$을 나누는 공길이를 갖고, $T_2(M) + p^n M$은 $M$에서 $p^{l_2}$를 나누는 공길이를 갖는다.
     선형사상 $f := T_1 : V \to_O V$에 대하여 $M' := T_1(M) + p^n M$과 $N' := T_1 T_2(M) + p^n M$으로 놓자. $M' = T_1(M) + p^n M \subseteq T_1(M) + N'$이고, $T_1(M) \subseteq M$으로부터
     $$
     T_1\big(T_2(M) + p^n M\big) = T_1 T_2(M) + p^n T_1(M) \subseteq T_1 T_2(M) + p^n M = N'
     $$
     이므로 밀어내기(ii)의 조건이 만족된다. 따라서 $T_1 T_2(M) + p^n M$은 $T_1(M) + p^n M$ 안에서 $p^{l_2}$를 나누는 공길이를 갖는다. 여기에 추이성(1)을 결합하면 $T_1 T_2(M) + p^n M$은 $M$ 안에서 $p^{l_1} p^{l_2} = p^{l_1 + l_2}$ ($l_1 + l_2 \le c_1 + c_2$)를 나누는 공길이를 갖는다. $\square$

정리 2.1(2)(iii)은 주증명 제5장 5.3절 정리 5.4(2)에서 핵심 역할을 한다. 헤케-유사 사슬 연산자 $Y$를 한 번 적용할 때 법 $p^n$ 전사성에서 생기는 공길이 손실 상계가 $c$이면, $m$번 반복 적용한 거듭제곱 $Y^m$의 공길이 손실 상계가 단순히 $mc$로 더해지기 때문이다.

---

## 2. 부치 정역 위의 피벗 소거, 스미스 표준형, 그리고 DVR 길이 상계

### 2.1 부치 정역(Valuation Domain)과 이산부치환(DVR)

일반적인 가환환에서는 두 원소 $a, b$ 중 어느 쪽도 다른 쪽의 배수가 아닌 경우가 흔하다. 예를 들어 정수환 $\mathbb{Z}$에서 $2$와 $3$은 서로 나누지 못한다. 그러나 [`01`단원](./01_padic_numbers_and_valuations.md)에서 만난 $\iota$-부치환 $\mathcal{O}_\iota$나 $\ell$-진 정수환 $\mathbb{Z}_\ell$에서는 임의의 두 원소를 크기로 비교하여 항상 한쪽이 다른 쪽을 나눌 수 있다.

**정의 (부치 정역과 이산부치환)**
영인자가 없는 가환환($1 \neq 0$, $ab = 0 \implies a = 0$ 또는 $b = 0$), 즉 **정역(Integral domain)** $O$에 대하여:
1. 임의의 두 원소 $a, b \in O$마다 항상 $a \mid b$ 또는 $b \mid a$가 성립할 때, $O$를 **부치 정역(Valuation domain, 또는 부치환)** 이라 부른다.
2. 특히 부치 정역 $O$의 가역원이 아닌 원소 $\varpi \in O \setminus O^\times$ ($\varpi \neq 0$, **균일화 원소, Uniformizer**)가 존재하여, $0$이 아닌 모든 원소 $x \in O \setminus \{0\}$가 음이 아닌 정수 $k = v(x) \in \mathbb{Z}_{\ge 0}$와 가역원 $u \in O^\times$의 곱 $x = u \varpi^k$으로 유일하게 표현될 때, $O$를 **이산부치환(Discrete valuation ring, DVR)** 이라 한다.

우리가 사용하는 환들이 위 정의에 어떻게 대응하는지 확인해 보자.
- **복소 부치환 $\mathcal{O}_\iota = \{z \in \mathbb{C} : \|z\|_\iota \le 1\}$는 부치 정역이다**: 임의의 $a, b \in \mathcal{O}_\iota$에 대해 실수 값 $\|a\|_\iota$와 $\|b\|_\iota$를 비교하자. 대칭성에 의해 $\|b\|_\iota \le \|a\|_\iota$라 하면, $a = 0$일 때는 $b = 0$이므로 $a \mid b$이고, $a \neq 0$일 때는 복소수 나눗셈 $c := b / a \in \mathbb{C}$가 $\|c\|_\iota = \|b\|_\iota / \|a\|_\iota \le 1$을 만족하여 $c \in \mathcal{O}_\iota$ 및 $b = ca$ ($a \mid b$)가 성립한다. (단, 유리수 지수 거듭제곱들이 존재하므로 DVR은 아니다.)
- **$\ell$-진 정수환 $\mathbb{Z}_\ell$은 이산부치환(DVR)이다**: 균일화 원소는 소수 $\varpi = \ell$이며, $0$이 아닌 모든 $x \in \mathbb{Z}_\ell$은 정수 부치 $k = v_\ell(x) \in \mathbb{Z}_{\ge 0}$에 대해 $x = u \ell^k$ ($|u|_\ell = 1$, 즉 $u \in \mathbb{Z}_\ell^\times$)으로 표현된다.

부치 정역 $O$에서는 약수 관계 $a \mid b$가 주 아이디얼의 포함 관계 $(b) \subseteq (a)$와 동치이므로, 임의의 두 주 아이디얼 $(a)$와 $(b)$ 사이에 항상 $(a) \subseteq (b)$ 또는 $(b) \subseteq (a)$가 성립한다. 따라서 유한 개의 원소 $x_1, \dots, x_n \in O$가 주어지면 주 아이디얼 $(x_1), \dots, (x_n)$들은 포함 관계에 의해 일렬로 순서가 매겨지며, 그중 나머지 모두를 포함하는 **최대 주 아이디얼** $(x_p)$가 반드시 존재한다.

### 2.2 선형범함수 핵의 공길이와 좌표별 생성원 상계 (명제 3.2(3) 전반부)

주 아이디얼들의 전순서 성질을 이용하면, 유클리드 호제법을 거치지 않고도 가장 큰 주 아이디얼을 만드는 피벗(Pivot) 원소 하나로 나머지 원소들을 분모 없이 소거할 수 있다.

**정리 2.2 (부치 정역 위 선형범함수 핵과 유한 생성 부분가군의 공길이 — 주증명 명제 3.2(3) 전반부)**
$O$를 부치 정역이라 하고 $V$를 $O$-가군이라 하자.
1. 임의의 $O$-선형범함수 $f : V \to_O O$, 부분가군 $M \subseteq V$, 원소 $a \in O$에 대하여, 부분가군 $M \cap f^{-1}(aO)$는 $M$ 안에서 $a$를 나누는 공길이를 갖는다.
2. 그 귀결로서 임의의 부분가군 $N \subseteq V$, 원소 $z \in O$, 유한 부분집합 $s \subset V$에 대하여, $(N + zV)$는 $(N + \mathrm{span}_O s)$ 안에서 $z^{|s|}$을 나누는 공길이를 갖는다.

**증명.**
(1) 임의의 자연수 $n \ge 1$과 $\phi_1, \dots, \phi_n \in M$을 고르자($n = 0$이면 자명하다). $O$가 부치 정역이므로 유한 개의 주 아이디얼 $\big(f(\phi_1)\big), \dots, \big(f(\phi_n)\big)$ 중 포함 관계에서 최대인 주 아이디얼을 달성하는 번호 $p \in \{1, \dots, n\}$이 존재한다.
모든 $i \in \{1, \dots, n\}$에 대하여 $\big(f(\phi_i)\big) \subseteq \big(f(\phi_p)\big)$이므로, $f(\phi_i) = c_i f(\phi_p)$를 만족하는 스칼라 $c_i \in O$를 선택할 수 있다(만약 $f(\phi_p) = 0$이면 모든 $f(\phi_i) = 0$이므로 $c_i = 0$으로 잡는다).
이제 $n \times n$ 단위행렬 $I_n$에서 **$p$번째 열만** 교체하여, $(p, p)$ 성분에는 $a$를 넣고 $i \neq p$인 $(i, p)$ 성분에는 $-c_i$를 넣은 행렬 $m \in M_{n \times n}(O)$을 정의하자. 예를 들어 $n = 3, p = 2$일 때 행렬 $m$의 모양은 다음과 같다(**그림 2.1(b)** 참고).

$$
m = \begin{pmatrix} 1 & -c_1 & 0 \\ 0 & a & 0 \\ 0 & -c_3 & 1 \end{pmatrix}
$$

$p$번째 열을 제외한 나머지 모든 열은 단위행렬의 표준기저 열벡터 그대로이므로, 대각선 바깥에서 $0$이 아닌 성분이 있는 열은 $p$번째 열뿐이다. 행렬식을 $p$번째 열(또는 $i \neq p$인 행들)을 따라 여인수 전개하면 $\det m = a \cdot \det I_{n-1} = a$이므로 $\det m \mid a$를 만족한다. 또한 각 행 $i$가 만드는 변환 원소를 계산하면:
- $i = p$일 때: $\sum_{k=1}^n m_{pk}\phi_k = a\phi_p \in M$이며, $f(a\phi_p) = a f(\phi_p) \in aO$이다.
- $i \neq p$일 때: $\sum_{k=1}^n m_{ik}\phi_k = \phi_i - c_i\phi_p \in M$이며, $f(\phi_i - c_i\phi_p) = f(\phi_i) - c_i f(\phi_p) = 0 \in aO$이다.

따라서 모든 $i$에 대해 $\sum_{k=1}^n m_{ik}\phi_k \in M \cap f^{-1}(aO)$가 성립한다.

(2) 유한 집합을 $s = \{e_1, \dots, e_r\} \subset V$ ($r = |s|$)라 쓰자($r = 0$이면 $\mathrm{span}_O \varnothing = \{0\}$이어서 두 가군이 같으므로 정리 2.1(1)에 의해 $z^0 = 1$에 대해 자명하게 성립한다). 보조 가군 $U := O^r \oplus N$에서 $V$로 가는 $O$-선형사상

$$
g : O^r \oplus N \longrightarrow_O V, \qquad (x_1, \dots, x_r, \nu) \longmapsto \sum_{j=1}^{r} x_j e_j + \nu
$$

와 좌표 투영 선형범함수 $\mathrm{pr}_j : O^r \oplus N \to_O O$, $(x_1, \dots, x_r, \nu) \mapsto x_j$ ($1 \le j \le r$)를 생각하자.
사슬 $U = U_0 \supseteq U_1 \supseteq \dots \supseteq U_r$를 $U_j := U_{j-1} \cap \mathrm{pr}_j^{-1}(zO)$로 두면, (1)에 의해 각 $U_j$는 $U_{j-1}$ 안에서 $z$를 나누는 공길이를 갖는다. 따라서 정리 2.1(1)의 추이성을 $r$번 반복하면 마지막 부분가군 $U_r = (zO)^r \oplus N$은 $U_0 = O^r \oplus N$ 안에서 $z^r = z^{|s|}$을 나누는 공길이를 갖는다(이는 좌표 행렬에 아래 정리 2.3의 스미스 표준형을 좌표별로 적용하는 것과 동치이다).
한편 $g(O^r \oplus N) = \mathrm{span}_O s + N$이므로 $N + \mathrm{span}_O s \subseteq g(O^r \oplus N) + (N + zV)$이고, $g\big((zO)^r \oplus N\big) = z\,\mathrm{span}_O s + N \subseteq N + zV$이다. 따라서 정리 2.1(2)(ii)의 밀어내기를 선형사상 $g$에 적용하면 $(N + zV)$는 $(N + \mathrm{span}_O s)$ 안에서 $z^{|s|}$을 나누는 공길이를 갖는다. $\square$

![공길이 가분성의 추이성과 부치 정역 위의 피벗 소거 및 스미스 표준형](../../img/04_padic_and_adelic_heights/02_colength_and_smith_pivot.png)

> **그림 2.1**: (a) 가군 사슬 $P \subseteq N \subseteq M$에서 두 변환 행렬 $m$ ($\det m \mid z$)과 $m'$ ($\det m' \mid a$)의 곱 $m'm$이 공길이 추이성 $\det(m'm) \mid za$를 만드는 원리. (b) 부치 정역 위에서 최대 주 아이디얼 피벗 $p$를 이용한 열 교체 행렬($\det m = a$)과 DVR 위의 스미스 표준형 대각화 $m = Q\,\mathrm{diag}(a_1, \dots, a_n)\,P$를 통한 몫가군 길이 상계 $\ell_O(M/(M \cap N)) \le v(z)$.

### 2.3 스미스 표준형과 DVR 가군 길이 상계 (명제 3.2(3) 후반부)

환 $O$가 이산부치환(DVR, 균일화 원소 $\varpi$, 정수 부치 $v$)이고 다루는 가군이 유한생성일 때는, 추상적인 공길이 가분성이 고전적인 **가군 길이(Length of a module)** 부등식으로 환원된다.

먼저 가군 길이의 개념을 확인하자. $O$-가군 $Q$ 안에 더 이상 세분할 수 없는 최대 부분가군 사슬(조르당-횔더 합성열)

$$
0 = Q_0 \subsetneq Q_1 \subsetneq Q_2 \subsetneq \cdots \subsetneq Q_\ell = Q
$$

이 존재하여 각 인접한 몫 $Q_j / Q_{j-1}$이 자명하지 않은 진부분가군을 갖지 않는 단순 가군일 때, 조르당-횔더 정리에 의해 사슬의 칸 수 $\ell \in \mathbb{Z}_{\ge 0}$은 사슬을 고르는 방법과 무관하게 일정하며 이를 $Q$의 **가군 길이** $\ell_O(Q)$라 부른다.
이산부치환 $O$에서는 유일한 단순 가군이 잉여체 $O / (\varpi)$ 하나뿐이다. 따라서 $0$이 아닌 원소 $a = u\varpi^k \in O$ ($u \in O^\times$, $k = v(a)$)가 만드는 순환 몫가군 $O / (a) = O / (\varpi^k)$는 부분가군 사슬

$$
0 = (\varpi^k)/(\varpi^k) \subsetneq (\varpi^{k-1})/(\varpi^k) \subsetneq \cdots \subsetneq (\varpi)/(\varpi^k) \subsetneq O/(\varpi^k)
$$

을 가지며, 인접한 각 몫 $(\varpi^{j-1})/(\varpi^j) \cong O/(\varpi)$의 길이가 $1$이므로 정확히 $\ell_O(O/(a)) = k = v(a)$이다. 또한 가군 길이는 직합에 대해 더해지고($\ell_O(A \oplus B) = \ell_O(A) + \ell_O(B)$), 전사 준동형사상 $A \twoheadrightarrow B$가 있으면 제1동형정리 $B \cong A / \ker$에 의해 $\ell_O(B) = \ell_O(A) - \ell_O(\ker) \le \ell_O(A)$를 만족한다.

이제 1861년 헨리 스미스(Henry J. S. Smith)가 선형 디오판토스 방정식을 풀기 위해 도입한 행렬 대각화 정리를 부치 정역 위에서 연결하자.

**정리 2.3 (부치 정역 위의 스미스 표준형과 DVR 길이 상계 — H. J. S. Smith, 1861; 주증명 명제 3.2(3) 후반부)** *(스미스 표준형의 상세 증명 스케치는 [`appendix/02` 스미스 표준형 문서](../../appendix/02_algebra_and_geometry_theorems/smith_normal_form_and_nakayama.md) 정리 A 참고)*
1. **스미스 표준형(Smith normal form)**: 부치 정역 $O$ 위의 임의의 정사각 행렬 $m \in M_{n \times n}(O)$에 대하여 가역행렬 $P, Q \in GL_n(O)$ ($\det P, \det Q \in O^\times$)와 약수 사슬 $a_1 \mid a_2 \mid \dots \mid a_n$을 이루는 대각 원소(초등인자) $a_1, \dots, a_n \in O$가 존재하여
   $$
   m = Q\,\mathrm{diag}(a_1, a_2, \dots, a_n)\,P, \qquad (\det m) = (a_1 a_2 \cdots a_n)
   $$
   을 만족한다.
2. **DVR 상대 가군 길이 상계**: $O$가 이산부치환(정수 부치 $v$)이고 $M \subseteq V$가 유한생성 $O$-부분가군이라 하자. 만약 부분가군 $N \subseteq V$가 $M$ 안에서 $z \in O \setminus \{0\}$를 나누는 공길이를 가진다면, 상대 가군 길이는 다음 부등식을 만족한다.
   $$
   \ell_O(M / N) := \ell_O\big(M / (M \cap N)\big) \le v(z)
   $$

**증명.**
(1) 부치 정역에서는 행렬의 모든 성분 중 주 아이디얼이 최대인 원소를 $(1, 1)$ 피벗 위치로 옮기면 나머지 행과 열의 성분이 모두 그 피벗의 배수가 되므로 한 번의 가우스 소거로 첫째 행과 열이 대각화된다. 세부 귀납 단계는 [`appendix/02` 스미스 표준형 문서](../../appendix/02_algebra_and_geometry_theorems/smith_normal_form_and_nakayama.md) 2절을 참고한다.

(2) $M$이 유한생성이므로 $M = \mathrm{span}_O(\phi_1, \dots, \phi_n)$을 만족하는 유한 생성원 모임 $\phi = (\phi_1, \dots, \phi_n)^\top \in M^n$을 택할 수 있다. 공길이 가분성 가정에 의해 $\det m \mid z$이고 $m\phi$의 모든 성분이 $N$에 속하는(또한 원래 $M$의 $O$-선형결합이므로 $M \cap N$에 속하는) 행렬 $m \in M_{n \times n}(O)$가 존재한다.
(1)을 적용하여 $m = Q\,\mathrm{diag}(a_1, \dots, a_n)\,P$ ($P, Q \in GL_n(O)$)로 분해하고 새로운 원소 튜플을 $\psi = (\psi_1, \dots, \psi_n)^\top := P\phi \in M^n$이라 놓자.
- $P \in GL_n(O)$는 역행렬 $P^{-1} \in M_{n \times n}(O)$를 가지므로 $\phi = P^{-1}\psi$이며, 따라서 $\psi_1, \dots, \psi_n$ 역시 여전히 $M$ 전체를 생성한다.
- 한편 $Q^{-1} \in M_{n \times n}(O)$를 $m\phi \in (M \cap N)^n$의 왼쪽에 곱하면 $M \cap N$은 $O$-부분가군이므로
  $$
  \mathrm{diag}(a_1, \dots, a_n)\psi = Q^{-1}(m\phi) \in (M \cap N)^n
  $$
  이다. 즉 모든 $j \in \{1, \dots, n\}$에 대하여 $a_j \psi_j \in M \cap N$이다($z \neq 0$이고 $a_1 \cdots a_n = u \det m \mid z$이므로 모든 $a_j \neq 0$이다).

이제 직합 가군에서 몫가군으로 가는 $O$-선형사상

$$
\Pi : \bigoplus_{j=1}^{n} O/(a_j) \longrightarrow_O M / (M \cap N), \qquad (x_1 \bmod a_1, \dots, x_n \bmod a_n) \longmapsto \sum_{j=1}^{n} x_j \psi_j \bmod (M \cap N)
$$

을 생각하자. 각 $a_j \psi_j \in M \cap N$이므로 $x_j$에 $a_j$의 배수를 더해도 우변의 잉여류가 변하지 않아 $\Pi$는 잘 정의되며, $\psi_1, \dots, \psi_n$이 $M$을 생성하므로 $\Pi$는 전사(Surjective)이다. 따라서 전사 사상에 대한 가군 길이의 단조성과 부치의 덧셈성에 의해

$$
\ell_O\big(M / (M \cap N)\big) \le \ell_O\left(\bigoplus_{j=1}^{n} O/(a_j)\right) = \sum_{j=1}^{n} \ell_O\big(O/(a_j)\big) = \sum_{j=1}^{n} v(a_j) = v(a_1 \cdots a_n) = v(\det m) \le v(z)
$$

를 얻는다(마지막 부등식은 $\det m \mid z \implies z = c\det m \implies v(z) = v(\det m) + v(c) \ge v(\det m)$에서 따른다). $\square$

---

## 단원 학습 점검 및 다음 연결

이 단원을 통해 주증명 [제3장 3.3절 명제 3.2](../../main_proof/03_admissible_data_and_lattice_heights.md)의 모든 문장과 증명이 완성되었다.
- **공길이 연산 법칙(정리 2.1)**: 제5장 정리 5.4(2)에서 반복 연산자 $Y^m$의 공길이를 합산하고, 정리 A(2)에서 원천 적분 벡터들의 상이 목표 격자에 들어갈 때 발생하는 지표 손실 $\mathrm{ind}(y)$를 계산하는 도구가 된다.
- **피벗 소거와 스미스 표준형(정리 2.2, 2.3)**: 제5장 명제 5.1(3)의 유계 분모 소거법과 제7장의 국소 갈루아·셀머 가군 길이 상계로 이어진다.

이제 이 파트의 마지막 단원인 [`03_adelic_heights_and_twisted_lattices.md`](./03_adelic_heights_and_twisted_lattices.md)로 넘어가, [`01`단원](./01_padic_numbers_and_valuations.md)의 유리수 곱 공식과 이번 단원의 격자 지표를 결합하여 **아델 높이 미적분(명제 3.3)** 과 **비틀린 격자 곱 공식(정리 3.4)** 을 완성하자.
