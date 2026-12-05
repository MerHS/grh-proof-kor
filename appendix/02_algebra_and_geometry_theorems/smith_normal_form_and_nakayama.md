# 부치환 위의 스미스 표준형, 나카야마 보조정리, 아미츠르 항등식과 피팅 아이디얼

> **상위 목차**: [`appendix/02_algebra_and_geometry_theorems/`](./README.md) | **연계 교과서**: [`textbook/04_padic_and_adelic_heights/02`단원](../../textbook/04_padic_and_adelic_heights/02_modules_colength_and_smith_form.md)

## 출처 문헌 (References)

- **스미스 표준형**: Henry J. S. Smith, *On systems of linear indeterminate equations and congruences*, Phil. Trans. R. Soc. London **151** (1861), 293–326.
- **피팅 아이디얼**: Hans Fitting, *Die Determinantenideale eines Moduls*, Jahresber. Deutsch. Math.-Verein. **46** (1936), 195–228.
- **나카야마 보조정리**: Goro Azumaya (1951); Tadasi Nakayama, *On local rings*, Bull. Amer. Math. Soc. **57** (1951), 82–91.
- **아미츠르 특성다항식 항등식**: Shimshon A. Amitsur, *On the characteristic polynomial of a sum of matrices*, Linear and Multilinear Algebra **8** (1980), 177–182.
- **표준 현대 교재**: Serge Lang, *Algebra*, Revised 3rd ed., Springer (2002), Chapter III §7 & Chapter X §4; David Eisenbud, *Commutative Algebra with a View Toward Algebraic Geometry*, Springer (1995), Chapter 4 & Chapter 20.

---

## 1. 정리의 정확한 진술

가환 정역 $O$가 모든 $a, b \in O$에 대하여 $a \mid b$ 또는 $b \mid a$를 만족할 때 $O$를 **부치 정역(Valuation domain)이라** 부른다. 특히 비영 아이디얼들이 모두 균일화 원소(Uniformizer) $\varpi \in O$의 거듭제곱 $(\varpi^k)$ ($k \in \mathbb{Z}_{\ge 0}$)으로만 이루어져 정수 부치 $v : O \setminus \{0\} \to \mathbb{Z}_{\ge 0}$을 갖는 주 아이디얼 정역을 **이산부치환(Discrete valuation ring, DVR)이라** 부른다.

**정리 A (부치 정역 위의 스미스 표준형과 DVR 몫가군 길이 상계)**
1. **스미스 표준형(Smith normal form)**: 부치 정역 $O$ 위의 임의의 행렬 $m \in M_{r \times n}(O)$에 대하여 가역행렬 $Q \in GL_r(O)$와 $P \in GL_n(O)$가 존재하여
   $$
   m = Q\,\mathrm{diag}(a_1, a_2, \dots, a_{\min(r,n)})\,P \qquad (a_1 \mid a_2 \mid \dots \mid a_{\min(r,n)})
   $$
   로 대각화된다. 이때 대각 성분 $a_j \in O$들을 $m$의 **초등인자(Elementary divisors)라** 부르며, $r = n$일 때 $\det Q, \det P \in O^\times$이므로 $(\det m) = (a_1 a_2 \cdots a_n)$이다.
2. **DVR 가군 길이 상계**: $O$가 이산부치환(부치 $v$)이고 $M$이 유한생성 $O$-가군일 때, 부분가군 $N \subseteq V$에 대해 $\phi_1, \dots, \phi_n$을 $M$의 생성원이라 하자. 만약 정사각 행렬 $m \in M_n(O)$가 모든 $i$에 대해 $\sum_{k=1}^n m_{ik}\phi_k \in N$을 만족하고 $\det m \mid z$ ($z \in O \setminus \{0\}$)라면, 상대 가군 길이(조르당-횔더 합성열의 길이)는 다음 부등식을 만족한다.
   $$
   \ell_O\big(M / (M \cap N)\big) \le v(\det m) \le v(z)
   $$

**정리 B (나카야마 보조정리, 피팅 아이디얼 소멸성, 아미츠르 공식 — 제5·7장 예비)**
1. **나카야마 보조정리(Nakayama's lemma)**: 국소환 $(R, \mathfrak{m})$ 위의 유한생성 가군 $M$이 $\mathfrak{m}M = M$을 만족하면 $M = 0$이다. 따름정리로서 부분가군 $N \subseteq M$이 $N + \mathfrak{m}M = M$을 만족하면 $N = M$이다.
2. **피팅 아이디얼(Fitting ideal) 소멸성**: 가환환 $R$ 위의 유한 표시 가군 $M = \mathrm{coker}(R^r \xrightarrow{A} R^n)$의 $0$차 피팅 아이디얼 $\mathrm{Fitt}_0(M)$은 $A$의 모든 $n \times n$ 소행렬식(Minor)들이 생성하는 아이디얼이다($r < n$이면 $0$). 항상 $\mathrm{Fitt}_0(M) \cdot M = 0$이 성립한다.
3. **아미츠르 공식(Amitsur's identity)**: 가환 $R$-결합대수로 가는 표현 $\rho : A \to M_d(R)$에서 모든 $x \in A$의 대각합 $\mathrm{tr}\,\rho(x)$가 아이디얼 $I \subseteq R$에 속하거나 주어진 함수와 법 $I$로 합동이면(표수 $0$ 또는 $d!$이 가역일 때 뉴턴 거듭제곱 합 공식, 일반 표수에서는 아미츠르의 비가환 린든 단어 전개에 의해), 특성다항식 $\det(T \cdot I_d - \rho(x))$의 계수들도 대각합 다항식들로 결정된다.

---

## 2. 핵심 증명 스케치: 최소 부치 피벗 가우스 소거를 통한 스미스 표준형 증명

일반 유클리드 정역(예: $\mathbb{Z}$)에서는 유클리드 호제법을 반복해 최대공약수를 만들지만, **부치 정역 $O$ 위에서는 호제법조차 필요 없이 단 한 번의 피벗 교환으로 즉시 소거가 끝난다.** (이 성질 덕분에 주증명 제3.3절의 거대 비-이산 부치환 $\mathcal{O}_\iota$ 위에서도 스미스 표준형이 그대로 성립한다.)

1. **최대 아이디얼 피벗 선택**: $m = (m_{ij}) \in M_{r \times n}(O)$가 영행렬이 아닐 때, 유한 개의 성분들 중 생성 아이디얼 $(m_{i_0 j_0})$가 가장 큰 원소 $a_1 := m_{i_0 j_0} \neq 0$을 고른다(부치 정역에서는 임의의 두 주 아이디얼 사이에 포함 관계가 있으므로 유한 집합에는 반드시 최대 주 아이디얼이 존재한다). 행 교환과 열 교환(가역 순열행렬 곱)으로 $a_1$을 $(1, 1)$ 위치로 옮긴다.
2. **분모 없는 행·열 완전 소거**: 최대성 $(m_{ij}) \subseteq (a_1)$에 의해 행렬의 **모든** 성분은 $a_1$의 배수이다. 특히 첫째 열의 $m_{i1} = c_i a_1$ ($c_i \in O$, $i \ge 2$)에 대하여 $1$행에 $-c_i$를 곱해 $i$행에 더하면 $(i, 1)$ 성분이 $0$이 되고, 이어서 첫째 행의 새로운 성분 $m'_{1j} = d_j a_1$ ($d_j \in O$, $j \ge 2$)에 대하여 $1$열에 $-d_j$를 곱해 $j$열에 더하면 $1$행과 $1$열의 비대각 성분이 전부 $0$이 되어 $\begin{pmatrix} a_1 & 0 \\ 0 & m_1 \end{pmatrix}$ 꼴로 쪼개진다(이때 나머지 블록 $m_1$의 성분들은 원래 성분들의 $O$-선형결합이므로 여전히 모두 $a_1$의 배수이다).
3. **귀납 완결 및 가군 길이 계산**: $(r - 1) \times (n - 1)$ 부분행렬 $m_1$에 같은 과정을 귀납 적용하면 $a_1 \mid a_2 \mid \dots$인 대각 행렬을 얻는다. 특히 DVR 위에서 $m = Q\,\mathrm{diag}(a_1, \dots, a_n)\,P$ ($P, Q \in GL_n(O)$)라 하면, $\psi := P\phi$ 역시 $M$을 생성하고 $Q^{-1}(m\phi) = \mathrm{diag}(a_j)\psi$의 각 성분 $a_j \psi_j$가 $Q^{-1}$의 $O$-선형성에 의해 $M \cap N$에 속한다. 따라서 전사 준동형사상 $\bigoplus_{j=1}^n O/(a_j) \twoheadrightarrow M/(M \cap N)$이 존재하며, DVR에서 $\ell_O(O/(a_j)) = v(a_j)$이고 가군 길이는 몫에 대해 단조이므로 $\ell_O(M/(M \cap N)) \le \sum_{j=1}^n v(a_j) = v(\det m) \le v(z)$를 얻는다.

*(참고: 정리 B(1)의 나카야마 보조정리는 생성원 $e_1, \dots, e_n$에 대해 $(I_n - B)e = 0$ ($B \in M_n(\mathfrak{m})$)에서 크라메르 공식 $\det(I_n - B) \equiv 1 \pmod{\mathfrak{m}} \implies \det(I_n - B) \in R^\times$로 즉시 증명되며, 여인수 행렬 $\mathrm{adj}(A) A = (\det A)I_n$을 모든 $n \times n$ 부분행렬에 적용하면 정리 B(2)의 피팅 소멸성 $\mathrm{Fitt}_0(M)\cdot M = 0$도 바로 따라 나온다.)*

---

## 3. 주증명(`main_proof/`)에서의 활용 위치

1. **[제3장 3.3절 명제 3.2(3)](../../main_proof/03_admissible_data_and_lattice_heights.md)**: 부치 정역 위의 좌표별 스미스 표준형을 통해 유한 부분집합 $s \subset V$에 대해 $(N + zV)$가 $(N + \mathrm{span}_O s)$ 안에서 $z^{|s|}$을 나누는 공길이를 가짐을 보이고, DVR 위에서 공길이 가분성을 가군 길이 $\ell_O(M/N) \le v(z)$로 번역한다.
2. **제5장 5.3절 정리 5.4(1) 및 제7장 7.3절 정리 7.4(1)**: 예외적 소수에서의 헤케 연산자 초등인자 경계(스미스 표준형)와 갈루아 변형환 위 가짜 리프트 가군의 피팅 아이디얼 소멸 연산자 $\Lambda$ 구성에 핵심적으로 사용된다.
