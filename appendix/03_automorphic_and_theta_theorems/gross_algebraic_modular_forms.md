# 그로스의 완전 정부호 군 위 대수적 보형 형식

> **상위 목차**: [`appendix/03_automorphic_and_theta_theorems/`](./README.md) | **연계 교과서**: [`textbook/05_unitary_modular_forms_overview/01`단원](../../textbook/05_unitary_modular_forms_overview/01_hermitian_chains_and_unitary_groups.md), [`02`단원](../../textbook/05_unitary_modular_forms_overview/02_algebraic_modular_forms_and_poincare.md)

## 출처 문헌 (References)

- **대수적 보형 형식 정식화**: Benedict H. Gross, *Algebraic modular forms*, Israel J. Math. **113** (1999), 61–93.
- **산술 몫공간의 유한성**: Armand Borel & Harish-Chandra, *Arithmetic subgroups of algebraic groups*, Ann. of Math. (2) **75** (1962), 485–535.
- **유니타리 군과 에르미트 격자 류 이론**: Goro Shimura, *Arithmetic and Analytic Theories of Quadratic Forms and Clifford Groups*, Mathematical Surveys and Monographs **109**, AMS (2004).

---

## 1. 정리의 정확한 진술

CM 체 $E$와 그 완전 실수 부분체 $E^+$에 대하여, $X$를 $E / E^+$ 위의 계수 $n$인 **완전 정부호(Totally definite)** 에르미트 공간이라 하자(즉, $E^+$의 모든 실수 매장 아래서 에르미트 형식이 양정부호이다). 대수군 $G := U(X)$를 $E^+$ 위의 유니타리 군이라 하고, $\mathbb{A}_{E^+, f}$를 $E^+$의 유한 아델 환, $K_f \subset G(\mathbb{A}_{E^+, f})$를 열린 콤팩트 합동 부분군, $(W_\kappa, \rho_\kappa)$를 주어진 무한 자리 가중치 $\kappa$에 대응하는 유한차원 대수적 표현(바일 가군, Weyl module)이라 하자.

**정리 A (이중 잉여류의 유한성과 유한차원 벡터 표현)**
1. 무한 자리 실수 점들의 군 $G(E^+ \otimes_{\mathbb{Q}} \mathbb{R}) \cong \prod_{v \mid \infty} U(n)$은 콤팩트 리 군이며, 산술 이중 잉여류 집합(기하학적으로 레벨 $K_f$ 구조를 갖춘 에르미트 격자들의 동형류 집합)
   $$
   \mathcal{C}(K_f) := G(E^+) \backslash G(\mathbb{A}_{E^+, f}) / K_f
   $$
   는 **유한집합** 이다.
2. 각 이중 잉여류 대표원 $g_c \in G(\mathbb{A}_{E^+, f})$ ($c \in \mathcal{C}(K_f)$)에 대하여 산술 안정자군 $\Gamma_c := G(E^+) \cap g_c K_f g_c^{-1}$은 이산 부분군인 동시에 콤팩트 군 $G(E^+ \otimes_{\mathbb{Q}} \mathbb{R})$ 안에 매장되므로 **유한군** 이다.
3. 레벨 $K_f$, 가중치 $W_\kappa$의 **대수적 보형 형식(Algebraic modular forms)** 공간 $\mathcal{M}(G, K_f, W_\kappa)$는 대표원에서의 함수값 평가 사상 $\varphi \mapsto \big(\varphi(g_c)\big)_{c \in \mathcal{C}(K_f)}$에 의해 유한차원 직합 공간
   $$
   \mathcal{M}(G, K_f, W_\kappa) \xrightarrow{\;\sim\;} \bigoplus_{c \in \mathcal{C}(K_f)} W_\kappa^{\Gamma_c}
   $$
   과 표준적으로 동형이다.

**정리 B (주레벨 합동 부분군의 안정자군 자명성과 유리수 그람 내적)**
완전 정부호 격자 $\Lambda \subset X$와 충분히 큰 소수 $p_0$(특히 $E$ 안의 단위근 차수보다 큰 소수, 주증명에서는 $p_0 \ge b^{10} > q_1 + 1$)를 나누는 주레벨 아이디얼 $M$에 대하여, $K_f$가 $\mathfrak{p}_0 \mid p_0$에서 주합동 조건 $k \equiv I_n \pmod{\mathfrak{p}_0}$을 포함한다고 가정하자.
1. **자유 작용(Neatness / Trivial stabilizers)**: 모든 대표원 $c \in \mathcal{C}(K_f)$에서 유한 안정자군이 자명군 $\Gamma_c = \{1\}$로 소멸한다. 따라서 $\mathcal{M}(G, K_f, W_\kappa) \cong \bigoplus_{c \in \mathcal{C}(K_f)} W_\kappa$이다.
2. **유리수 양정부호 그람 행렬과 $\ell$-진 내적 적분성**: 바일 가군 $W_\kappa$의 표준 유리가능(Rational/Integral) 기저 좌표계를 택하면, 정규화된 페테르손 내적 $\langle \varphi, \varphi' \rangle_{\mathbb{C}} = \sum_{c \in \mathcal{C}(K_f)} \langle \varphi(g_c), \varphi'(g_c) \rangle_{W_\kappa}$는 분모 인자 $|\Gamma_c|$ 없이 **양정부호 유리수 행렬 $G_0 \in M_{d_0}(\mathbb{Q})$** 로 표현되며, 바일 좌표계에서 $\mathcal{O}_\iota$-적분인 격자 원소들($\varphi \in \Lambda_\iota, \varphi' \in \Lambda_{\bar{\iota}}$) 사이의 내적은 모든 소수 $\ell$에서 자동으로 $\|\langle \varphi, \varphi' \rangle_{\mathbb{C}}\|_\iota \le 1$ (또는 고정된 바일 정규화 안에서 적분성)을 만족한다.

---

## 2. 핵심 증명 스케치: 왜 완전 정부호 군에서는 보형 형식이 유한차원 배열이 되는가?

1. **콤팩트성과 이산성의 교집합 = 유한성**: 일반적인 부정부호 군(예: $SL_2(\mathbb{R})$이나 $U(Y_0)$)에서는 실수 대칭공간이 무한히 뻗어 나가는 비콤팩트 쌍곡 공간이어서 보형 형식이 라플라시안 미분방정식의 무한급수 해로 정의된다. 반면 완전 정부호 공간 $X$에서는 노름 조건 $\sum_{i=1}^n |z_i|^2 = 1$이 유계 닫힌집합(구면)을 정의하므로 실수 점 군 $\prod_{v \mid \infty} U(n)$이 **콤팩트** 하다. 보렐-하리시찬드라 정리에 의해 산술 이중 잉여류 $\mathcal{C}(K_f)$는 유한 개의 점으로 이루어지며, 이산 부분군 $G(E^+)$와 콤팩트 열린 집합 $G(\mathbb{R}) \times g_c K_f g_c^{-1}$의 교집합인 $\Gamma_c$는 콤팩트 공간 속의 이산집합이므로 반드시 **유한집합** 이다.
2. **주레벨 합동 조건이 유한 안정자군을 죽이는 원리 (민코프스키 보조정리의 유체 변형)**: 만약 $\gamma \in \Gamma_c$가 비자명 유한 위수 원소라면, $\gamma$의 고유값들은 $E$의 대수적 확장 위에서 단위원 위의 단위근 $\zeta$들이며 특성다항식 $P_\gamma(T) \in \mathcal{O}_E[T]$는 합동 조건 $\gamma \equiv I_n \pmod{\mathfrak{p}_0}$ 때문에 $(T - 1)^n \pmod{\mathfrak{p}_0}$와 합동이다. 만약 $\gamma \neq I_n$이라면(유한 위수 행렬은 대각화 가능하므로) $1$이 아닌 단위근 고유값 $\zeta \neq 1$이 존재한다. 그러나 $1$이 아닌 유한 위수 단위근에 대해 원분 다항식 관계식 $\prod_{\zeta^d = 1, \zeta \neq 1}(1 - \zeta) = d$ (여기서 차수 $d$는 체 차수 경계에 의해 작은 수들로 제한됨, 주증명 수준에서는 $p_0 \ge b^{10}$이 모든 가능한 단위근 위수를 압도함)를 생각하면, $p_0$가 충분히 클 때 $1 - \zeta$가 $\mathfrak{p}_0$ 위에서 $0$과 합동이 될 수 없다. 따라서 모든 고유값이 $1$이어서 $\gamma = I_n$, 즉 $\Gamma_c = \{1\}$이다.
3. **분모 없는 적분 내적**: 일반적으로 완전 정부호 보형 형식의 내적 공식은 $\sum_{c \in \mathcal{C}(K_f)} \frac{1}{|\Gamma_c|} \langle \varphi(g_c), \varphi'(g_c) \rangle$이어서 $|\Gamma_c|$의 소인수들에서 $\ell$-진 분모가 튀어나올 위험이 있다. 그러나 2단계에서 $|\Gamma_c| = 1$로 만들었기 때문에 모든 대표원 가중치가 정확히 $1$이 되어, 바일 가군 위의 적분 쌍대 내적이 아무런 분모 손실 없이 전체 보형 형식 공간의 적분 내적 공리 $\|\langle \varphi, \varphi' \rangle\|_\iota \le 1$로 직결된다.

---

## 3. 주증명(`main_proof/`)에서의 활용 위치

1. **[제3장 3.1절(3)](../../main_proof/03_admissible_data_and_lattice_heights.md) 및 [3.3절](../../main_proof/03_admissible_data_and_lattice_heights.md)**: 완전 정부호 군 $U(X_0)$ 위의 원천 보형 형식 공간 $V_X$와 분기 부분공간 $V_X^{\mathrm{ram}}$을 정의하고, 제3.3절 비틀린 격자의 자명한 공간 $S(1)$이 양정부호 유리수 행렬 $G_0 \in M_{d_0}(\mathbb{Q})$를 갖는 근거를 제공한다.
2. **[제4장 4.1절 목표 비틀린 격자](../../main_proof/04_core_theorems_and_closure.md)**: 부정부호 목표 공간 $V_Y$ (군 $U(Y_0)$ 위) 자체는 비콤팩트 공간 위에 살지만, 하단 사슬을 따라 $m$번 세타 리프트한 종착역 $\Theta_\vartheta : V_Y \hookrightarrow S(\vartheta)$는 **완전 정부호 군 $U(Y_m)$ 위의 대수적 보형 형식 공간** 이다. 여기서 주레벨 $M = p_0 p_1 \in [b^{20}, b^{22}]$이 모든 이중 잉여류 안정자군을 자명하게($\Gamma_c = \{1\}$) 만들어 주어, 제3.3절 정리 3.4가 요구하는 적분 내적 공리 $\|\langle \varphi, \varphi' \rangle_{\mathbb{C}}\|_\iota \le 1$과 바일 값 좌표의 유리수 그람 행렬 구조가 자동으로 성립한다.
