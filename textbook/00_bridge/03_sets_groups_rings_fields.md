# 03. 현대대수 최소 생존 키트: 군, 환, 체, 준동형사상

> **상태**: 초안 설계 (Draft Blueprint) — 추후 본문 집필 시 아래 절별 구성을 바탕으로 동기·직관적 비유·수식 전개를 완전히 서술한다.
> **상위 목차**: [`textbook/00_bridge/`](./README.md) | **이전 단원**: [`02_modular_arithmetic_and_primes.md`](./02_modular_arithmetic_and_primes.md) | **다음 단원**: [`04_linear_algebra_and_hermitian_spaces.md`](./04_linear_algebra_and_hermitian_spaces.md)

## 단원 개요

대학 순수수학 서적을 펼쳤을 때 일반 독자를 가장 먼저 가로막는 장벽은 '군(Group)', '환(Ring)', '체(Field)', '멱등원(Idempotent)' 같은 추상대수학 어휘들이다. 하지만 이 용어들은 우리가 이미 알고 있는 정수 $\mathbb{Z}$, 유리수 $\mathbb{Q}$, 나머지 연산 $(\mathbb{Z}/q\mathbb{Z})^\times$, 행렬 연산의 공통 규칙에 이름표를 붙인 것에 불과하다. 본 단원에서는 주증명을 읽는 데 꼭 필요한 추상대수의 최소 어휘와 기본 성질만을 직관적인 예시로 정리한다.

---

## 1. 군(Group)과 준동형사상: 대칭과 연산의 뼈대

- **도입 동기 및 직관**: 시계 바늘 돌리기, 도형 뒤집기, 가역 행렬 곱하기는 대상은 전혀 다르지만 '연산이 닫혀 있고, 항등원이 있으며, 되돌리기(역원)가 가능하다'는 똑같은 대칭 구조를 공유한다. 이 공통 뼈대를 뽑아낸 것이 바로 군이다.
- **설명할 핵심 개념**:
  - **군(Group)** $(G, \cdot)$과 교환법칙이 성립하는 **아벨군(Abelian group)** (예: 앞 단원 [`02_modular_arithmetic_and_primes.md`](./02_modular_arithmetic_and_primes.md)에서 다룬 기약잉여계 $(\mathbb{Z}/q_1\mathbb{Z})^\times$)
  - **부분군(Subgroup)** $H \le G$, 잉여류(Coset) $gH$와 지표 $[G:H]$, 정규부분군과 **몫군(Quotient group)** $G/N$
  - 연산 구조를 보존하는 사상인 **군 준동형사상(Group homomorphism)** $\pi : G \to G'$, **핵(Kernel)** $\ker\pi = \{g \in G : \pi(g) = 1\}$, **상(Image)** $\operatorname{im}\pi$, 전단사 준동형사상인 **동형사상(Isomorphism)** $G \cong G'$
- **다룰 정리 및 보조정리**:
  - **라그랑주 정리(Lagrange's theorem)** 및 **제1 동형 정리(First isomorphism theorem)**: 유한군 전사 준동형사상 $\pi : G \twoheadrightarrow G'$에 대하여 모든 섬유(역상 잉여류)는 $\ker\pi$와 같은 크기를 가지므로 $|\ker\pi| = |G| / |G'|$이다 (잉여류 분할 그림으로 직접 증명)
  - 군의 왼쪽 곱셈 전단사 성질: 고정된 원소 $u \in G$를 왼쪽에서 곱하는 사상 $\tau \mapsto u\tau$는 $G$ 위의 일대일 대응이다
- **이 절을 마치면 이해 가능한 `main_proof` 범위**:
  - [`main_proof` 제3장](../../main_proof/README.md) 3.1절(2)~(3)에서 축소 사상 $\pi_{q_0} : \Phi \twoheadrightarrow (\mathbb{Z}/q_0\mathbb{Z})^\times$의 핵으로 정의된 $\Phi_a = \ker\pi_{q_0}$가 왜 정확히 $|\Phi_a| = f / \varphi(q_0) = T(s)$개의 원소를 갖는지, 그리고 [`main_proof` 제4장](../../main_proof/README.md) 4.1절 명제 4.1(2) 증명에서 $(-\nu)\tau \in \Phi_b$와 $\tau \in \Phi_a$가 동시에 성립하는 원소 개수를 준동형사상과 왼쪽 곱셈 전단사로 세는 핵심 대수 계산을 완벽히 이해할 수 있다.

---

## 2. 환(Ring), 아이디얼(Ideal), 체(Field), 그리고 군환의 멱등원

- **도입 동기 및 직관**: 정수 $\mathbb{Z}$에서는 덧셈·뺄셈·곱셈이 자유롭지만 $2$로 나누기는 안 되고, 유리수 $\mathbb{Q}$에서는 $0$ 아닌 모든 수로 나눗셈까지 된다. '나눗셈이 안 되는 세계(환)'에서 '나눗셈이 되는 세계(체)'로 건너갈 때 어떤 대수적 현상이 벌어지는지 비교한다.
- **설명할 핵심 개념**:
  - **가환환(Commutative ring)** $R$ (예: $\mathbb{Z}$, 다항식 환 $\mathbb{Z}[X]$)과 가역원 군 $R^\times$, 곱해서 배수를 흡수하는 부분집합인 **아이디얼(Ideal)** $I \subseteq R$ (특히 한 원소의 배수 모임인 주 아이디얼 $(a) = aR$)
  - $0$ 아닌 모든 원소가 역원을 갖는 **체(Field)** $F$ (예: $\mathbb{Q}, \mathbb{R}, \mathbb{C}$, 소수 $p$에 대한 유한체 $\mathbb{F}_p = \mathbb{Z}/p\mathbb{Z}$)와 체의 대칭 변환인 **자기동형사상(Automorphism)** $\sigma \in \operatorname{Aut}(\mathbb{C})$
  - 유한군 $\mathfrak{G}$의 원소들에 복소수 계수를 붙여 선형결합한 **군환(Group algebra)** $\mathbb{C}[\mathfrak{G}]$와 사영 스위치 역할을 하는 **중심 멱등원(Central idempotent)** $e_0$ ($e_0^2 = e_0$, 모든 $s \in \mathfrak{G}$와 $e_0 s = s e_0$)
- **다룰 정리 및 보조정리**:
  - 멱등원에 의한 공간 분해: 벡터공간 $V$에 선형으로 작용하는 멱등 연산자 $e_0^2 = e_0$에 대하여 $V = e_0 V \oplus (1 - e_0)V$이며, $e_0$는 자기 치역 위에서 항등사상으로 작동한다 (직접 유도)
- **이 절을 마치면 이해 가능한 `main_proof` 범위**:
  - [`main_proof` 제3장](../../main_proof/README.md) 3.3절의 가환환 $O$, 복소 자기동형군 $\operatorname{Aut}(\mathbb{C})$ 작용, [`main_proof` 제4장](../../main_proof/README.md) 4.1~4.2절에서 좋은 형식 공간 $V_Y$를 잘라내는 중심 멱등원 $e_0 \in \mathbb{C}[\mathfrak{G}]$와 사상 $\mathcal{P}_s^{(0)}(\varphi) = |\mathfrak{G}| e_0 s(\mathcal{P}(c_{\mathrm{ss}}^{-1}\varphi))$의 대수적 구조를 이해할 수 있다.

---

## 3. 비둘기집 원리와 이산 계수의 기본 감각

- **도입 동기 및 직관**: 비둘기 $10$마리가 $9$개의 집으로 들어가면 적어도 한 집에는 $2$마리 이상이 들어간다는 소박한 원리가, 현대 정수론에서는 '원하는 성질을 가진 마법의 집합이나 원소가 실제로 존재함'을 보장하는 가장 강력한 비구성적 존재성 무기가 된다.
- **설명할 핵심 개념**:
  - **비둘기집 원리(Pigeonhole principle)** 및 가중 평균값 원리
  - 진법 전개(Base-$B$ expansion)의 유일성: 각 자릿수 $v_l \in [0, B)$일 때 $\sum_{l=0}^{n-1} v_l B^l < B^n$이므로 법 $o \ge B^n$에서의 합동식 $\equiv \pmod o$이 **정확한 정수 등식** $=$으로 격상(Upgrade)되는 현상.
- **다룰 정리 및 보조정리**:
  - 구면 비둘기집 하계: $\{0, 1, \dots, H-1\}^n$에 속한 $H^n$개 격자점들의 제곱합 $\sum_{l=0}^{n-1} v_l^2$은 $0$부터 $n(H-1)^2 < nH^2$ 사이의 정수값만 취하므로, 어떤 반지름 제곱 $R$이 존재하여 적어도 $H^n / (nH^2)$개의 격자점이 같은 구면 위에 놓인다 (직접 증명)
- **이 절을 마치면 이해 가능한 `main_proof` 범위**:
  - [`main_proof` 제3장](../../main_proof/README.md) **3.2절 정리 3.1 증명(1)의 전반부(구면 베렌트 구성)** — 왜 구면 위에서 비둘기집 원리로 벡터를 고르고 $LH$-진법으로 펼치면 합동식이 자리별 등식 $(\alpha+\alpha')v_l = \alpha u_l + \alpha' w_l$로 바뀌어 엄격 볼록성(코시-슈바르츠 등호 조건)에 의해 $e_1 = e_2 = e_3$을 강제하는지 그 핵심 계산 줄을 바로 이해할 수 있다.
