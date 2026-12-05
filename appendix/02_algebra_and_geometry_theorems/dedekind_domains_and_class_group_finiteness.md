# 원분 다항식의 기약성, 데데킨트 정역의 소수 분해, 아이디얼 유군의 유한성

> **상위 목차**: [`appendix/02_algebra_and_geometry_theorems/`](./README.md) | **연계 교과서**: [`textbook/03_algebraic_number_theory/01`단원](../../textbook/03_algebraic_number_theory/01_quadratic_and_cyclotomic_cm_fields.md), [`02`단원](../../textbook/03_algebraic_number_theory/02_ideals_splitting_and_class_group.md)

## 출처 문헌 (References)

- **원분 다항식의 기약성**: Carl Friedrich Gauss, *Disquisitiones Arithmeticae*, Art. 341 (1801, 소수 차수); Leopold Kronecker, *Mémoire sur les facteurs irréductibles de l'expression $x^n - 1$*, J. Math. Pures Appl. **19** (1854), 177–192; Richard Dedekind (1857, 일반 차수 $n$).
- **아이디얼 유일 소인수분해 및 분해 판정법**: Ernst Eduard Kummer (1847, 이상수 도입); Richard Dedekind, *Supplement XI to Dirichlet's Vorlesungen über Zahlentheorie*, 2nd–4th eds. (1871–1894); *Über den Zusammenhang zwischen der Theorie der Ideale und der Theorie der höheren Congruenzen*, Abh. Königl. Ges. Wiss. Göttingen **23** (1878), 1–23.
- **볼록체 격자점 정리와 유군의 유한성**: Hermann Minkowski, *Geometrie der Zahlen*, Teubner, Leipzig (1896).
- **표준 현대 교재**: Jürgen Neukirch, *Algebraic Number Theory*, Springer (1999), Chapter I (§§2, 3, 6, 8, 10) & Chapter III (§2); Lawrence C. Washington, *Introduction to Cyclotomic Fields*, 2nd ed., Springer (1997), Chapter 2.

---

## 1. 정리의 정확한 진술

**정리 A (원분 다항식의 기약성, 정수환, 서로소 원분체의 선형독립성)**
임의의 양의 정수 $n \ge 1$에 대하여 $\zeta_n := e^{2\pi i / n}$이라 하고 $n$차 원분 다항식을 $\Phi_n(X) := \prod_{w \in \mu_n^*}(X - w) \in \mathbb{Z}[X]$라 하자.
1. $\Phi_n(X)$는 유리수체 $\mathbb{Q}$ 위에서 차수 $\varphi(n)$인 기약다항식이며, 원분체 $\mathbb{Q}(\zeta_n)$의 확장 차수는 $[\mathbb{Q}(\zeta_n) : \mathbb{Q}] = \varphi(n)$이고 갈루아 군은 표준 동형사상
   $$
   \mathrm{Gal}(\mathbb{Q}(\zeta_n)/\mathbb{Q}) \xrightarrow{\;\sim\;} (\mathbb{Z}/n\mathbb{Z})^\times, \qquad (\zeta_n \mapsto \zeta_n^a) \longmapsto (a \bmod n)
   $$
   을 갖는다.
2. 원분체 $\mathbb{Q}(\zeta_n)$의 대수적 정수환은 거듭제곱 기저로 생성되는 단항 정수환 $\mathcal{O}_{\mathbb{Q}(\zeta_n)} = \mathbb{Z}[\zeta_n]$이며, 절대 판별식 $d_{\mathbb{Q}(\zeta_n)}$을 나누는 소수는 $n$의 소인수뿐이다.
3. 서로소인 두 양의 정수 $m, n$ ($\gcd(m, n) = 1$)에 대하여 $\mathbb{Q}(\zeta_m) \cap \mathbb{Q}(\zeta_n) = \mathbb{Q}$이며, 합성체 $\mathbb{Q}(\zeta_m, \zeta_n) = \mathbb{Q}(\zeta_{mn})$의 차수는 $\varphi(mn) = \varphi(m)\varphi(n)$이다. 나아가 판별식이 서로소인 두 수체 $K, L$ ($\gcd(d_K, d_L) = 1$)에 대하여 합성체 $KL$의 정수환은 $\mathcal{O}_{KL} = \mathcal{O}_K \cdot \mathcal{O}_L$이고 절대 판별식은
   $$
   d_{KL} = d_K^{[L:\mathbb{Q}]} \, d_L^{[K:\mathbb{Q}]}
   $$
   을 만족한다. 특히 $d \equiv 7 \pmod 8$인 소수와 $\gcd(q_1, d) = 1$인 양의 정수 $q_1$에 대하여, $K = \mathbb{Q}(\sqrt{-d}) \subset \mathbb{Q}(\zeta_d)$와 $\mathbb{Q}(\zeta_{q_1})$은 $\mathbb{Q}$ 위에서 선형독립($K \cap \mathbb{Q}(\zeta_{q_1}) = \mathbb{Q}$)이며, $E = K(\zeta_{q_1})$은 $\mathcal{O}_E = \mathcal{O}_K[\zeta_{q_1}]$과 $|d_E| = d^{\varphi(q_1)} |d_{\mathbb{Q}(\zeta_{q_1})}|^2$을 만족한다.

**정리 B (데데킨트 정역의 아이디얼 유일 소인수분해와 데데킨트-쿠머 분해 판정법)**
대수적 수체 $F$ ($[F : \mathbb{Q}] < \infty$)의 대수적 정수환 $\mathcal{O}_F$는 데데킨트 정역(Dedekind domain)을 이루며 다음 성질을 만족한다.
1. **아이디얼의 유일 소인수분해**: $0$이 아닌 모든 진 아이디얼 $\mathfrak{a} \subsetneq \mathcal{O}_F$는 유한 개의 소 아이디얼(Prime ideal)들의 곱
   $$
   \mathfrak{a} = \mathfrak{p}_1^{e_1} \mathfrak{p}_2^{e_2} \cdots \mathfrak{p}_g^{e_g} \qquad (e_i \ge 1)
   $$
   으로 표현되며, 이 분해는 곱하는 순서를 제외하면 유일하다.
2. **데데킨트-쿠머 정리 (Dedekind–Kummer Theorem)**: $\alpha \in \mathcal{O}_F$가 $F = \mathbb{Q}(\alpha)$를 생성하고 최소다항식이 $f(X) \in \mathbb{Z}[X]$라 하자. 유리 소수 $p$가 지표 $[\mathcal{O}_F : \mathbb{Z}[\alpha]]$를 나누지 않으면, $f(X) \bmod p \in \mathbb{F}_p[X]$의 기약다항식 인수분해
   $$
   f(X) \equiv \bar{g}_1(X)^{e_1} \cdots \bar{g}_r(X)^{e_r} \pmod p
   $$
   (단, 각 $g_i(X) \in \mathbb{Z}[X]$는 $\bar{g}_i$의 최고차항 계수 $1$인 들어올림)는 주 아이디얼 $p\mathcal{O}_F$의 소 아이디얼 분해와 정확히 일치한다:
   $$
   p\mathcal{O}_F = \mathfrak{p}_1^{e_1} \cdots \mathfrak{p}_r^{e_r}, \qquad \mathfrak{p}_i := (p, g_i(\alpha)) = p\mathcal{O}_F + g_i(\alpha)\mathcal{O}_F, \qquad N(\mathfrak{p}_i) := |\mathcal{O}_F / \mathfrak{p}_i| = p^{\deg \bar{g}_i}.
   $$

**정리 C (민코프스키 볼록체 격자점 정리와 아이디얼 유군의 유한성)**
1. **민코프스키 볼록체 정리 (Minkowski's Convex Body Theorem, 1896)**: 유클리드 공간 $\mathbb{R}^N$ 안의 완전 계수 격자 $\Lambda \subset \mathbb{R}^N$의 기본 영역 부피를 $\mathrm{covol}(\Lambda)$라 하자. 원점에 대해 대칭($-C = C$)이고 볼록(Convex)한 유계 집합 $C \subset \mathbb{R}^N$의 부피가
   $$
   \mathrm{vol}(C) > 2^N \mathrm{covol}(\Lambda)
   $$
   이면(또는 $C$가 콤팩트일 때 $\mathrm{vol}(C) \ge 2^N \mathrm{covol}(\Lambda)$이면), $C$ 안에는 원점이 아닌 격자점 $0 \neq x \in C \cap \Lambda$가 적어도 하나 존재한다.
2. **아이디얼 유군의 유한성**: 수체 $F$의 $0$ 아닌 분수 아이디얼들의 곱셈군 $\mathcal{I}_F$를 주 분수 아이디얼 부분군 $\mathcal{P}_F := \{x\mathcal{O}_F : x \in F^\times\}$로 나눈 몫군인 **아이디얼 유군(Ideal class group)**
   $$
   \mathrm{Cl}(\mathcal{O}_F) := \mathcal{I}_F / \mathcal{P}_F
   $$
   는 항상 **유한 아벨군** 이다. 즉, 유수(Class number) $h_F := |\mathrm{Cl}(\mathcal{O}_F)| < \infty$는 유한한 자연수이다.

**정리 D (상대 상이 아이디얼의 오일러 공식과 탑 판별식)**
수체 확장 $L / K$에서 $\mathcal{O}_L = \mathcal{O}_K[\alpha]$이고 $\alpha$의 $K$ 위 최소다항식이 $g(X) \in \mathcal{O}_K[X]$이면, 대각합 쌍대 격자 $\mathcal{O}_L^\vee := \{x \in L : \mathrm{Tr}_{L/K}(x\mathcal{O}_L) \subseteq \mathcal{O}_K\}$의 역아이디얼로 정의되는 **상대 상이 아이디얼(Relative different ideal)** $\mathfrak{D}_{L/K} := (\mathcal{O}_L^\vee)^{-1}$은 단일 원소 $g'(\alpha)$로 생성되는 주 아이디얼이다:
$$
\mathfrak{D}_{L/K} = g'(\alpha)\mathcal{O}_L.
$$
또한 체의 탑 $\mathbb{Q} \subseteq K \subseteq L$에 대하여 상이 아이디얼은 곱셈 추이성 $\mathfrak{D}_{L/\mathbb{Q}} = \mathfrak{D}_{L/K} \cdot (\mathfrak{D}_{K/\mathbb{Q}}\mathcal{O}_L)$을 만족하며, 절대 노름을 취하면 $|d_L| = |d_K|^{[L:K]} \cdot N_{K/\mathbb{Q}}\big(N_{L/K}(\mathfrak{D}_{L/K})\big)$을 얻는다.

---

## 2. 핵심 증명 스케치 1: 데데킨트의 프로베니우스 합동과 원분 다항식 기약성 (정리 A)

1. **원분 다항식 $\Phi_n(X)$의 기약성 (Dedekind, 1857)**:
   $\zeta = \zeta_n$의 $\mathbb{Q}$ 위 최소다항식을 $f(X) \in \mathbb{Z}[X]$라 하자. $\zeta$는 $\Phi_n(X) \in \mathbb{Z}[X]$의 근이므로 가우스 보조정리에 의해 $\Phi_n(X) = f(X)h(X)$ ($f, h \in \mathbb{Z}[X]$, 최고차항 계수 $1$)로 분해된다. 목표는 임의의 소수 $p \nmid n$에 대하여 $\zeta^p$ 역시 $f(X)$의 근임을 보이는 것이다(그러면 $\gcd(a, n) = 1$인 모든 $a = p_1 \cdots p_r$에 대해 귀납적으로 $\zeta^a$가 모두 $f$의 근이 되어 $\deg f \ge \varphi(n) = \deg \Phi_n \implies f = \Phi_n$이 확정된다).
   만약 어떤 소수 $p \nmid n$에 대해 $f(\zeta^p) \neq 0$이라면, $\zeta^p \in \mu_n^*$는 $\Phi_n(X) = f(X)h(X)$의 근이므로 반드시 $h(\zeta^p) = 0$이다. 즉 $\zeta$는 다항식 $h(X^p)$의 근이므로 $f(X) \mid h(X^p)$ ($h(X^p) = f(X)q(X)$, $q \in \mathbb{Z}[X]$)이다. 양변을 법 $p$로 환원하고 표수 $p$의 프로베니우스 항등식 $(a + b)^p \equiv a^p + b^p \pmod p$를 쓰면 $\bar{h}(X^p) = \bar{h}(X)^p$이므로
   $$
   \bar{f}(X) \mid \bar{h}(X)^p \quad \text{in } \mathbb{F}_p[X]
   $$
   이다. 따라서 $\bar{f}(X)$의 기약인수 $\bar{\pi}(X) \in \mathbb{F}_p[X]$는 $\bar{h}(X)$도 나누어야 하며, 결과적으로 $\bar{\pi}(X)^2 \mid \bar{f}(X)\bar{h}(X) = \bar{\Phi}_n(X) \mid (X^n - 1) \pmod p$가 되어 $X^n - 1$이 법 $p$에서 중근을 갖는다. 그러나 미분 $(X^n - 1)' = n X^{n-1}$은 $p \nmid n$일 때 $X^n - 1$과 공통근($0$은 $X^n - 1$의 근이 아님)을 전혀 갖지 않으므로 모순이다.

2. **판별식 소인수와 서로소 원분체의 교집합**:
   $X^n - 1 = \Phi_n(X)Q_n(X)$의 양변을 $X = \zeta_n$에서 미분하면 $n\zeta_n^{n-1} = \Phi'_n(\zeta_n)Q_n(\zeta_n)$이다. 노름을 취하면 $\mathbb{Z}[\zeta_n]$의 판별식은 $\pm N_{\mathbb{Q}(\zeta_n)/\mathbb{Q}}(\Phi'_n(\zeta_n)) \mid n^{\varphi(n)}$이므로, $d_{\mathbb{Q}(\zeta_n)}$을 나누는 소수(즉 $\mathbb{Q}(\zeta_n)$에서 분기하는 소수)는 오직 $n$의 소인수뿐이다(소수 거듭제곱 $n = p^k$에서 $\mathbb{Z}[1 - \zeta_{p^k}]$의 아이젠슈타인 판정법과 합치면 $\mathcal{O}_{\mathbb{Q}(\zeta_n)} = \mathbb{Z}[\zeta_n]$까지 얻어진다).
   이제 $\gcd(m, n) = 1$일 때 교집합 체 $F := \mathbb{Q}(\zeta_m) \cap \mathbb{Q}(\zeta_n)$에서 분기하는 소수는 $m$과 $n$을 동시에 나누어야 하므로 **단 하나도 없다.** 민코프스키 판별식 정리($F \neq \mathbb{Q} \implies |d_F| > 1$)에 의해 비분기 확장은 $\mathbb{Q}$ 자신뿐이므로 $F = \mathbb{Q}$이다.

---

## 3. 핵심 증명 스케치 2: 아이디얼 소인수분해와 데데킨트-쿠머 정리 (정리 B)

1. **아이디얼 역원과 유일 소인수분해**:
   데데킨트 정역 $\mathcal{O}_F$(뇌터 정역, 정수적 닫힘, 모든 $0$ 아닌 소 아이디얼이 극대 아이디얼)에서 핵심 보조정리는 임의의 소 아이디얼 $\mathfrak{p} \neq 0$가 분수 아이디얼 역원 $\mathfrak{p}^{-1} := \{x \in F : x\mathfrak{p} \subseteq \mathcal{O}_F\}$에 대해 $\mathfrak{p}\mathfrak{p}^{-1} = \mathcal{O}_F$를 만족한다는 사실이다. 이 역원 곱하기 덕분에 정수론의 약분 법칙($\mathfrak{p}\mathfrak{a} = \mathfrak{p}\mathfrak{b} \implies \mathfrak{a} = \mathfrak{b}$)과 유클리드 보조정리($\mathfrak{p} \mid \mathfrak{a}\mathfrak{b} \implies \mathfrak{p} \mid \mathfrak{a}$ 또는 $\mathfrak{p} \mid \mathfrak{b}$, 극대 아이디얼이므로 $\mathcal{O}_F/\mathfrak{p}$가 체이기 때문)가 원소 대신 아이디얼 수준에서 완벽하게 성립한다. 사슬 오름 조건(뇌터 성질)으로 모든 진 아이디얼이 극대(=소) 아이디얼들의 곱으로 쪼개짐을 보인 뒤, 소 아이디얼 역원으로 하나씩 양변을 약분하면 분해의 유일성이 완성된다.

2. **데데킨트-쿠머 동형사상**:
   $p \nmid [\mathcal{O}_F : \mathbb{Z}[\alpha]]$이면 포함사상 $\mathbb{Z}[\alpha]/p\mathbb{Z}[\alpha] \to \mathcal{O}_F/p\mathcal{O}_F$는 전단사 환 동형사상이다(아벨군 지표 $[\mathcal{O}_F : \mathbb{Z}[\alpha]]$가 $p$와 서로소이므로 법 $p$ 곱셈이 동형을 유도함). 한편 $\mathbb{Z}[\alpha] \cong \mathbb{Z}[X]/(f(X))$이므로 제3 동형 정리에 의해
   $$
   \mathcal{O}_F / p\mathcal{O}_F \cong \mathbb{Z}[X] / (p, f(X)) \cong \mathbb{F}_p[X] / (\bar{f}(X))
   $$
   이다. 우변 유한 가환환의 극대 아이디얼들은 정확히 $\bar{f}(X)$의 기약인수 $(\bar{g}_i(X))$들이고 중국인의 나머지 정리에 의해 $\mathbb{F}_p[X]/(\bar{f}) \cong \prod_i \mathbb{F}_p[X]/(\bar{g}_i^{e_i})$로 분해되므로, 이를 좌변 $\mathcal{O}_F$의 아이디얼로 되당기면 $p\mathcal{O}_F = \prod_i (p, g_i(\alpha))^{e_i}$와 $\mathcal{O}_F/\mathfrak{p}_i \cong \mathbb{F}_p[X]/(\bar{g}_i) \cong \mathbb{F}_{p^{\deg \bar{g}_i}}$가 즉시 도출된다.

---

## 4. 핵심 증명 스케치 3: 민코프스키 격자점 정리와 유군의 유한성 (정리 C & 정리 D)

1. **민코프스키 볼록체 정리 (정리 C(1))**:
   절반 축소 집합 $\frac{1}{2}C := \{\frac{1}{2}x : x \in C\}$의 부피는 $\mathrm{vol}(\frac{1}{2}C) = 2^{-N}\mathrm{vol}(C) > \mathrm{covol}(\Lambda)$이다. $\frac{1}{2}C$를 격자 $\Lambda$로 나눈 기본 평행육면체 $\mathbb{R}^N/\Lambda$(부피 $\mathrm{covol}(\Lambda)$) 위로 접어 사영시키면, 부피 합이 기본 영역 부피보다 엄격히 크므로 비둘기집 원리(적분 평균값 원리)에 의해 서로 다른 두 점 $\frac{1}{2}x_1 \neq \frac{1}{2}x_2 \in \frac{1}{2}C$가 법 $\Lambda$로 겹쳐야 한다:
   $$
   \frac{1}{2}x_1 - \frac{1}{2}x_2 = \lambda \in \Lambda \setminus \{0\}.
   $$
   원점 대칭성($-x_2 \in C$)과 볼록성(중점 $\frac{1}{2}x_1 + \frac{1}{2}(-x_2) \in C$)에 의해 $0 \neq \lambda = \frac{x_1 + (-x_2)}{2} \in C \cap \Lambda$를 얻는다.

2. **유군의 유한성 (정리 C(2))**:
   $[F : \mathbb{Q}] = r_1 + 2r_2 = N$인 수체 $F$를 민코프스키 공간 $F_{\mathbb{R}} \cong \mathbb{R}^{r_1} \times \mathbb{C}^{r_2} \cong \mathbb{R}^N$에 매장하면, 임의의 $0$ 아닌 아이디얼 $\mathfrak{a} \subseteq \mathcal{O}_F$는 기본 부피 $\mathrm{covol}(\mathfrak{a}) = 2^{-r_2}\sqrt{|d_F|}\,N(\mathfrak{a})$를 갖는 격자가 된다. 민코프스키 정리로 원점 대칭 볼록 상자 안의 $0$ 아닌 원소 $\alpha \in \mathfrak{a}$를 뽑으면 산술-기하 평균 부등식에 의해 $|N_{F/\mathbb{Q}}(\alpha)| \le M_F N(\mathfrak{a})$ (민코프스키 상수 $M_F := \frac{N!}{N^N}\left(\frac{4}{\pi}\right)^{r_2}\sqrt{|d_F|}$)를 만족한다.
   임의의 유군 원소 $c \in \mathrm{Cl}(\mathcal{O}_F)$에 대하여 역원 류 $c^{-1}$에 속한 정수 아이디얼 $\mathfrak{b}$에서 위 조건을 만족하는 $\alpha \in \mathfrak{b}$를 택해 $(\alpha) = \mathfrak{a}\mathfrak{b}$로 쓰면, $\mathfrak{a} \in c$이면서 정수 노름이 $N(\mathfrak{a}) = \frac{|N_{F/\mathbb{Q}}(\alpha)|}{N(\mathfrak{b})} \le \lfloor M_F \rfloor$ 이하이다. 노름이 고정된 유한 상계 $\lfloor M_F \rfloor$ 이하인 정수 아이디얼은 유한 개의 소수 $p \le \lfloor M_F \rfloor$ 위에 놓인 소 아이디얼들의 유한 곱뿐이므로 **전체 개수가 유한하며**, 따라서 $\mathrm{Cl}(\mathcal{O}_F)$는 유한군이다.

3. **오일러 상이 공식 (정리 D)**:
   $g(X) = \prod_{i=1}^m (X - \alpha_i)$ ($m = [L : K]$, $\alpha_1 = \alpha$)에 대한 라그랑주 부분분수 항등식
   $$
   \sum_{i=1}^{m} \frac{\alpha_i^k}{g'(\alpha_i)} \cdot \frac{g(X)}{X - \alpha_i} = X^k \qquad (0 \le k \le m - 1)
   $$
   에서 양변의 $X^{m-1}$ 계수를 비교하면 오일러 대각합 항등식
   $$
   \mathrm{Tr}_{L/K}\!\left(\frac{\alpha^k}{g'(\alpha)}\right) = \begin{cases} 0, & 0 \le k \le m - 2, \\ 1, & k = m - 1 \end{cases}
   $$
   을 얻는다. 따라서 기저 $\{1, \alpha, \dots, \alpha^{m-1}\}$에 대한 $\mathcal{O}_K$-쌍대 기저가 $\frac{1}{g'(\alpha)}\mathcal{O}_K[\alpha]$ 전체를 생성하므로 $\mathcal{O}_L^\vee = g'(\alpha)^{-1}\mathcal{O}_L$, 즉 $\mathfrak{D}_{L/K} = (\mathcal{O}_L^\vee)^{-1} = g'(\alpha)\mathcal{O}_L$이다.

---

## 5. 주증명(`main_proof/`)에서의 활용 위치

1. **[제3장 3.1절(2) 원분 CM 체 $E = K(\zeta_{q_1})$의 차수와 갈루아 군](../../main_proof/03_admissible_data_and_lattice_heights.md)**: $\gcd(q_1, d) = 1$과 $K \subset \mathbb{Q}(\zeta_d)$에 정리 A(3)을 적용해 $\Phi_{q_1}(X)$가 $K$ 위에서도 기약임을 확인하고 $\mathrm{Gal}(E/K) \cong (\mathbb{Z}/q_1\mathbb{Z})^\times$ 및 $\mathcal{O}_E = \mathcal{O}_K[\zeta_{q_1}]$을 확립한다.
2. **[제3장 3.2절 정리 3.1 증명(3) 주레벨 $M = p_0 p_1$의 구성](../../main_proof/03_admissible_data_and_lattice_heights.md)**: 정리 B(2)로 $p_i \equiv 1 \pmod{q_1 d}$인 소수들이 $(p_i) = I_i J_i$로 완전분해됨을 확인한 뒤, 정리 C(2)가 보장하는 유한군 $\mathrm{Cl}(\mathcal{O}_K)$ ($|\mathrm{Cl}(\mathcal{O}_K)| = h_K < \infty$) 위에 $h_K + 1$개의 소수로 비둘기집 원리를 적용해 주 아이디얼 $I_i J_j = (\bar{\pi}_M)$을 뽑아낸다.
3. **[제3장 3.1절 및 제5장 5.1절의 근판별식 $\mathrm{rd}_E$와 상이 생성원 $\delta_E$](../../main_proof/03_admissible_data_and_lattice_heights.md)**: 정리 A(3)과 정리 D에 의해 $\mathfrak{D}_{E/K} = (\Phi'_{q_1}(\zeta_{q_1}))$이고 $\mathrm{rd}_E = \sqrt{d}\,|N_{\mathbb{Q}(\zeta_{q_1})/\mathbb{Q}}(\Phi'_{q_1}(\zeta_{q_1}))|^{1/f}$이므로, 치환 항등식 $\Phi_{q_1}(X) = \Phi_{q_0}(X^{T(s)})$를 통해 $1 \le \mathrm{rd}_E \le q_1 d$, $\mathrm{rd}_E \in [x^{10}, x^{12}]$, 그리고 순허수 생성원 $\delta_E$의 균등 크기 공식을 얻는다.
