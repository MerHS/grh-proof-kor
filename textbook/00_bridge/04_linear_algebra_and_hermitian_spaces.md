# 04. 선형대수학 핵심과 복소 에르미트 공간·행렬식 부등식

> **상태**: 초안 설계 (Draft Blueprint) — 추후 본문 집필 시 아래 절별 구성을 바탕으로 동기·직관적 비유·수식 전개를 완전히 서술한다.
> **상위 목차**: [`textbook/00_bridge/`](./README.md) | **이전 단원**: [`03_sets_groups_rings_fields.md`](./03_sets_groups_rings_fields.md) | **다음 파트**: [`01_complex_analysis/`](../01_complex_analysis/README.md)

## 단원 개요

주증명의 중반부 이후 모든 보형 형식은 **유한차원 복소 내적공간 $V$ 안의 벡터로** 다루어진다. 특히 제3장과 제4장의 클라이맥스는 "$n$개의 짧은 벡터들이 만드는 평행육면체의 부피(그람 행렬식)는 각 변의 길이들의 곱을 넘을 수 없다"는 **아다마르·피셔 기하 부등식에** 뿌리를 두고 있다. 본 단원에서는 고등학교의 $2, 3$차원 벡터 감각을 일반 유한차원 복소 에르미트 공간으로 자연스럽게 확장한다.

---

## 1. 벡터공간, 기저와 차원, 선형사상의 치역과 여차원

- **도입 동기 및 직관**: 화살표(기하 벡터)뿐 아니라 다항식이나 함수들도 덧셈과 상수배만 잘 정의되면 똑같이 '좌표축(기저)'과 '차원(자유도 개수)'을 갖는 공간이 된다는 관점 전환을 소개한다.
- **설명할 핵심 개념**:
  - 복소 벡터공간 $V$, **선형결합(Linear combination)**, **생성 공간(Span)** $\operatorname{span}_{\mathbb{C}} S$, **선형독립(Linearly independent)** 튜플과 **기저(Basis)**, **차원(Dimension)** $\dim_{\mathbb{C}} V$
  - 부분공간들의 합공간 $\bigvee_{s \in S} W_s$와 **여차원(Codimension)** $\dim V - \dim W$
  - 선형사상 $T : V \to W$의 핵 $\ker T$와 치역 $\operatorname{range}(T) = \operatorname{im} T$
- **다룰 정리 및 보조정리**:
  - 생성 집합에서 기저 추출하기: 유한차원 부분공간 $W = \operatorname{span}(A)$에 대해 항상 부분집합 $\{y_1, \dots, y_n\} \subseteq A$ ($n = \dim W$)로 이루어진 $W$의 기저를 뽑을 수 있으며, 기저 보완 정리에 의해 전체 공간 $V$의 기저 $(y_1, \dots, y_n, z_1, \dots, z_{n'})$ ($n + n' = \dim V$)로 확장할 수 있다
  - 차원 정리와 핵 차원 합 부등식: 가환인 연산자들의 곱 $\prod_{w=1}^f (1 - z_w)$의 치역 여차원은 각 인자의 핵 차원 합 $\sum_{w=1}^f \dim\ker(1 - z_w)$ 이하이다 (직접 유도)
- **이 절을 마치면 이해 가능한 `main_proof` 범위**:
  - [`main_proof` 제4장](../../main_proof/README.md) 4.3절 정리 4.2 증명(2)~(3)의 짧은 기저 추출 과정, [`main_proof` 제5장](../../main_proof/README.md) 5.4절 명제 5.6(1)의 분기 부분공간 차원 하계 $D_X - \dim V_X^{\mathrm{ram}} \le b^{-8} D_X$, 그리고 [`main_proof` 제7장](../../main_proof/README.md) 7.4절 정리 C 증명(2)에서 $n' = d_T - n$개의 보조 기저 $z_1, \dots, z_{n'}$로 전체 기저를 완비하는 논리를 완벽히 이해할 수 있다.

---

## 2. 복소 에르미트 내적공간과 정부호·부정부호 부호수

- **도입 동기 및 직관**: 실수 벡터 $(x_1, x_2)$의 길이 제곱은 $x_1^2 + x_2^2$이지만, 복소수 벡터에 똑같이 $z_1^2 + z_2^2$을 쓰면 $(1, i)$의 길이 제곱이 $1 - 1 = 0$이 되어 깨진다. 한쪽에 [`01_complex_plane_and_euler.md`](./01_complex_plane_and_euler.md)에서 배운 켤레복소수를 취해 $\bar{z}_1 z_1 + \bar{z}_2 z_2 = |z_1|^2 + |z_2|^2$로 고쳐 준 것이 에르미트 내적이다.
- **설명할 핵심 개념**:
  - 켤레 전치(Conjugate transpose) $u^* := \bar{u}^\top$, **에르미트 행렬(Hermitian matrix)** $G^* = G$, **에르미트 형식(Hermitian form)** $\langle u, v \rangle = u^* G v$
  - 실베스터 관성 법칙에 따른 **부호수(Signature)** $(p, q)$: 모든 고유값이 양수인 **완전 정부호(Totally definite / Positive definite)** 공간(부호수 $(n, 0)$, 구면처럼 유계·콤팩트함)과 양·음 방향이 섞인 **부정부호(Indefinite)** 공간(부호수 $(p, q), q > 0$, 쌍곡면처럼 무한히 뻗어 나감)의 기하학적 대비
  - **수반 연산자(Adjoint operator)** $\Theta^*$ ($\langle \Theta v, w \rangle = \langle v, \Theta^* w \rangle$) 및 부분공간 위로의 **직교 사영(Orthogonal projection)** $\operatorname{pr}_Z$
- **다룰 정리 및 보조정리**:
  - 코시-슈바르츠 부등식 $|\langle u, v \rangle|^2 \le \|u\|^2 \|v\|^2$ 및 평행사변형 법칙을 이용한 차의 노름 상계 $\|u - v\|^2 + \|u + v\|^2 = 2\|u\|^2 + 2\|v\|^2 \implies \|u - v\|^2 \le 2\|u\|^2 + 2\|v\|^2$ (`z_w`가 유니타리 연산자일 때 $\|(1 - z_w)u\|^2 \le 4\|u\|^2$)
  - 직교 분해와 피타고라스 정리: $v = \operatorname{pr}_Z v + v^\perp$로부터 $\|\operatorname{pr}_Z v\|^2 \le \|v\|^2$
- **이 절을 마치면 이해 가능한 `main_proof` 범위**:
  - [`main_proof` 제3장](../../main_proof/README.md) 3.1절의 에르미트 공간 사슬($X_j$: 정부호, $Y_j$: 부정부호) 구분, [`main_proof` 제5장](../../main_proof/README.md) 5.4절 명제 5.6(1) 증명에서 $f$개 인자 $\prod(1 - z_w)$가 노름 제곱을 최대 $4^f$배 증폭시키는 계산, [`main_proof` 제7장](../../main_proof/README.md) 7.2절 정리 7.2(4) 증명에서 가짜 리프트에 직교하는 벡터의 사영 노름 경계를 이해할 수 있다.

---

## 3. 그람 행렬식과 아다마르·피셔 부등식

- **도입 동기 및 직관**: 밑변과 높이가 수직일 때 직사각형의 넓이가 최대가 되고 옆으로 찌그러진 평행사변형은 넓이가 줄어들듯, $n$차원 공간에서도 벡터들이 서로 직교할 때 부피(그람 행렬식)가 최대가 되며 각 벡터 길이 제곱의 곱을 절대 넘지 못한다.
- **설명할 핵심 개념**:
  - 정사각 행렬의 **행렬식(Determinant)** $\det A$의 다중선형성(Multilinearity)과 곱셈 성질 $\det(AB) = \det(A)\det(B)$
  - 벡터 모임 $w = (w_1, \dots, w_m)$의 **그람 행렬(Gram matrix)** $M_{ik} = \langle w_i, w_k \rangle$과 **그람 행렬식(Gram determinant)** $\operatorname{Gram} = \det(\langle w_i, w_k \rangle) \ge 0$
  - 공부피 상계 기호 $\mathrm{cov}(y) \le c$의 기하학적 의미(로그 부피 상계: 모든 켤레 $\sigma$에서 그람 행렬식의 절댓값이 $e^c$ 이하)
- **다룰 정리 및 보조정리**:
  - 선형사상 아래의 그람 행렬식 변환 공식: $w_1, \dots, w_d$가 $V$($\dim V = d$)의 기저이고 $\Theta : V \to S$가 단사 선형사상이면, 행렬 곱에 의해
    $$
    \det(\langle \Theta w_i, \Theta w_k \rangle) = \det(\Theta^* \Theta) \cdot \det(\langle w_i, w_k \rangle)
    $$
    이며 $\Theta$의 단사성에 의해 $Z := \det(\Theta^* \Theta) > 0$이다 (기저 행렬 표현으로 직접 증명)
  - **아다마르 부등식(Hadamard's inequality)** (Hadamard, 1893) 및 **피셔 블록 부등식(Fischer's inequality)** (Fischer, 1908 — 증명은 [`appendix/02`](../../appendix/02_algebra_and_geometry_theorems/README.md) 연계): 양반정부호 에르미트 블록 행렬 $\begin{pmatrix} A & B \\ B^* & D \end{pmatrix}$에 대하여
    $$
    \det\begin{pmatrix} A & B \\ B^* & D \end{pmatrix} \le \det(A)\det(D), \qquad \det(\langle z_i, z_k \rangle)_{1 \le i,k \le n'} \le \prod_{i=1}^{n'} \|z_i\|^2
    $$
    및 외거듭제곱 $\bigwedge^n V$ 위에서의 코시-슈바르츠 부등식 $|\det(X^* G_0 Y)|^2 \le \det(X^* G_0 X)\det(Y^* G_0 Y)$
- **이 절을 마치면 이해 가능한 `main_proof` 범위**:
  - [`main_proof` 제3장](../../main_proof/README.md) **3.3절 명제 3.3(2)의 전체 진술과 증명**($\mathrm{cov}(z) \le n'h$ 및 $\mathrm{cov}(y, z) \le c + n'h$), **정리 3.4 증명 Step 1과 Step 3의 공부피 결합**, 그리고 [`main_proof` 제4장](../../main_proof/README.md) **4.3절 정리 4.2 증명(4)** 의 아다마르 공부피 상계 $\mathrm{cov}(y) \le n(\mathcal{M} - m\cdot\mathrm{rem} + \mathcal{L})$을 완전히 이해할 수 있다.
