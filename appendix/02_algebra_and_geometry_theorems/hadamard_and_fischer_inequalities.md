# 아다마르 행렬식 부등식, 피셔 블록 부등식, 외거듭제곱 코시-슈바르츠

> **상위 목차**: [`appendix/02_algebra_and_geometry_theorems/`](./README.md) | **연계 교과서**: [`textbook/00_bridge/04`단원](../../textbook/00_bridge/04_linear_algebra_and_hermitian_spaces.md)

## 출처 문헌 (References)

- **아다마르 부등식**: Jacques Hadamard, *Résolution d'une question relative aux déterminants*, Bull. Sci. Math. (2) **17** (1893), 240–246.
- **피셔 블록 부등식**: Ernst Fischer, *Über den Hadamardschen Determinantensatz*, Arch. Math. Phys. (3) **13** (1908), 32–40.
- **표준 현대 교재**: Roger A. Horn & Charles R. Johnson, *Matrix Analysis*, 2nd ed., Cambridge University Press (2012), Section 0.8.5 (Cauchy–Binet) & Section 7.8 (Theorem 7.8.5).

---

## 1. 정리의 정확한 진술

**정리 A (피셔 블록 부등식과 아다마르 행렬식 부등식)**
1. **피셔 부등식(Fischer's inequality)**: 양반정부호(Positive semidefinite) 에르미트 행렬 $M \in M_{n+n'}(\mathbb{C})$를 주대각 정사각 블록 $A \in M_n(\mathbb{C})$, $D \in M_{n'}(\mathbb{C})$와 비대각 블록 $B \in M_{n \times n'}(\mathbb{C})$로 분할하여 $M = \begin{pmatrix} A & B \\ B^* & D \end{pmatrix}$로 쓰면 다음 부등식이 성립한다.
   $$
   \det\begin{pmatrix} A & B \\ B^* & D \end{pmatrix} \le \det(A)\det(D)
   $$
2. **아다마르 부등식(Hadamard's inequality)**: 임의의 양반정부호 에르미트 행렬 $H = (H_{ik})_{1 \le i,k \le m}$에 대하여 $\det(H) \le \prod_{i=1}^{m} H_{ii}$이다. 특히 복소 내적공간의 벡터 $z_1, \dots, z_{n'}$의 그람 행렬 $H_{ik} = \langle z_i, z_k \rangle$에 적용하면 다음을 얻는다.
   $$
   \det\big(\langle z_i, z_k \rangle\big)_{1 \le i,k \le n'} \le \prod_{i=1}^{n'} \|z_i\|^2
   $$

**정리 B (외거듭제곱 코시-슈바르츠 부등식)**
양정부호 에르미트 행렬(주증명에서는 양정부호 유리수 대칭행렬) $G_0 \in M_{d_0}(\mathbb{C})$와 임의의 두 복소 행렬 $X, Y \in M_{d_0 \times n}(\mathbb{C})$에 대하여 다음 부등식이 성립한다.

$$
\big|\det(X^* G_0 Y)\big|^2 \le \det(X^* G_0 X)\det(Y^* G_0 Y)
$$

---

## 2. 핵심 증명 스케치 1: 슈어 여행렬(Schur Complement)을 통한 피셔·아다마르 부등식 증명

### Step 1: 엄격한 양정부호 행렬($M > 0$)의 블록 대각화

먼저 $M$이 엄격한 양정부호 행렬($v \neq 0 \implies v^* M v > 0$)인 경우를 증명하자. 이때 위쪽 부분블록 $A$와 아래쪽 부분블록 $D$ 역시 모두 양정부호여서 $\det A > 0$이고 역행렬 $A^{-1}$이 존재한다.

하삼각 블록 가우스 소거 행렬 $L := \begin{pmatrix} I_n & 0 \\ -B^* A^{-1} & I_{n'} \end{pmatrix}$을 정의하자. $L$은 대각 성분이 모두 $1$인 하삼각 행렬이므로 $\det L = 1$이고 $\det(L^*) = \overline{\det L} = 1$이다. 직접 블록 행렬 곱셈을 수행하면 비대각 블록이 완전히 소거된다.

$$
L \begin{pmatrix} A & B \\ B^* & D \end{pmatrix} L^* = \begin{pmatrix} I_n & 0 \\ -B^* A^{-1} & I_{n'} \end{pmatrix} \begin{pmatrix} A & B \\ B^* & D \end{pmatrix} \begin{pmatrix} I_n & -A^{-1} B \\ 0 & I_{n'} \end{pmatrix} = \begin{pmatrix} A & 0 \\ 0 & D - B^* A^{-1} B \end{pmatrix}
$$

우변 아래쪽 블록 $S := D - B^* A^{-1} B$를 $A$에 대한 **슈어 여행렬(Schur complement)이라** 부른다. 양변에 행렬식을 취하면 $\det L = \det L^* = 1$이므로

$$
\det(M) = \det(A)\det(D - B^* A^{-1} B)
$$

를 얻는다.

### Step 2: 슈어 여행렬과 $D$의 행렬식 비교

$M$이 양정부호이고 $L$이 가역이므로 합동 변환된 블록 대각행렬 $\mathrm{diag}(A, S)$도 양정부호여서 $S = D - B^* A^{-1} B$는 양정부호 에르미트 행렬이다($\det S > 0$). 한편 $A^{-1}$도 양정부호이므로, 임의의 벡터 $y \in \mathbb{C}^{n'}$에 대하여 $y^*(B^* A^{-1} B)y = (By)^* A^{-1} (By) \ge 0$이 성립한다. 즉 $Q := B^* A^{-1} B$는 양반정부호 에르미트 행렬이다.

양정부호 행렬 $S$는 양정부호 에르미트 제곱근 역행렬 $S^{-1/2}$을 가지므로, 등식 $D = S + Q$의 양쪽에 $S^{-1/2}$을 곱하면

$$
S^{-1/2} D S^{-1/2} = I_{n'} + S^{-1/2} Q S^{-1/2}
$$

가 된다. $S^{-1/2} Q S^{-1/2}$ 역시 양반정부호이므로 모든 고유값 $\lambda_1, \dots, \lambda_{n'} \ge 0$이다. 따라서 우변 $I_{n'} + S^{-1/2} Q S^{-1/2}$의 고유값들은 $1 + \lambda_j \ge 1$이며, 고유값들의 곱인 행렬식은

$$
\det(S^{-1/2} D S^{-1/2}) = \prod_{j=1}^{n'} (1 + \lambda_j) \ge 1
$$

을 만족한다. $\det(S^{-1/2} D S^{-1/2}) = \det(D) / \det(S)$이므로 $\det(S) \le \det(D)$이고, Step 1에 대입하면 $\det(M) = \det(A)\det(S) \le \det(A)\det(D)$가 증명된다(등호는 모든 $\lambda_j = 0$, 즉 $B = 0$일 때 성립한다).

### Step 3: 일반 양반정부호 행렬($M \ge 0$)로의 연속 확장 및 아다마르 부등식 유도

- $M$이 특이행렬일 수도 있는 일반 양반정부호 행렬일 때는 임의의 양수 $\varepsilon > 0$에 대하여 섭동 행렬 $M_\varepsilon := M + \varepsilon I_{n+n'}$을 생각한다. $M_\varepsilon$은 엄격한 양정부호이므로 Step 2에 의해 $\det(M_\varepsilon) \le \det(A + \varepsilon I_n)\det(D + \varepsilon I_{n'})$을 만족한다. 행렬식은 성분들의 다항식이어서 연속함수이므로 $\varepsilon \to 0^+$ 극한을 취하면 즉시 $\det(M) \le \det(A)\det(D)$를 얻는다.
- 마지막으로 $m \times m$ 양반정부호 행렬 $H$를 위쪽 $(m - 1) \times (m - 1)$ 블록과 오른쪽 아래 $1 \times 1$ 성분 $(H_{mm})$으로 나누어 피셔 부등식을 반복 적용하면 $\det(H) \le \prod_{i=1}^{m} H_{ii}$ (아다마르 부등식)가 귀납적으로 도출된다.

---

## 3. 핵심 증명 스케치 2: 코시-비네 공식을 통한 외거듭제곱 코시-슈바르츠 증명

1. **양정부호 제곱근 분해**: 양정부호 에르미트 행렬 $G_0 \in M_{d_0}(\mathbb{C})$는 스펙트럼 정리(또는 콜레스키 분해)에 의해 가역 행렬 $R \in M_{d_0}(\mathbb{C})$를 써서 $G_0 = R^* R$로 분해된다. $\widetilde{X} := RX \in M_{d_0 \times n}(\mathbb{C})$, $\widetilde{Y} := RY \in M_{d_0 \times n}(\mathbb{C})$로 놓으면
   $$
   X^* G_0 Y = \widetilde{X}^* \widetilde{Y}, \qquad X^* G_0 X = \widetilde{X}^* \widetilde{X}, \qquad Y^* G_0 Y = \widetilde{Y}^* \widetilde{Y}
   $$
   이다(만약 $n > d_0$이면 $X^* G_0 Y$의 계수가 최대 $d_0 < n$이므로 양변 행렬식이 모두 $0$이 되어 자명하다).
2. **코시-비네 공식(Cauchy–Binet formula) / 외거듭제곱 내적**: $n \le d_0$일 때, $\{1, 2, \dots, d_0\}$에서 크기 $n$인 행 부분집합 $I = \{i_1 < \dots < i_n\}$을 뽑아 만든 $n \times n$ 부분행렬을 $\widetilde{X}_I, \widetilde{Y}_I$라 쓰자. 선형대수학의 코시-비네 공식에 따르면 두 직사각 행렬 곱의 행렬식은 대응하는 $n \times n$ 소행렬식(Minor)들의 곱의 합으로 전개된다(기하학적으로는 외거듭제곱 공간 $\bigwedge^n \mathbb{C}^{d_0}$에서 쐐기곱 벡터 $\tilde{x}_1 \wedge \dots \wedge \tilde{x}_n$의 표준 정규직교 좌표 성분이 바로 $\det(\widetilde{X}_I)$이다).
   $$
   \det(\widetilde{X}^* \widetilde{Y}) = \sum_{|I| = n} \det\big((\widetilde{X}^*)_{[n], I}\big) \det(\widetilde{Y}_I) = \sum_{|I| = n} \overline{\det(\widetilde{X}_I)} \det(\widetilde{Y}_I)
   $$
   특히 $\widetilde{Y} = \widetilde{X}$와 $\widetilde{X} = \widetilde{Y}$를 각각 대입하면
   $$
   \det(\widetilde{X}^* \widetilde{X}) = \sum_{|I| = n} \big|\det(\widetilde{X}_I)\big|^2, \qquad \det(\widetilde{Y}^* \widetilde{Y}) = \sum_{|I| = n} \big|\det(\widetilde{Y}_I)\big|^2
   $$
   이다.
3. **표준 코시-슈바르츠 적용**: 크기 $\binom{d_0}{n}$인 유한 합 $\sum_{|I|=n} \overline{a_I} b_I$ ($a_I := \det(\widetilde{X}_I)$, $b_I := \det(\widetilde{Y}_I)$)에 [`00_bridge/04`단원 정리 4.3(1)](../../textbook/00_bridge/04_linear_algebra_and_hermitian_spaces.md)의 복소 코시-슈바르츠 부등식을 그대로 적용하면
   $$
   \big|\det(X^* G_0 Y)\big|^2 = \left|\sum_{|I| = n} \overline{a_I} b_I\right|^2 \le \left(\sum_{|I| = n} |a_I|^2\right)\left(\sum_{|I| = n} |b_I|^2\right) = \det(X^* G_0 X)\det(Y^* G_0 Y)
   $$
   가 되어 증명이 완결된다.

---

## 4. 주증명(`main_proof/`)에서의 활용 위치

1. **[제3장 3.3절 명제 3.3(2) 공부피 상계 및 켤레 쌍대성](../../main_proof/03_admissible_data_and_lattice_heights.md)**:
   - 정리 B에 $X = \mathrm{coord}_{\sigma'}(y)$, $Y = \mathrm{coord}_\sigma(y)$를 대입해 $\mathrm{cov}(y) \le c \implies |\sigma(\det(\langle \Theta_1 y_i, \Theta_1 y_k \rangle))| \le e^c$를 유도한다.
   - 정리 A(2)(아다마르 부등식)로 보조 벡터들의 공부피 $\mathrm{cov}(z) \le n'h$를 얻고, 정리 A(1)(피셔 부등식)로 전체 완비 기저의 공부피 $\mathrm{cov}(y, z) \le c + n'h$를 결합한다(상세 검산은 [`00_bridge/04`단원 3.5절](../../textbook/00_bridge/04_linear_algebra_and_hermitian_spaces.md) 수록).
2. **[제3장 3.3절 정리 3.4(비틀린 격자 곱 공식) 증명 Step 3](../../main_proof/03_admissible_data_and_lattice_heights.md)**: 위 피셔 결합을 $h = b_{\mathrm{short}}$에 적용해 $|\sigma(\mathrm{Gram}(1))| \le \exp(c + n'b_{\mathrm{short}})$를 얻는다.
3. **[제4장 4.3절 정리 4.2(주 부등식) 증명(4)](../../main_proof/04_core_theorems_and_closure.md)**: 정리 A(1)과 정리 B로 추출한 $n$개의 짧은 선형독립 벡터 $y_1, \dots, y_n$에 아다마르 부등식을 적용하여 공부피 상계 $\mathrm{cov}(y) \le n(\mathcal{M} - m\cdot\mathrm{rem} + \mathcal{L})$을 도출한다.
