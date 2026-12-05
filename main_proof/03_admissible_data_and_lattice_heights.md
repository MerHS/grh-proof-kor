# 제3장. 허용 데이터, 원분 CM 체, 비틀린 격자 높이 이론

> **상위 목차**: [`main_proof/`](./README.md) | **원문 대응**: [`GRH_Proof_EN.tex`](../GRH_Proof_EN.tex) Section 3 | **이전 장**: [제2장: 해석적 환원과 단측 무영점 판정법](./02_analytic_reduction.md) | **선수 교재**: [`03_algebraic_number_theory/`](../textbook/03_algebraic_number_theory/README.md), [`04_padic_and_adelic_heights/`](../textbook/04_padic_and_adelic_heights/README.md), [`05_unitary_modular_forms_overview/`](../textbook/05_unitary_modular_forms_overview/README.md) (`01`~`02`단원) | **다음 장**: [제4장: 세 가지 핵심 산술 정리(A·B·C)와 주증명의 완결](./04_core_theorems_and_closure.md)

---

## 장 개요: 왜 소수 합 상계를 얻기 위해 원분 CM 체와 비틀린 격자를 세우는가?

[제1장](./01_introduction_and_main_results.md)과 [제2장](./02_analytic_reduction.md)을 통해 일반화 리만 가설은 비분해 소수 거듭제곱($\chi_K(n) = -1$)에 가중치를 준 나머지항 $R_{q_0}(y)$가 위쪽 천장 $y^{-1/2 + \varepsilon}$을 넘지 못한다는 **단측 상계 부등식** 하나로 압축되었다. 이제 남은 질문은 단 하나이다. **어떤 수학적 장치가 소수 합 $R_{q_0}(x)$가 양수로 크게 솟구치는 현상을 가로막을 수 있는가?**

그 해답은 $0$이 아닌 모든 유리수 $q \in \mathbb{Q}^\times$가 만족하는 가장 근본적인 산술 보존 법칙인 **곱 공식(Product formula)** 에 있다.

$$
\log |q| + \sum_{p} \log |q|_p = 0
$$

이 등식이 뜻하는 바는 명쾌하다. $0$이 아닌 수는 수많은 소수 $p$들로 거듭 나누어떨어져 $p$-진 절댓값 $|q|_p$들이 작아지면서, 동시에 보통의 복소수 절댓값 $|q|$까지 작아질 수는 없다. 만약 어떤 벡터들의 모임이 만드는 행렬식(부피 제곱)이 $0$이 아닌데도, 소수 오차항 $R_{q_0}(x)$가 비정상적으로 커졌다고 가정할 때 복소수 부피와 $p$-진 부피의 합이 음수가 되어 버린다면 즉시 모순이 일어나 $R_{q_0}(x)$의 상계가 도출된다.

제3장은 이 디오판토스 시소 원리가 작동할 **산술적 무대(3.1~3.2절)와** **추상적 높이 부등식 엔진(3.3절)을** 건설한다.

1. **3.1절 (고정 매개변수, 원분 CM 체, 허용 데이터 설계도)**: 허수 이차체 $K = \mathbb{Q}(\sqrt{-d})$에 단위근 $\zeta_{q_1}$을 덧붙인 **원분 CM 체(Cyclotomic CM field)** $E = K(\zeta_{q_1})$를 세운다. 이 수체의 무한 자리 군 $\Phi \cong (\mathbb{Z}/q_1\mathbb{Z})^\times$ 위에 두 개의 부분집합 $\Phi_a$와 $\Phi_b$를 배치하고, 목표 척도 $x$와 초지수적으로 거대한 보조 척도 $x_1 \ll b$ ($a = xb$), 주레벨 $M = p_0 p_1$, 레벨 소수 $N$, 에르미트 공간 사슬 $X_j, Y_j$ 및 반원분 비틀림 지표를 묶어 **허용 데이터(Admissible data)** 의 규격을 정의한다.
2. **3.2절 (정리 3.1 — 허용 데이터의 존재성 증명)**: 고차원 구면의 엄격 볼록성으로 3항 등차수열 충돌을 원천 차단하는 **구면 베렌트(Behrend) 구성과** 짧은 구간 소수에 대한 **지겔-발피시(Siegel–Walfisz) 정리**, 그리고 아이디얼 유군 $\mathrm{Cl}(\mathcal{O}_K)$ 위의 비둘기집 원리를 결합하여, 충분히 큰 모든 정수 $x$마다 위 설계도의 조건을 빠짐없이 만족하는 허용 데이터가 실제로 존재함을 증명한다.
3. **3.3절 (명제 3.2~3.3 & 정리 3.4 — 비틀린 격자 곱 공식)**: 거대한 부치환 $\mathcal{O}_\iota$ 위에서 부분가군의 상대 지표를 추적하는 **공길이 가분성(Colength divisibility)** 미적분과 **아델 높이(Adelic height)** $\mathrm{ht}(\alpha) \le H$를 정립한다. 이어서 내적공간 $V$ 위에 소수 $\ell$마다 허용 가능한 비틀림 선형사상 $\Theta_\xi$를 갈아끼우는 **$T$-비틀린 격자($T$-twisted lattice)를** 도입하여, 본 증명 전체의 대수적 심장인 **비틀린 격자 곱 공식(정리 3.4)** 을 완성한다.

---

## 3.1 고정 매개변수, 원분 CM 체, 허용 데이터 (Fixed Parameters, Cyclotomic CM Fields, and Admissible Data)

본 절에서는 제4장~제7장 전체를 관통하는 고정 매개변수 쌍 $P = (q_0, d)$와 원분 CM 체 $E$, 그리고 허용 데이터의 여섯 가지 구성 요소를 정의한다. 각 조건이 뒤이어 나오는 장들에서 어떤 산술적 톱니바퀴로 맞물리는지 함께 짚어 보자.

### 1. 고정 매개변수 쌍 $P = (q_0, d)$ 와 소수 분해 성질

양의 정수 $q_0$와 소수 $d$가 다음 세 가분성 조건을 만족하도록 고정하고 $P = (q_0, d)$라 쓰자.

$$
18480 \mid q_0, \qquad q_0 \mid 2(d + 1), \qquad q_0 \nmid (d + 1)
$$

여기서 $18480 = 16 \cdot 3 \cdot 5 \cdot 7 \cdot 11$이다. 세 조건 중 뒤의 두 조건은 $2(d + 1)$이 $q_0$의 홀수 배수라는 뜻이므로 합동식 $d \equiv \frac{q_0}{2} - 1 \pmod{q_0}$와 동치이다. 이로부터 다음 기본 성질들이 즉시 따라 나온다.

- **$d \equiv 7 \pmod 8$ 및 $d > 64$**: $16 \mid 18480 \mid q_0$이고 $q_0 \mid 2(d + 1)$이므로 $16 \mid 2(d + 1)$, 즉 $8 \mid (d + 1)$이어서 $d \equiv 7 \pmod 8$이다. 또한 $18480 \le q_0 \le 2(d + 1)$이므로 $d \ge 9239 > 64$이다.
- **허수 이차체 $K$와 원분 도체 $q_1, q_2$**: $K := \mathbb{Q}(\sqrt{-d})$를 이차 지표 $\chi_K = (\cdot/d)$를 갖는 **허수 이차체(Imaginary quadratic field)** 라 하자([`03_algebraic_number_theory/01`단원](../textbook/03_algebraic_number_theory/01_quadratic_and_cyclotomic_cm_fields.md)). 임의의 탑 지수(Tower index) $s \in \mathbb{N}$에 대하여
  $$
  l_0(s) := 3^{\lfloor \log_3 s \rfloor + 4} \in (27s, 81s] \quad (s \ge 1), \qquad T(s) := 3^{\lfloor \log_3 s \rfloor + 5} 2^s = 3 l_0(s) 2^s
  $$
  로 놓고(실제로 $s \ge 1$일 때 $\log_3 s - 1 < \lfloor \log_3 s \rfloor \le \log_3 s$에 밑 $3$을 취해 $3^4 = 81$을 곱하면 $27s < l_0(s) \le 81s$가 성립한다), 두 도체를
  $$
  q_1 := q_0 T(s), \qquad q_2 := (q_0 d)^{s+6}
  $$
  으로 정의한다. 이때 $T(s) = 3^{\lfloor \log_3 s \rfloor + 5} 2^s \le 243 s \cdot 2^s < (16 \cdot 3)^{s+5} < q_0^{s+5}$이므로 $q_1 d = q_0 T(s) d \mid (q_0 d)^{s+6} = q_2$이며, $5040 = 7! = 16 \cdot 9 \cdot 5 \cdot 7$은 $16 \cdot 3 \cdot 5 \cdot 7 \mid q_0$와 $3^5 \mid T(s)$ 덕분에 항상 $5040 \mid q_1$을 만족한다.
- **$q_1$의 모든 소인수의 완전분해성**: 소수 $p \mid q_1$을 임의로 택하자. $T(s)$의 소인수는 $2$와 $3$뿐이고 이미 $2, 3 \mid 18480 \mid q_0$이므로 반드시 $p \mid q_0$이다.
  - $p = 2$이면 $d \equiv 7 \pmod 8$이므로 제2 보충법칙([`00_bridge/02`단원 정리 2.7](../textbook/00_bridge/02_modular_arithmetic_and_primes.md), [`appendix/02` 이차상호법칙 문서](../appendix/02_algebra_and_geometry_theorems/quadratic_reciprocity_and_two_squares.md))에 의해 $\chi_K(2) = \left(\frac{2}{d}\right) = (-1)^{(d^2 - 1)/8} = 1$이다.
  - 홀수 소수 $p \mid q_0$이면 $p \mid 2(d + 1) \implies p \mid (d + 1)$이고, 이를 $8 \mid (d + 1)$과 결합하면 $4p \mid (d + 1)$, 즉 $d \equiv -1 \equiv 4p - 1 \pmod{4p}$이다. 따라서 가우스의 이차상호법칙(야코비 기호 형태)을 적용하면
    $$
    \chi_K(p) = \left(\frac{p}{d}\right) = \left(\frac{4p}{d}\right) = \left(\frac{4p}{4p - 1}\right) = (-1)^{\frac{(4p-1)-1}{2}}\left(\frac{4p - 1}{p}\right)^{-1} \cdots = 1
    $$
    을 얻는다(더 직접적으로는 $d \equiv 3 \pmod 4$에서 $\left(\frac{p}{d}\right) = (-1)^{\frac{p-1}{2}}\left(\frac{d}{p}\right) = (-1)^{\frac{p-1}{2}}\left(\frac{-1}{p}\right) = (-1)^{p-1} = 1$이다; [`00_bridge/02`단원 3.4절](../textbook/00_bridge/02_modular_arithmetic_and_primes.md) 참조).
  결론적으로 **$q_1$을 나누는 모든 소수는 $K$에서 완전분해(Split completely, $\chi_K(p) = 1$)된다.** 특히 $2, 3, 5, 7, 11 \mid 18480 \mid q_1$이 모두 완전분해되므로, 비분해 소수($\chi_K(p) \neq 1$)는 반드시 **$p \ge 13$** 을 만족해야 하며(이 성질은 제5장 정리 5.4에서 작은 예외 소수 $2, 3, 5, 7, 11$이 비분해 가분성 계산에 끼어들지 못하도록 막아 준다), $\chi_K(d) = 0 \neq 1$이므로 자동으로 $\gcd(q_1, d) = 1$이다.

마지막으로 $P$에만 의존하는 진공 켤레 상계 상수(Vacuum conjugation-bound constant, 제5.1절 참조)를 $C_{\mathrm{vac}}(P)$라 쓰고, 원시 $q_0$차 단위근들의 집합 $\mu_{q_0}^*$와 $q_0$차 원분 다항식 $\Phi_{q_0}(X) = \prod_{w \in \mu_{q_0}^*}(X - w)$에 대하여 매개변수 상수 상계 $C_0(P)$를 다음과 같이 정의한다.

$$
C_0(P) := C_{\mathrm{vac}}(P) + (2d + 6) + q_0 + \left|\gamma - \mathrm{Re}\frac{L'}{L}(1, \chi_K)\right| + \sum_{w \in \mu_{q_0}^*} \big|\log |\Phi_{q_0}'(w)|\big|
$$

정의로부터 $d > 64$이므로 자명하게 $64, q_0, d, \varphi(q_0) \le C_0(P)$이다.

---

### 2. 원분 CM 체 $E = K(\zeta_{q_1})$, 무한 자리 집합 $\Phi$, 주기 상수 $\Omega$

이제 허수 이차체 $K = \mathbb{Q}(\sqrt{-d})$에 원시 $q_1$차 단위근 $\zeta_{q_1} = e^{2\pi i / q_1}$을 덧붙여 만든 확장체 $E := K(\zeta_{q_1})$의 대수적 구조를 확인하자([`03_algebraic_number_theory/01`~`02`단원](../textbook/03_algebraic_number_theory/README.md)).

- **기약성과 갈루아 군 동형**: $d \equiv 7 \equiv 3 \pmod 4$인 소수에 대한 이차 가우스 합 공식에 의해 $K = \mathbb{Q}(\sqrt{-d}) \subset \mathbb{Q}(\zeta_d)$이다. 한편 위에서 $\gcd(q_1, d) = 1$임을 보였으므로 두 원분체의 교집합은 $\mathbb{Q}(\zeta_{q_1}) \cap \mathbb{Q}(\zeta_d) = \mathbb{Q}$이고, 따라서 $\mathbb{Q}(\zeta_{q_1}) \cap K = \mathbb{Q}$이다. 즉 원분 다항식 $\Phi_{q_1}(X)$는 $K$ 위에서도 그대로 기약다항식(Irreducible polynomial)이며, $E := K(\zeta_{q_1})$는 완전 실수 부분체 $E^+$ 위의 순허수 이차 확장인 **완전 허수 CM 체(Totally imaginary CM field)** 를 이룬다. 또한 체 확장 $E / K$는 아벨 갈루아 확장으로서 표준 동형사상
  $$
  \mathrm{Gal}(E / K) \xrightarrow{\;\sim\;} (\mathbb{Z}/q_1\mathbb{Z})^\times, \qquad (\zeta_{q_1} \mapsto \zeta_{q_1}^a) \longmapsto (a \bmod q_1)
  $$
  을 갖는다.
- **무한 자리 집합 $\Phi$와 $K$-매장의 일대일 대응**: 기준 $K$-매장 $E \hookrightarrow \mathbb{C}$를 하나 고정하자. 완전 허수 체 $E$의 각 **무한 자리(Infinite place, 아르키메데스 자리)** $v \in \Phi$는 복소 켤레 쌍 $\{\iota_v, \bar{\iota}_v\}$로 이루어져 있다. 그런데 $\sqrt{-d} \in K$는 순허수이므로 복소 켤레를 취하면 부호가 반대로 뒤집힌다($\overline{\sqrt{-d}} = -\sqrt{-d} \neq \sqrt{-d}$). 따라서 쌍 $\{\iota_v, \bar{\iota}_v\}$ 가운데 기준 매장과 $K$ 위에서 일치하는 **$K$-매장(Embedding fixing $K$) $\Phi_v : E \hookrightarrow \mathbb{C}$는 정확히 단 하나뿐이다.** 이 유일한 대응을 통해 집합 $\Phi$ 자체가 아벨군 구조를 물려받으며 다음 표준 군 동형사상이 성립한다.
  $$
  \Phi \xrightarrow{\;\sim\;} \mathrm{Gal}(E / K) \xrightarrow{\;\sim\;} (\mathbb{Z}/q_1\mathbb{Z})^\times
  $$
  특히 $T(s)$의 모든 소인수($2, 3$)가 이미 $q_0$를 나누므로 원분 다항식 치환 항등식 $\Phi_{q_1}(X) = \Phi_{q_0}(X^{T(s)})$가 성립하며, $\Phi$의 원소 개수는
  $$
  f := |\Phi| = \varphi(q_1) = \varphi(q_0) T(s)
  $$
  이다. 또한 모든 $y \in E$에 대하여 상대 노름은 $\prod_{v \in \Phi} \Phi_v(y) = N_{E/K}(y)$이며, $E$ 안의 모든 단위근은($\gcd(q_1, d) = 1$, $d > 3$, $2 \mid q_1$이므로) $\zeta_{q_1}$의 거듭제곱이고 $q_1 \ge 18480 > 2$에서 원분 다항식 상수항 성질 $\Phi_{q_1}(0) = 1$에 의해 $N_{E/K}(\zeta_{q_1}) = 1$이다.
- **축소 사상 $\pi_{m_0}$, 자리 이동 $\nu\sigma$, 주기 상수 $\Omega$**:
  - 임의의 약수 $m_0 \mid q_1$에 대하여 자연스러운 법 축소 전사 준동형사상을 $\pi_{m_0} : \Phi \twoheadrightarrow (\mathbb{Z}/m_0\mathbb{Z})^\times$로 표기한다.
  - 임의의 정수 $\nu \in \mathbb{Z}$에 대하여, $\gcd(\nu, q_1) = 1$이면 $\nu \bmod q_1$에 대응하는 자리를 $u(\nu) \in \Phi$라 하고, $\gcd(\nu, q_1) > 1$이면 항등원 $1 \in \Phi$로 약속한다. 그리고 자리 $\sigma \in \Phi$에 대한 군 곱셈 이동을 흔히 $\nu\sigma := u(\nu)\sigma$로 간단히 적는다(예: $-\nu\sigma = u(-\nu)\sigma$).
  - 수체 $E$의 절대 판별식 $d_E$에 대하여 **근판별식(Root discriminant)** 을 $\mathrm{rd}_E := |d_E|^{1/[E:\mathbb{Q}]}$라 하고, **주기 상수(Period constant)** $\Omega$를 다음과 같이 정의한다(제5.1절에서 차울라-셀베르그 주기 공식과 결합되어 CM 타원곡선 미분 주기를 정규화하는 상수이다).
    $$
    \Omega := \exp\left(\gamma - \mathrm{Re}\frac{L'}{L}(1, \chi_K)\right) \cdot \frac{2\pi}{\mathrm{rd}_E}
    $$

---

### 3. 허용 데이터(Admissible Data), 공간 사슬, $m$-중 반원분 비틀림

고정된 $P = (q_0, d)$가 주어졌을 때, **허용 데이터(Admissible data)** 의 한 튜플은 아래 여섯 항목의 데이터 묶음으로 정의된다.

1. **3단계 절단 척도와 5대 척도 부등식 (Three-level truncation scales and five scale inequalities)**:
   합동 가분 조건 $q_1 x_1 \mid b$를 만족하는 세 양의 정수 $x, x_1, b$와 장거리 척도 $a := xb$로서 다음 다섯 부등식을 동시에 만족한다.
   $$
   10^{12} C_0(P) \le \log\log b, \quad (\log b)^{100} \le x, \quad x^{10^6} \le x_1, \quad x_1^{10^6} \le b, \quad (\log x_1)^6 \le \log b
   $$
   > **직관**: $x$는 우리가 실제로 $R_{q_0}(x)$를 측정하려는 목표 척도이고, $x_1$은 정리 2.5의 다중로그 감쇠를 $x^{-2}$으로 증폭시키기 위한 중간 초지수 절단점이며, $b$는 보형 형식의 무한 자리 가중치이자 지겔-발피시 정리를 가동하는 거대 장거리 척도이다(그림 3.1(a) 참조).

2. **사슬 길이 및 계수 매개변수 (Chain length and rank parameters)**:
   - 사슬 길이(Chain length) $m = 2^{e_1 + 1} \in [\sqrt{x}, 2\sqrt{x}]$ (짝수인 $2$의 거듭제곱; 탑 지수 $s$와 $2^s = m^{22}$로 묶여 $1 \le s \le 32\log x$를 만족함),
   - 목표 계수(Target rank) $r = 3^{e_2 + 1} \in [x^5, 3x^5]$ (홀수인 $3$의 거듭제곱),
   - 원천 계수(Source rank) $k := r + 1 - m$ (짝수이며 $100m \le k \le r \le 2k$),
   - 계수 보폭(Rank step) $t := 5r$ (홀수), $j$번째 상단 계수 $n_j := k + j(t + 1)$,
   - 가중치 간극(Weight gap) $\Delta := 2r^8$ ($k + t + 1 \le \Delta / 2 = r^8$을 만족함).

3. **$a$-자리 집합 $\Phi_a$, 희소 $b$-자리 집합 $\Phi_b$, 가중치 함수 $\kappa$**:
   - 먼저 법 $q_0$로 $1$에 사영되는 부분군을 $\Phi_a := \{\tau \in \Phi : \pi_{q_0}(\tau) = 1\}$로 둔다($|\Phi_a| = T(s)$이고 $f = |\Phi_a|\varphi(q_0)$이다).
   - 상한 $L \in \mathbb{N}$에 대하여 부분집합 $T \subset \Phi$가 **$L$-희소성 조건(Sparsity condition)** $\mathrm{Sparse}(s, L, T)$를 만족한다는 것은 다음을 뜻한다: 임의의 소수 $\ell \le L$에 대하여 $q_1$의 $\ell$-서로소 부분(Prime-to-$\ell$ part)을 $q_{1,\ell'}$이라 하고 대응하는 축소 준동형사상을 $\varphi_\ell : \Phi \twoheadrightarrow (\mathbb{Z}/q_{1,\ell'}\mathbb{Z})^\times$라 할 때, 임의의 정수 $0 < i < j < l_0(s)$와 부호 $\varepsilon, \varepsilon' \in \{\pm 1\}$에 대하여
     $$
     \varphi_\ell(\tau / \sigma) = \varepsilon \ell^i \qquad \text{및} \qquad \varphi_\ell(\rho / \sigma) = \varepsilon' \ell^j
     $$
     를 동시에 만족하는 세 원소 $\sigma, \tau, \rho \in T$가 **존재하지 않는다.**
   - 허용 데이터는 다음 세 성질을 만족하는 부분집합 $\Phi_b \subset \Phi$를 포함한다:
     $$
     \mathrm{Sparse}(s, kt, \Phi_b), \qquad \pi_{q_0}(\sigma) = -1 \;\;(\forall \sigma \in \Phi_b), \qquad |\Phi_b| \ge \frac{T(s)}{\log b}
     $$
   - 이와 함께 무한 자리 가중치 함수 $\kappa(\tau)$와 단계별 이동 가중치 $\kappa_j(\tau)$를 다음과 같이 정의한다($q_1 x_1 \mid b \implies x_1 \mid a$이므로 두 값 모두 양의 정수이다).
     $$
     \kappa(\tau) := \begin{cases} b = a/x, & \tau \in \Phi_b, \\ a/x_1, & \tau \notin \Phi_b, \end{cases} \qquad \kappa_j(\tau) := \kappa(\tau) + \left(j + \frac{1}{2}\right)\Delta
     $$
   > **직관**: 왜 가중치 $\kappa(\tau)$를 $\Phi_b$에서만 큰 값 $b = a/x$로 주고 나머지 자리에서는 작은 값 $a/x_1$로 줄까? 제4장 명제 4.1(2)에서 $\left(\frac{a}{\nu} - \kappa(-\nu\tau)\right)_+$를 $\tau \in \Phi_a$에 대해 합산할 때, $-\nu\tau \in \Phi_b$가 되는 조건이 정확히 합동 필터 **$\nu \equiv 1 \pmod{q_0}$** 를 골라내어 그 소수들에서만 절단점 $x = a/b$짜리 나머지 $R_{q_0}(x)$를 만들어 내기 때문이다. 동시에 $\Phi_b$가 $\mathrm{Sparse}(s, kt, \Phi_b)$를 만족하므로 작은 소수 $\ell \le kt$의 프로베니우스 궤도를 따라갈 때 큰 가중치 $b$가 연달아 세 번 충돌하는 일이 원천 차단된다(그림 3.1(b) 참조).

4. **주레벨 $M$과 레벨 소수 $N$ (Principal level $M$ and level prime $N$)**:
   - 구간 $[b^{10}, b^{11}]$에 속하고 $p_i \equiv 1 \pmod{q_2^2}$을 만족하는 서로 다른 두 소수 $p_0 \neq p_1$을 잡아 **주레벨(Principal level)** $M := p_0 p_1 \in [b^{20}, b^{22}]$과 $\bar{\pi}_M \pi_M = M$을 만족하는 원소 $\bar{\pi}_M \in \mathcal{O}_K$ ($\pi_M = \overline{\bar{\pi}_M}$)를 둔다.
   - 또한 $N \equiv 1 \pmod{q_2^2}$인 소수 $N$과 $\pi_N \bar{\pi}_N = N$을 만족하는 원소 $\pi_N \in \mathcal{O}_E$로서 로그 크기가 구간 $\log N \in [\log N_-, \log N_- + \sqrt{\log b}]$ 안에 놓이는 것을 포함한다. 여기서 하한 $\log N_-$은 다음과 같이 정의된다.
     $$
     \log N_- := m\left(\frac{1}{f}\sum_{\tau \in \Phi}\log \kappa(\tau)\right) + (m - 1)\log\left(\frac{M \cdot \mathrm{rd}_E}{2\pi}\right) - \frac{15}{2}\log b \in [m\log b, 24 m\log b]
     $$
     따라서 $m\log b \le \log N \le 30 m\log b$이며, 특히 $m \ge \sqrt{x} \ge (\log b)^{50} > 101$이므로 무조건 $N \ge b^{101} > x_1$이 성립한다(이 $\log N_-$ 공식은 훗날 제5.4절 명제 5.6에서 푸앵카레-시소 리프트의 아르키메데스 크기를 주 높이항 $\mathcal{M}$에 한 치의 오차 없이 일치시키기 위해 정밀하게 조율된 값이다).

5. **에르미트 공간 사슬과 보형 형식 공간들 (Hermitian space chains and spaces of modular forms)**:
   - CM 확장 $E / E^+$ 위의 네 에르미트 공간 가족을 설정한다([`05_unitary_modular_forms_overview/01`~`02`단원](../textbook/05_unitary_modular_forms_overview/README.md), [`appendix/03` 그로스 대수적 보형 형식 문서](../appendix/03_automorphic_and_theta_theorems/gross_algebraic_modular_forms.md)):
     - 상단 완전 정부호(Totally definite) 에르미트 공간 사슬 $X_0 \to X_1 \to \dots \to X_m$ ($\mathrm{rk}\,X_j = n_j = k + j(t + 1)$),
     - 하단 목표 에르미트 공간 사슬 $Y_0 \to Y_1 \to \dots \to Y_m$ ($\mathrm{rk}\,Y_j = r + jt$; 여기서 출발 공간 $Y_0$는 $X_0$, $\frac{m-2}{2}$개의 쌍곡 평면(Hyperbolic plane), 그리고 노름 $-N$짜리 1차원 직선의 직교 직합 $X_0 \perp H^{\oplus (m-2)/2} \perp \langle -N \rangle$인 부정부호 공간이며, 종착역 $Y_m \subset X_m$은 여차원 $1$인 완전 정부호 공간이다),
     - 계수 $r$인 대각 보조 공간 $W_j$ ($k + j - 1$개의 양의 부호와 $m - j$개의 음의 부호; $W_m$은 완전 정부호) 및 계수 $r + t$인 표준 완전 정부호 공간 $V_j$ ($1 \le j \le m$).
   - $V_X$를 $U(X_0)$ 위의 대수적 보형 형식 공간으로서 무한 자리 $\Phi_a$에서 가중치 $(a, 0, \dots, 0)$, 나머지 무한 자리에서 가중치 $0$, 선택된 주레벨 소수들에서 주레벨 합동 조건, 그리고 $\pi_N$을 나누는 자리들에서 마지막 행이 $(0, \dots, 0, 1) \pmod{\pi_N}$과 합동인 형식들의 공간이라 하자.
   - $V_X^{\mathrm{ram}} \subset V_X$를 $\pi_N$을 나누는 모든 자리에서 팽창 평균(Dilation average)이 $0$으로 소멸하는 **분기 부분공간(Ramified subspace)** 이라 한다.
   - $V_Y$ ($d_T := \dim_{\mathbb{C}} V_Y$)를 $U(Y_0)$ 위에서 중심 멱등원(Central idempotent) $e_0$의 치역에 놓이는 **좋은 형식들의 목표 공간(Target space of good forms)** 이라 하고([`00_bridge/03`단원 2.3절](../textbook/00_bridge/03_sets_groups_rings_fields.md)), 선택된 주레벨에서의 유한 몫군을 $\mathfrak{G}$라 한다.

6. **완만 지표와 $m$-중 반원분 비틀림 (Tame characters and $m$-fold anticyclotomic twists)**:
   - **완만 지표(Tame character)** $\vartheta$는 유한 개의 자리 집합 $Q$ ($Q \cap \bar{Q} = \varnothing$이며 노름 $\mathrm{Nm}(Q) := \prod_{w \in Q} q_w$이 $MN$과 서로소임) 위에 받쳐진 가중치 $0$의 $U(1)(\mathbb{A}_E)$ 보형 지표이다. 만약 모든 $w \in Q$와 모든 $1 \le n \le m$에 대하여 국소 성분이 $\psi_w^n \neq 1$을 만족하면, $\vartheta$를 **$m$-중 반원분 비틀림($m$-fold anticyclotomic twist)** 이라 부른다(종종 $\xi$로도 표기한다).
   - **자명한 완만 부분(Trivial tame part)** 을 갖는 가중치 $1$의 기준 지표 $\upsilon_1$을 고정한다. 비틀리지 않은 $j$번째 리프트 지표 $\mu_j^0 := \mu_\flat(\upsilon_1^{-\Delta}\chi)^j$는 무한 자리 가중치 $-\kappa_j$와 완만 부분 $\omega^j$를 가지며(여기서 $\mu_\flat$는 가중치 $-\kappa_0$와 자명한 완만 부분, $\chi$는 가중치 $0$와 완만 부분 $\omega$를 가짐), 비틀린 단일 단계 리프트 지표는 $\mu_j^0 \vartheta$, 누적 사슬 지표는 $\mu_j^0 \vartheta^j$이다.

아래 표 3.1은 원문의 Table 3.1에 대응하는 전역 핵심 기호와 크기 위계 요약표이다.

| 기호 | 수학적 의미 | 정확한 범위 및 점근적 크기 위계 |
| :--- | :--- | :--- |
| $q_0, d$ | 고정 법(Modulus) 및 보조 소수 | $18480 \mid q_0$, $q_0 \mid 2(d+1)$, $q_0 \nmid (d+1)$; $d \equiv 7 \pmod 8$, $d > 64$ |
| $x, x_1, b, a$ | 3단계 절단 척도 및 장거리 척도 | $a = xb$; $(\log b)^{100} \le x$, $x^{10^6} \le x_1$, $x_1^{10^6} \le b$, $(\log x_1)^6 \le \log b$ |
| $m, s, l_0, T(s)$ | 사슬 길이 및 원분 탑 매개변수 | $m = 2^{e_1+1} \in [\sqrt{x}, 2\sqrt{x}]$, $2^s = m^{22}$, $s \le 32\log x$, $T(s) = 3 l_0(s) 2^s$ |
| $q_1, q_2, E$ | 원분 도체 및 원분 CM 체 | $q_1 = q_0 T(s) \in [x^{11}, x^{12}]$, $q_2 = (q_0 d)^{s+6}$, $E = K(\zeta_{q_1})$, $\mathrm{rd}_E \in [x^{10}, x^{12}]$ |
| $\Phi, f, \Phi_a, \Phi_b$ | 무한 자리 군과 부분집합들 | $f = |\Phi| = \varphi(q_0)T(s)$, $|\Phi_a| = T(s)$, $|\Phi_b| \ge T(s)/\log b$ 및 $\mathrm{Sparse}(s, kt, \Phi_b)$ |
| $\Omega, \kappa, \Delta$ | 주기 상수, 가중치 함수, 가중치 간극 | $\Omega \in [x^{-13}, 1]$, $\kappa(\tau) \in \{b, a/x_1\}$, $\Delta = 2r^8 \in [x^{40}, e^{27}x^{40}]$ |
| $r, k, t, n_m$ | 에르미트 공간 계수 매개변수 | $r = 3^{e_2+1} \in [x^5, 3x^5]$, $k = r + 1 - m \in [r/2, r]$, $t = 5r$, $n_m = k + m(t+1)$ |
| $M, N$ | 주레벨 및 레벨 소수 | $M = p_0 p_1 \in [b^{20}, b^{22}]$, $N \equiv 1 \pmod{q_2^2}$, $\log N \in [\log N_-, \log N_- + \sqrt{\log b}]$ |

> **표 3.1 (원문 Table 3.1 대응)**: 전역 핵심 매개변수의 정의와 크기 범위 요약.

![허용 데이터의 3단계 초지수 척도 위계와 구면 베렌트 희소 집합 배치](../img/main_proof/03_scales_and_sparse_behrend.png)

> **그림 3.1**: (a) 표 3.1의 매개변수 크기 위계. 목표 척도 $x$의 다항식 규모($q_1, \Delta$)와 초지수 보조 척도 $x_1 \approx \exp(x^{\varepsilon/6})$, $b \approx \exp(x^\varepsilon)$ 사이의 거대한 간극 덕분에 지겔-발피시 정리와 제2장 타우버 감쇠 증폭이 동시에 성립한다. (b) 원분 무한 자리 군 $\Phi \cong (\mathbb{Z}/q_1\mathbb{Z})^\times$ 안에서 $\Phi_a$($\equiv +1 \pmod{q_0}$)와 구면 베렌트 희소 집합 $\Phi_b$($\equiv -1 \pmod{q_0}$, 가중치 $\kappa = b$)의 배치 및 프로베니우스 3점 충돌 차단 기하학.

---

## 3.2 허용 데이터의 존재성 (Existence of Admissible Data)

3.1절에서 나열한 수많은 조건들이 서로 상충하지 않고 실제로 모든 큰 $x$마다 동시에 충족될 수 있을까? 다음 정리는 그 존재성을 구성적으로 증명한다.

---

### 정리 3.1 (허용 데이터의 존재성, Existence of Admissible Data)

$P = (q_0, d)$가 3.1절의 조건을 만족하고 $0 < \varepsilon < \frac{1}{100}$이라 하자. 그러면 충분히 큰 모든 양의 정수 $x$에 대하여, 3.1절의 모든 양립 조건과 5대 척도 부등식을 만족하면서 동시에 다음 네 성질을 갖는 허용 데이터가 존재한다.

1. $x_1 = \lfloor \exp(x^{\varepsilon/6}) \rfloor$이며, 따라서 $x^{\varepsilon/6} - 1 \le \log x_1 \le x^{\varepsilon/6}$이다.
2. $b$는 $\exp(x^\varepsilon)$보다 엄격히 큰 $q_1 x_1$의 최소 양의 배수이며, 따라서 $\log b \in [x^\varepsilon, x^\varepsilon + 1]$이다.
3. $m = 2^{e_1 + 1}$은 $m \ge \sqrt{x}$를 만족하는 최소 $2$의 거듭제곱이고, $r = 3^{e_2 + 1}$은 $r \ge x^5$를 만족하는 최소 $3$의 거듭제곱이며, $2^s = m^{22}$이다.
4. 기준 지표 $\upsilon_1$(주변 CM 바일 데이터에 의해 전역적으로 고정됨)은 가중치 $1$과 자명한 완만 부분을 가지며, $\Phi_b, \kappa, M, N$은 모든 구성 요구사항을 만족한다.

---

### 정리 3.1의 증명 및 단계별 해설

증명은 세 단계로 진행된다. 생략된 중간 지수 계산과 승강 보조정리(LTE) 단계까지 하나씩 풀어 확인하자.

#### (1) 구면 베렌트 구성과 희소 집합 $\Phi_b$ 의 생성

먼저 양의 정수 $n, H, L_{\mathrm{B}}, o$ ($L_{\mathrm{B}} > 0$, $(L_{\mathrm{B}} H)^n \le o$)에 대한 펠릭스 베렌트(1946)의 구면 구성([`00_bridge/03`단원 정리 3.5](../textbook/00_bridge/03_sets_groups_rings_fields.md), [`appendix/02` 베렌트 구면 집합 문서](../appendix/02_algebra_and_geometry_theorems/behrend_ap_free_construction.md))을 적용한다.
- 상자 $\{0, \dots, H - 1\}^n$ 위의 제곱합 함수 $\sum_{l=0}^{n-1} v_l^2 \in [0, nH^2 - 1]$에 비둘기집 원리를 적용하여, 적어도 $\frac{H^n}{nH^2}$개의 벡터를 포함하는 등반지름 구면 $\sum_l v_l^2 = R$을 얻고, 밑 $L_{\mathrm{B}} H$ 진법 전개 $v \mapsto \sum_{l=0}^{n-1} v_l (L_{\mathrm{B}} H)^l$을 통해 부분집합 $S \subset [0, o)$ ($|S| \ge \frac{H^n}{nH^2}$)로 보낸다.
- 만약 $e_1, e_2, e_3 \in S$(구면 벡터 $u, v, w$에 대응)와 양의 정수 $\alpha, \alpha' > 0$ ($\alpha + \alpha' \le L_{\mathrm{B}}$)가 $(\alpha + \alpha')e_2 \equiv \alpha e_1 + \alpha' e_3 \pmod o$를 만족한다면, 각 자리 계수가 $L_{\mathrm{B}}(H - 1) < L_{\mathrm{B}} H$이므로 받아올림이 없고 양변 모두 $(L_{\mathrm{B}} H)^n \le o$보다 작아 합동식이 자리별 정확한 등식 $(\alpha + \alpha')v_l = \alpha u_l + \alpha' w_l$로 격상된다. 그러면 구면 반지름 일치 조건 아래 이차 항등식
  $$
  \sum_{l=0}^{n-1} \alpha\alpha'(u_l - w_l)^2 = (\alpha + \alpha')\sum_{l=0}^{n-1}(\alpha u_l^2 + \alpha' w_l^2) - \sum_{l=0}^{n-1}\big((\alpha + \alpha')v_l\big)^2 = (\alpha + \alpha')^2 R - (\alpha + \alpha')^2 R = 0
  $$
  이 성립하여 $u = v = w$, 즉 $e_1 = e_2 = e_3$이 강제된다.

이제 이를 원분 무한 자리 군 $\Phi \cong (\mathbb{Z}/q_1\mathbb{Z})^\times$ 안에 심자. $q_0 = 2^v u_0$ ($2 \nmid u_0$, $16 \mid q_0$이므로 $v \ge 4 \ge 2$)로 쓰면, 정수
$$
g_{\mathrm{int}} := 3 l_0(s) q_0 + 1 = 1 + 2^v \big(3 l_0(s) u_0\big)
$$
는 $3 l_0(s) u_0$가 홀수이므로 $2$-진 승강 보조정리([`appendix/02` 베렌트 구면 집합 문서 3절](../appendix/02_algebra_and_geometry_theorems/behrend_ap_free_construction.md))에 의해 축소 사상 $\pi_{2^{s+v}} : \Phi \twoheadrightarrow (\mathbb{Z}/2^{s+v}\mathbb{Z})^\times$ 아래에서 정확히 위수 $2^s$인 상을 갖는다($\gcd(g_{\mathrm{int}}, q_1) = 1$이므로 $g := u(g_{\mathrm{int}}) \in \Phi$가 잘 정의된다).

보조 양수 $W$와 상한 $L$이 네 부등식
$$
W \le 2^s \le W^n, \qquad \big(2 l_0(s)\big)^n \le W, \qquad 3 l_0(s) n 2^n \le W^3, \qquad 2 l_0(s)(L + 1) < 2^s
$$
을 만족할 때, $(2^n)^{k_0} \le 2^s / W < (2^n)^{k_0 + 1}$을 만족하는 정수 $k_0 \ge 0$를 골라 $H := 2^{k_0}$로 둔다. 그러면 $H^n = (2^n)^{k_0} \le \frac{2^s}{W} \le W^{n-1} < W^n$이므로 $H < W$이고, 베렌트 밑 조건 $(2l_0(s) H)^n = (2l_0(s))^n H^n \le W \cdot \frac{2^s}{W} = 2^s$가 정확히 충족된다. 이제 매개변수 $(n, H, L_{\mathrm{B}} = 2l_0(s), o = 2^s)$의 베렌트 집합 $S \subset [0, 2^s)$를 써서
$$
T := \big\{u(-1) g^e : e \in S\big\} \subset \Phi
$$
로 정의하자.
- **밀도 및 법 $q_0$ 합동 확인**: $\pi_{2^{s+v}}(g)$의 위수가 $2^s$이므로 $e \in [0, 2^s)$에 대해 원소 $u(-1)g^e$들은 모두 서로 다르며, $H^n > \frac{2^s}{2^n W}$와 $H^2 < W^2$, $3l_0(s)n 2^n \le W^3$을 차례로 대입하면
  $$
  |T| = |S| \ge \frac{H^n}{n H^2} > \frac{2^s}{2^n W \cdot n W^2} = \frac{3 l_0(s) 2^s}{\big(3 l_0(s) n 2^n\big) W^3} \ge \frac{T(s)}{W^6}
  $$
  를 얻는다. 또한 $g_{\mathrm{int}} \equiv 1 \pmod{q_0}$이므로 모든 $\sigma = u(-1)g^e \in T$는 $\pi_{q_0}(\sigma) = (-1)\cdot 1^e = -1$을 만족한다.
- **희소성 $\mathrm{Sparse}(s, L, T)$ 귀류법 증명**: 만약 어떤 소수 $\ell \le L$, 정수 $0 < i < j < l_0(s)$, 부호 $\varepsilon, \varepsilon' \in \{\pm 1\}$, 그리고 $e_1, e_2, e_3 \in S$에 대하여 $\varphi_\ell(g^{e_2 - e_1}) = \varepsilon \ell^i$와 $\varphi_\ell(g^{e_3 - e_1}) = \varepsilon' \ell^j$가 동시에 성립한다고 가정하자.
  - **경우 1 ($\ell = 2$)**: $q_1$의 홀수 부분 $q_{1, 2'}$은 $3 l_0(s) = 3^{\lfloor \log_3 s \rfloor + 5}$의 배수이고 $g_{\mathrm{int}} \equiv 1 \pmod{3 l_0(s)}$이다. 따라서 첫째 식을 법 $3 l_0(s)$로 줄인 뒤 제곱하여 부호 $\varepsilon^2 = 1$을 없애면 $1 \equiv 4^i \pmod{3^{\lfloor \log_3 s \rfloor + 5}}$이 된다. 그러나 법 $3^{\lfloor \log_3 s \rfloor + 5}$에서 $4 = 1 + 3$의 곱셈 위수는 정확히 $3^{\lfloor \log_3 s \rfloor + 4} = l_0(s)$이므로 $0 < i < l_0(s)$와 모순된다.
  - **경우 2 ($\ell > 2$ 홀수 소수)**: 이때는 $2^{s+v} \mid q_{1, \ell'}$이다. 두 식을 법 $2^{s+v}$로 줄여 제곱하면 부호가 사라져 $\pi_{2^{s+v}}(g^{e_2 - e_1})^2 \equiv \ell^{2i}$ 및 $\pi_{2^{s+v}}(g^{e_3 - e_1})^2 \equiv \ell^{2j} \pmod{2^{s+v}}$가 되고, 각각 $j$제곱과 $i$제곱을 취해 $\ell^{2ij}$로 같게 놓으면
    $$
    \pi_{2^{s+v}}(g^{e_2 - e_1})^{2j} = \ell^{2ij} = \pi_{2^{s+v}}(g^{e_3 - e_1})^{2i}
    $$
    를 얻는다. $\pi_{2^{s+v}}(g)$의 위수가 정확히 $2^s$이므로 지수들이 법 $2^s$로 합동이어야 한다:
    $$
    2j(e_2 - e_1) \equiv 2i(e_3 - e_1) \pmod{2^s} \iff \big(2(j - i) + 2i\big)e_2 \equiv 2(j - i)e_1 + 2i e_3 \pmod{2^s}
    $$
    여기서 양의 정수 $\alpha := 2(j - i) > 0$, $\alpha' := 2i > 0$는 합이 $\alpha + \alpha' = 2j < 2 l_0(s) = L_{\mathrm{B}}$이므로, 앞서 증명한 베렌트 가중 3항 회피 성질에 의해 즉시 **$e_1 = e_2 = e_3$** 이 강제된다. 이를 원래 합동식에 되돌려 넣으면($v \ge 2$이므로 $2^{s+1} \mid 2^{s+v}$) $\ell^{2i} \equiv 1 \pmod{2^{s+1}}$이 된다. 그런데 홀수 $\ell \ge 3$에 대해 연속한 두 짝수 $\ell - 1, \ell + 1$ 중 하나는 $2$로 단 한 번만 나누어떨어지므로 $2$-진 부치 공식에 의해 $\ell^{2i} - 1$을 나누는 $2$의 최대 거듭제곱은 기껏해야 $2(\ell + 1)i$ 이하이다. 따라서 $2^{s+1} \le 2(\ell + 1)i \implies 2^s \le (\ell + 1)(2i) \le 2 l_0(s)(L + 1)$이 도출되어 네 번째 가정 $2l_0(s)(L + 1) < 2^s$와 모순된다. 그러므로 $\mathrm{Sparse}(s, L, T)$가 성립한다.

#### (2) 대척도 매개변수 선택 및 부등식 일괄 검산

고정된 $(q_0, d, \varepsilon)$에 대하여 먼저 정수 $n > \frac{6 \cdot 99 q_0 d}{\varepsilon}$을 고정하고, 충분히 큰 정수 $x$에 대해 $W := x^{\varepsilon/6}$ 및 $y := \log x$로 놓자. $\varepsilon < \frac{1}{100}$이고 $W = e^{(\varepsilon/6)y}$는 $y$의 지수함수이므로, 충분히 큰 $x$에서 다음 부등식들이 모두 동시에 성립한다($h_K$는 허수 이차체 $K$의 유수(Class number)로서 $d$에만 의존하는 고정 상수이다).

$$
100(6\log W + 1) \le y, \quad 10^{12} C_0(P) \le \log W, \quad 2 \cdot 10^6 y \le W, \quad 2h_K + 2 \le W, \quad 99 q_0 d y \le n\log W
$$

아울러 다항식 대 지수함수 비교에 의해 $(5184 y)^n \le W$와 $7776 y n 2^n \le W$도 성립한다. 정리의 조건 (3)대로 $m, r, s$를 잡으면 $m \le 2\sqrt{x}$, $r \le 3x^5$, 그리고 $2^s = m^{22} \le (2\sqrt{x})^{22} = 2^{22} x^{11}$로부터 $s \le 32 y$이다. 따라서
$$
q_2^2 = (q_0 d)^{2(s+6)} \le e^{99 q_0 d y} \le W^n
$$
이고, $L := kt = k(5r) \le 5r^2 \le 45 x^{10}$에 대하여 $2 l_0(s)(kt + 1) \le 162 s (45 x^{10} + 1) \ll x^{10}\log x < x^{11} \le m^{22} = 2^s$이므로 1단계의 네 가정이 모두 만족되어 $|\Phi_b| \ge T(s)/W^6$인 희소 집합 $\Phi_b := T$가 만들어진다.

이제 $x_1 := \lfloor \exp W \rfloor$로 잡고, $b$를 $\exp(W^6) = \exp(x^\varepsilon)$보다 큰 $q_1 x_1$의 최소 배수로 택하자. $q_1 x_1 \le x^{12} e^W \ll \exp(W^6)$이므로 $b \le \exp(x^\varepsilon) + q_1 x_1 < e \cdot \exp(x^\varepsilon)$가 되어 $\log x_1 \in [x^{\varepsilon/6} - 1, x^{\varepsilon/6}]$ 및 $\log b \in [x^\varepsilon, x^\varepsilon + 1]$을 얻는다. 특히 $W^6 = x^\varepsilon \le \log b$이므로 $|\Phi_b| \ge T(s)/W^6 \ge T(s)/\log b$가 보장되며, 위에서 확보한 $y$와 $W$의 부등식들로부터 3.1절의 5대 척도 부등식($10^{12}C_0(P) \le \log W < \log\log b$, $(\log b)^{100} \le (6\log W + 1)^{100}$ 대신 $x^\varepsilon + 1 \implies (\log b)^{100} \le x$, $10^6 \log x \le W - 1 \le \log x_1$, $10^6 \log x_1 \le 10^6 W \le W^6 \le \log b$, $(\log x_1)^6 \le W^6 \le \log b$)이 개별적으로 모두 성립한다.

#### (3) 유군 비둘기집 원리에 의한 주레벨 $M$ 과 레벨 소수 $N$ 구성

마지막으로 짧은 구간 소수에 대한 카를 지겔(1935)과 아놀드 발피시(1936)의 **지겔-발피시 정리** ([`appendix/01` 지겔-발피시 정리 문서](../appendix/01_analytic_theorems/siegel_walfisz_theorem.md) 정리 B 참고)를 호출한다. 이미 $q_2^2 \le W^n$을 확인했으므로, 충분히 큰 $x$에 대하여 구간 $[W, W^{n+7}]$ 안에 포함되는 길이 $W$짜리 모든 로그 창 $[U, U + W]$ 안에는 합동 조건 $p \equiv 1 \pmod{q_2^2}$ ($\log p \in [U, U + W]$)을 만족하는 소수 $p$가 존재한다.

1. **주레벨 $M = p_0 p_1$과 원소 $\bar{\pi}_M \in \mathcal{O}_K$ 구성**:
   $2h_K + 2 \le W \le W^5$이므로 $\log b \ge W^6 \ge (2h_K + 2)W$이다. 따라서 구간 $[10\log b, 11\log b] \subset [W, W^{n+7}]$ 안에 서로 겹치지 않는 $h_K + 1$개의 창
   $$
   \big[10\log b + 2i W,\; 10\log b + (2i + 1)W\big] \qquad (i = 0, 1, \dots, h_K)
   $$
   을 나란히 넣을 수 있고, 각 창에서 소수 $p_i \in [b^{10}, b^{11}]$ ($p_i \equiv 1 \pmod{q_2^2}$)를 하나씩 뽑으면 $h_K + 1$개의 서로 다른 소수를 얻는다. 이때 $q_1 d \mid q_2^2$로부터 $p_i \equiv 1 \pmod d$이므로 이차상호법칙($d \equiv 7 \pmod 8$)에 의해 $\chi_K(p_i) = \left(\frac{p_i}{d}\right) = \left(\frac{d}{p_i}\right)\!(-1)^0$ 또는 직접 $\left(\frac{-d}{p_i}\right) = \left(\frac{-1}{p_i}\right)\left(\frac{d}{p_i}\right) = (-1)^{\frac{p_i-1}{2}}(-1)^{\frac{p_i-1}{2}}\left(\frac{p_i}{d}\right) = \left(\frac{1}{d}\right) = 1$이어서 각 주 아이디얼 $(p_i) = I_i J_i$ ($J_i = \bar{I}_i$)는 $\mathcal{O}_K$ 안에서 두 소 아이디얼의 곱으로 분해된다.
   아이디얼 유군 $\mathrm{Cl}(\mathcal{O}_K)$의 원소 개수가 $h_K$개뿐이므로 비둘기집 원리([`00_bridge/03`단원 3.1절](../textbook/00_bridge/03_sets_groups_rings_fields.md))에 의해 $i \neq j$가 존재하여 유군 안에서 $[I_i] = [I_j]$이다. 한편 $I_j J_j = (p_j)$가 주 아이디얼이므로 $[J_j] = [I_j]^{-1}$이고, 따라서 $[I_i J_j] = [I_i][I_j]^{-1} = 1$이어서 $I_i J_j = (\bar{\pi}_M)$ ($\bar{\pi}_M \in \mathcal{O}_K$)은 주 아이디얼이 된다. $\pi_M := \overline{\bar{\pi}_M}$으로 놓으면 노름 비교($I_i \bar{I}_i J_j \bar{J}_j = (p_i p_j)$, $\bar{\pi}_M \pi_M > 0$이므로 단위 $\pm 1$까지 양수로 고정됨)에 의해 $\bar{\pi}_M \pi_M = p_i p_j =: M \in [b^{20}, b^{22}]$가 완성된다.
2. **레벨 소수 $N$과 원소 $\pi_N \in \mathcal{O}_E$ 구성**:
   판별식 상계 $1 \le \mathrm{rd}_E \le q_1 d \le b$, 가중치 범위 $\kappa(\tau) \in [a/x_1, b] \subset [1, b]$ (특히 평균 로그 가중치가 $\log(a/x_1) \ge \frac{999999}{10^6}\log b$ 이상임), 그리고 $M \in [b^{20}, b^{22}]$를 $\log N_-$ 정의식에 대입하면 $\log N_- \in [m\log b, 24 m\log b] \subset [W, W^{n+7}]$임을 확인한다. 따라서 창 $[\log N_-, \log N_- + W]$ 안에 $N \equiv 1 \pmod{q_2^2}$인 소수 $N$이 존재하며, $W = x^{\varepsilon/6} \le x^{\varepsilon/2} \le \sqrt{\log b}$이므로 $\log N \in [\log N_-, \log N_- + \sqrt{\log b}]$를 만족한다.
   나아가 $4 \mid q_0 \mid q_2^2$이므로 $N \equiv 1 \pmod 4$이다. 페르마의 두 제곱수 합 정리(Fermat / Euler 1754 — [`appendix/02` 이차상호법칙·두 제곱수 합 문서](../appendix/02_algebra_and_geometry_theorems/quadratic_reciprocity_and_two_squares.md) 정리 B 참고)에 의해 $N = a_0^2 + b_0^2$ ($a_0, b_0 \in \mathbb{Z}$)으로 쓸 수 있고, $4 \mid 5040 \mid q_1$ 덕분에 $4$차 단위근 $\sqrt{-1} = \zeta_{q_1}^{q_1/4} \in \mathcal{O}_E$이므로 $\pi_N := a_0 + b_0\sqrt{-1} \in \mathcal{O}_E$로 놓으면 정확히 $\pi_N \bar{\pi}_N = a_0^2 + b_0^2 = N$을 얻는다. 마지막으로 기준 지표 $\upsilon_1$은 주변 CM 바일 데이터로부터 무한 자리 가중치 $1$과 자명한 완만 부분을 갖도록 전역 공급된다. $\square$

---

## 3.3 공길이 미적분, 아델 높이, 비틀린 격자 곱 공식 (Colength Calculus, Adelic Heights, and the Twisted-Lattice Product Formula)

이제 제3장의 후반부 주제인 **비틀린 격자 높이 이론** 을 전개한다. 왜 평범한 정수 격자 $\mathbb{Z}^n$ 대신 '공길이 가분성'과 '비틀린 격자'라는 정교한 언어를 도입하는지 그 동기부터 살펴보자.

### 1. 가군의 공길이 가분성(Colength Divisibility)과 명제 3.2

우리가 다룰 보형 형식의 계수들은 모든 대수적 정수를 포함하는 거대한 복소 부분환 $\mathcal{O}_\iota = \{z \in \mathbb{C} : \|\iota(z)\|_{\overline{\mathbb{Q}}_\ell} \le 1\}$ 위에 살고 있다. 이 환은 $\mathbb{Z}_p$ 같은 이산부치환(DVR)과 달리 부치 값들이 유리수 전체로 조밀하게 퍼져 있어 고전적인 '조르당-횔더 가군 길이'를 바로 셀 수 없다. 그러나 **행렬식의 약수 관계** 만으로 부분가군의 상대적 크기를 정의하면, 유한생성 조건이나 이산성 조건 없이도 완벽한 선형대수 미적분이 작동한다([`04_padic_and_adelic_heights/02`단원](../textbook/04_padic_and_adelic_heights/02_modules_colength_and_smith_form.md)).

- **공길이 가분성 정의**: $O$를 가환환이라 하고, $U, V$를 $O$-가군, $M, N, P \subseteq V$와 $M', N' \subseteq U$를 $O$-부분가군이라 하자(본 3.3절에서만 $N$은 대역 레벨 소수가 아니라 국소 부분가군을 뜻한다). 원소 $z \in O$에 대하여, 모든 $n \in \mathbb{N}$과 임의의 유한 원소 모임 $\phi_1, \dots, \phi_n \in M$마다
  $$
  \det m \mid z \qquad \text{및} \qquad \sum_{k=1}^{n} m_{ik}\phi_k \in N \quad (\forall i \in \{1, \dots, n\})
  $$
  을 만족하는 정사각 행렬 $m \in M_{n \times n}(O)$가 존재할 때, **"$N$은 $M$ 안에서 $z$를 나누는 공길이를 갖는다($N$ has colength dividing $z$ in $M$)"** 고 말한다.
- **법 $p^n$ 전사 공길이 상계 정의**: 자기준동형사상 $y \in \mathrm{End}_O(V)$에 대하여 $y(M) \subseteq M$이고 어떤 정수 $l \le c$가 존재하여 $y(M) + p^n M$이 $M$ 안에서 $p^l$을 나누는 공길이를 가질 때, **"$y$는 $M$을 보존하며 공길이 기껏해야 $c$ 이내에서 법 $p^n$ 전사(Surjective modulo $p^n$ within colength at most $c$)이다"** 라고 말한다.

---

### 명제 3.2 (공길이 가분성의 성질, Colength Divisibility Properties)

1. **단조성과 추이성 (Monotonicity and Transitivity)**: $M \subseteq N$이면 $N$은 $M$ 안에서 임의의 $z$를 나누는 공길이를 갖는다(단위행렬 $m = I_n$, $\det I_n = 1 \mid z$ 선택). $z \mid z'$이고 $N$이 $M$ 안에서 $z$를 나누는 공길이를 가지면 $z'$를 나누는 공길이도 갖는다. 나아가 $N$이 $M$ 안에서 $z$를 나누는 공길이를 갖고 $P$가 $N$ 안에서 $a$를 나누는 공길이를 가지면, $P$는 $M$ 안에서 $za$를 나누는 공길이를 갖는다.
2. **당김, 밀어내기, 합성 덧셈성 (Pullback, Pushforward, and Additivity under Composition)**:
   - (i) *당김*: $O$-선형사상 $f : U \to_O V$가 $f(M') \subseteq M$과 $\forall x \in M'\big(f(x) \in N \implies x \in N'\big)$을 만족하면, "$N$이 $M$ 안에서 $z$를 나누는 공길이를 갖는다"는 사실로부터 "$N'$이 $M'$ 안에서 $z$를 나누는 공길이를 갖는다"가 따라 나온다.
   - (ii) *밀어내기*: $O$-선형사상 $f : V \to_O U$가 $M' \subseteq f(M) + N'$과 $f(N) \subseteq N'$을 만족하면, "$N$이 $M$ 안에서 $z$를 나누는 공길이를 갖는다"는 사실로부터 "$N'$이 $M'$ 안에서 $z$를 나누는 공길이를 갖는다"가 따라 나온다.
   - (iii) *합성 덧셈성*: $M$을 보존하는 자기준동형사상들의 유한 곱 $\prod T_\alpha$에 대하여, 법 $p^n$ 전사성에 대한 공길이 지수 상계들은 서로 더해진다(Additive).
3. **부치환 위의 스미스 표준형과 DVR 길이 상계 (Smith Normal Form over Valuation Rings and DVR Length Bound)**: $O$를 부치 정역(Valuation domain, 임의의 두 원소 중 하나가 다른 하나를 나누는 정역)이라 하자. 임의의 $O$-선형범함수 $f : V \to_O O$와 $a \in O$에 대하여, $M \cap f^{-1}(aO)$는 $M$ 안에서 $a$를 나누는 공길이를 갖는다. 그 귀결로서 임의의 유한 부분집합 $s \subset V$에 대하여 $(N + zV)$는 $(N + \mathrm{span}_O s)$ 안에서 $z^{|s|}$을 나누는 공길이를 갖는다. 특히 $O$가 이산부치환(DVR, 부치 $v$)이고 $M$이 유한생성이며 $N$이 $M$ 안에서 $z$를 나누는 공길이를 가지면, 상대 $O$-가군 길이는 $\ell_O\big(M / (M \cap N)\big) \le v(z)$를 만족한다.

---

### 명제 3.2의 증명

- **(1) 및 (2)**: 행렬식의 곱셈성 $\det(m'm) = (\det m')(\det m)$과 $O$-선형성으로부터 직접 확인된다.
  - 추이성: $\phi_1, \dots, \phi_n \in M$에 대해 $\psi_k := \sum_j m_{kj}\phi_j \in N$ ($\det m \mid z$)을 먼저 잡고, 다시 $\psi_1, \dots, \psi_n \in N$에 대해 $\sum_k m'_{ik}\psi_k \in P$ ($\det m' \mid a$)를 잡으면 합성 행렬 $m'm$이 $\det(m'm) \mid za$와 $\sum_j (m'm)_{ij}\phi_j \in P$를 만족한다.
  - 당김(i)은 $f(\phi'_k) \in M$에 대한 행렬 $m$을 그대로 써서 $f\big(\sum_k m_{ik}\phi'_k\big) = \sum_k m_{ik}f(\phi'_k) \in N \implies \sum_k m_{ik}\phi'_k \in N'$으로 얻고, 밀어내기(ii)는 각 $\phi'_k \in M'$을 $\phi'_k = f(\phi_k) + \nu'_k$ ($\phi_k \in M, \nu'_k \in N'$)로 분해한 뒤 $\phi_k$들에 대한 행렬 $m$을 곱해 $\sum_k m_{ik}\phi'_k = f\big(\sum_k m_{ik}\phi_k\big) + \sum_k m_{ik}\nu'_k \in f(N) + N' \subseteq N'$으로 얻는다.
  - 합성 덧셈성(iii): 두 연산자 $T_1, T_2$가 각각 공길이 $l_1 \le c_1$, $l_2 \le c_2$로 조건을 만족할 때, $T_1$의 선형성과 $T_1(M) \subseteq M$으로부터 $T_1\big(T_2(M) + p^n M\big) \subseteq T_1 T_2(M) + p^n M$이다. 밀어내기(ii)를 $M' = T_1(M) + p^n M$, $N' = T_1 T_2(M) + p^n M$에 적용하면 $T_1 T_2(M) + p^n M$이 $T_1(M) + p^n M$ 안에서 $p^{l_2}$를 나누는 공길이를 가지므로, 추이성(1)과 귀납법에 의해 전체 곱의 공길이 지수는 $\sum l_\alpha \le \sum c_\alpha$를 만족한다.
- **(3)**: 먼저 선형범함수 핵에 대한 주장을 보이자. $\phi_1, \dots, \phi_n \in M$이 주어졌을 때($n = 0$이면 자명), 부치 정역에서는 유한 개의 주 아이디얼 $\big(f(\phi_1)\big), \dots, \big(f(\phi_n)\big)$이 포함 관계로 전순서를 이루므로 최대 아이디얼을 달성하는 인덱스 $p \in \{1, \dots, n\}$이 존재한다. 그러면 모든 $i$에 대해 $f(\phi_i) \in \big(f(\phi_p)\big)$이므로 어떤 $c_i \in O$가 존재하여 $f(\phi_i) = c_i f(\phi_p)$이다(만약 $f(\phi_p) = 0$이면 모든 $f(\phi_i) = 0$이므로 $c_i = 0$). 이제 단위행렬 $I_n$에서 **$p$번째 열만** 행 $p$에는 $a$, 행 $i \neq p$에는 $-c_i$로 교체한 행렬 $m \in M_{n \times n}(O)$을 만들자. $p$번째 열을 따라 여인수 전개를 하면 삼각 구조에 의해 정확히 $\det m = a$이다([`00_bridge/04`단원 3.1절](../textbook/00_bridge/04_linear_algebra_and_hermitian_spaces.md)). 그리고 각 행 $i$의 변환 벡터를 확인하면:
  - $i = p$일 때: $\sum_k m_{pk}\phi_k = a\phi_p \in M$이고 $f(a\phi_p) = a f(\phi_p) \in aO$,
  - $i \neq p$일 때: $\sum_k m_{ik}\phi_k = \phi_i - c_i \phi_p \in M$이고 $f(\phi_i - c_i \phi_p) = f(\phi_i) - c_i f(\phi_p) = 0 \in aO$
  이므로 모든 변환 벡터가 $M \cap f^{-1}(aO)$에 속한다. $|s|$개 생성원에 좌표별 선형범함수($z$ 가분성)와 추이성을 $|s|$번 반복(또는 부치환 위의 스미스 표준형 — [`appendix/02` 스미스 표준형 문서](../appendix/02_algebra_and_geometry_theorems/smith_normal_form_and_nakayama.md) 정리 A 참고)하면 $(N + zV)$가 $(N + \mathrm{span}_O s)$ 안에서 $z^{|s|}$을 나누는 공길이를 갖는다.
  마지막으로 $O$가 DVR이고 $M = \mathrm{span}_O(\phi_1, \dots, \phi_n)$일 때, 행렬 $m$에 스미스 표준형 $m = Q\,\mathrm{diag}(a_1, \dots, a_n)\,P$ ($P, Q \in GL_n(O)$)를 적용하자. 그러면 $\psi := P\phi$는 여전히 $M$을 생성하고 $Q^{-1}(m\phi)$의 각 성분 $a_j \psi_j$가 $N$에 속하므로, 몫가군 $M / (M \cap N)$은 $\bigoplus_{j=1}^n O / (a_j)$의 몫이 된다. 따라서 $\ell_O(M/N) := \ell_O\big(M / (M \cap N)\big) \le \sum_{j=1}^n v(a_j) = v(\det m) \le v(z)$이다. $\square$

---

### 2. 아델 높이 $\mathrm{ht}(\alpha) \le H$, 비틀린 격자, 그리고 명제 3.3

이제 모든 소수 $\ell$과 복소 자리를 하나로 묶는 아델 높이와 비틀린 격자의 공리계를 세운다([`04_padic_and_adelic_heights/01, 03`단원](../textbook/04_padic_and_adelic_heights/README.md)).

- **$\iota$-부치환과 아델 높이 정의**: 각 소수 $\ell$과 체 동형사상 $\iota : \mathbb{C} \xrightarrow{\sim} \overline{\mathbb{Q}}_\ell$ ($\iota \mid \ell$로 표기; 선택 공리에 의해 모든 소수 $\ell$마다 존재함)에 대하여, 켤레 동형사상 $\bar{\iota}(z) := \iota(\bar{z})$, **$\iota$-부치환** $\mathcal{O}_\iota := \{z \in \mathbb{C} : \|\iota(z)\|_{\overline{\mathbb{Q}}_\ell} \le 1\}$, 그리고 $\iota$-절댓값 $\|x\|_\iota := \|\iota(x)\|_{\overline{\mathbb{Q}}_\ell}$을 정의한다. 비-아르키메데스 절댓값은 덧셈에서 상수 배 손실이 전혀 발생하지 않는 **초거리 삼각부등식(Ultrametric triangle inequality)** $\|x + y\|_\iota \le \max(\|x\|_\iota, \|y\|_\iota)$을 만족한다.
  첨자 $\iota \mid \ell$로 색인된 복소수 가족 $\alpha = (\alpha_\iota)$와 실수 $H \in \mathbb{R}$에 대하여, 다음 조건을 만족하는 **$\iota$에 무관한 공통 비영 승수(Common nonzero multiplier) $\eta \in \mathbb{C}^\times$**, 실수 $r_0 \in \mathbb{R}$, 비음수 함수 $h : \mathbb{N} \to \mathbb{R}_{\ge 0}$이 존재할 때 **$\mathrm{ht}(\alpha) \le H$** 라 표기한다.
  $$
  |\sigma(\eta)| \le e^{r_0} \;\;(\forall \sigma \in \mathrm{Aut}(\mathbb{C})), \qquad \|\eta \alpha_\iota\|_\iota \le \ell^{h(\ell)} \;\;(\forall \iota \mid \ell), \qquad r_0 + \sum_{\ell \in T} h(\ell)\log \ell \le H \;\;(\forall \text{ 유한 소수 집합 } T)
  $$
  > **직관**: 유리수 $\alpha = \frac{1}{5}$의 높이를 잴 때 공통 승수 $\eta = 5$를 곱하면 모든 소수에서 정수가 되는 대신 아르키메데스 크기 $r_0 = \log 5$를 지불하여 $\mathrm{ht}(1/5) \le \log 5$가 된다. 만약 반대로 $\alpha = 5$라면 $\eta = \frac{1}{5}$($r_0 = -\log 5$, $h(5) = 0$이 아니라 $\|\frac{1}{5}\cdot 5\|_\iota = \|1\|_\iota = 1$이므로 여전히 $h \equiv 0$)을 곱해 **음수 높이** $\mathrm{ht}(5) \le -\log 5$를 얻는다. 제7장에서 사슬 부피 비 $Z(1)/Z(\xi_\iota)$가 모든 소수에서 거대한 정수로 나누어떨어지는 성질을 보일 때 바로 이 **거대한 음수 아델 높이** $b_{\mathrm{vol}} \approx -d_T\mathcal{M}$이 등장하여 하계를 밀어 올린다.

- **$T$-비틀린 격자($T$-Twisted Lattice)의 정의**: 유한차원 복소 내적공간 $V$와 항등원 $1$을 포함하는 비틀림 첨자 집합 $T$가 주어졌다고 하자. $V$ 위의 **$T$-비틀린 격자** 는 다음 데이터로 구성된다.
  1. 각 $\xi \in T$마다 복소 내적공간 $S(\xi)$로 가는 복소 선형사상 $\Theta_\xi : V \to_{\mathbb{C}} S(\xi)$, 각 소수 $\ell$에서의 허용 관계(Admissibility relation), 그리고 부분가군들 $\Lambda_{\xi, \iota} \subseteq S(\xi)$ ($\mathcal{O}_\iota$-가군)로서 **적분 내적 공리**: $\xi$가 $\ell$에서 허용될 때마다 모든 $\varphi \in \Lambda_{\xi, \bar{\iota}}$와 $\varphi' \in \Lambda_{\xi, \iota}$에 대하여
     $$
     \big\|\langle \varphi, \varphi' \rangle_{\mathbb{C}}\big\|_\iota \le 1
     $$
     을 만족함;
  2. 자명한 비틀림 공간 $S(1)$ 위에 주어진 선형 좌표 사상 $\mathrm{coord} : S(1) \to \mathbb{C}^{d_0}$와 **양정부호 유리수 행렬** $G_0 \in M_{d_0}(\mathbb{Q})$로서 모든 $\varphi, \varphi' \in S(1)$에 대해 $\langle \varphi, \varphi' \rangle_{\mathbb{C}} = (\mathrm{coord}\,\varphi)^* G_0 (\mathrm{coord}\,\varphi')$를 만족함.

  이제 **비틀린 부피(Twisted volume)** 를 $Z(\xi) := \det(\Theta_\xi^* \Theta_\xi)$로 놓고, 다음 세 측정치를 정의한다.
  - **적분 벡터(Integral vectors)**: $V^{\mathrm{int}}(\iota) := \big\{y \in V \;\big|\; \ell\text{에서 허용되는 모든 }\xi\text{에 대하여 } \Theta_\xi(y) \in \Lambda_{\xi, \iota}\big\}$.
  - **로그 지표 상계 $\mathrm{ind}(y) \le \delta$** ($y = (y_1, \dots, y_n) \in V^n$): 모든 유한 소수 집합 $U$에서 $\sum_{\ell \in U} e(\ell)\log \ell \le \delta$를 만족하는 비음수 함수 $e : \mathbb{N} \to \mathbb{R}_{\ge 0}$가 존재하여, 모든 $\iota \mid \ell$마다 행렬 $u \in M_{n \times n}(\mathcal{O}_\iota)$가 존재해 $\|\det u\|_\iota \ge \ell^{-e(\ell)}$ 및 $\sum_{k=1}^n u_{ik} y_k \in V^{\mathrm{int}}(\iota)$ ($\forall i$)를 만족함.
  - **켤레 노름과 공부피 상계 $\mathrm{cov}(y) \le c$**: $\mathrm{coord}_\sigma(v) := \sigma \circ \mathrm{coord}(\Theta_1 v)$로 두고 켤레 노름 제곱을 $\|\Theta_1 v\|_\sigma^2 := \mathrm{Re}\big(\mathrm{coord}_\sigma(v)^* G_0 \mathrm{coord}_\sigma(v)\big)$로 정의한다. 모든 $\sigma \in \mathrm{Aut}(\mathbb{C})$에 대하여 $\big|\det\big((\mathrm{coord}_\sigma y_i)^* G_0 (\mathrm{coord}_\sigma y_k)\big)\big| \le e^c$가 성립할 때 $\mathrm{cov}(y) \le c$라 쓴다.

---

### 명제 3.3 (아델 높이 미적분과 아다마르·피셔 공부피 상계)

1. **높이 미적분과 유리수 곱 공식 (Height Calculus and Product Formula)**: $\mathrm{ht}(\alpha) \le H$이고 $\mathrm{ht}(\beta) \le H'$이면 $\mathrm{ht}(\alpha\beta) \le H + H'$(승수 $\eta\eta'$ 사용)이고 $\mathrm{ht}(\alpha^n) \le nH$이다. 또한 모든 $\sigma \in \mathrm{Aut}(\mathbb{C})$에서 $|\sigma(z)| \le e^{c'}$을 만족하는 상수 $z \in \mathbb{C}^\times$에 대하여 $\mathrm{ht}(z^{-1}) \le c'$이다(승수 $\eta = z$, $r_0 = c'$, $h \equiv 0$ 선택 시 $\|\eta z^{-1}\|_\iota = \|1\|_\iota = 1$). 나아가 $\mathbb{Q}^\times$ 위의 로그 곱 공식 $\log|q| + \sum_{p < M}\log|q|_p = 0$에 의하여 다음이 성립한다:
   - (i) $\mathrm{ht}(1) \le c$이면 $c \ge 0$이다;
   - (ii) 상수 $z \in \mathbb{C}^\times$가 $\mathrm{ht}(z) \le c$이고 모든 $\sigma \in \mathrm{Aut}(\mathbb{C})$에서 $|\sigma(z)| \le e^{c'}$을 만족하면, $-c \le c'$이다.
2. **아다마르·피셔 공부피 상계와 켤레 쌍대성 (Hadamard/Fischer Covolume Bounds and Conjugate Pairing)**: $\sigma \in \mathrm{Aut}(\mathbb{C})$에 대하여 $\sigma'(z) := \overline{\sigma(\bar{z})} \in \mathrm{Aut}(\mathbb{C})$라 놓으면 $\sigma\langle \Theta_1 v, \Theta_1 w \rangle_{\mathbb{C}} = \mathrm{coord}_{\sigma'}(v)^* G_0 \mathrm{coord}_\sigma(w)$이다. 만약 $\mathrm{cov}(y) \le c$이면 외거듭제곱 코시-슈바르츠 부등식에 의해 $\big|\sigma\big(\det(\langle \Theta_1 y_i, \Theta_1 y_k \rangle)\big)\big| \le e^c$이다. 특히 $z = (z_1, \dots, z_{n'})$이 모든 $i$와 $\sigma$에 대해 $\|\Theta_1 z_i\|_\sigma^2 \le e^h$를 만족하면 아다마르 부등식에 의해 $\mathrm{cov}(z) \le n'h$이며, 이를 $\mathrm{cov}(y) \le c$와 결합하면 블록 양반정부호 피셔 부등식에 의해 $\mathrm{cov}(y, z) \le c + n'h$이다.

---

### 명제 3.3의 증명

- **(1)**: 먼저 $\mathrm{ht}(1) \le c$가 $(\eta, r_0, h)$에 의해 보증된다고 하자. 특히 소수 $\ell = 2$ 위의 **모든** 체 동형사상 $\iota : \mathbb{C} \xrightarrow{\sim} \overline{\mathbb{Q}}_2$에서 $\|\eta\|_\iota \le 2^{h(2)}$로 유계이므로 반드시 $\eta \in \overline{\mathbb{Q}}^\times$(대수적 수)이어야 한다 — 만약 $\eta$가 $\mathbb{Q}$ 위에서 초월수라면, 고정된 $\iota_0 \mid 2$에 대해 $\mathbb{Q}(\eta)$ 위의 치환 $\eta \mapsto 2^{-m}\eta$를 확장한 $\tau_m \in \mathrm{Aut}(\mathbb{C})$와 합성한 동형사상 $\iota_m = \iota_0 \circ \tau_m \mid 2$에서 $\|\eta\|_{\iota_m} = 2^m \|\eta\|_{\iota_0} \to \infty$ ($m \to \infty$)가 되어 유계성에 모순이기 때문이다([`04_padic_and_adelic_heights/01`단원 정리 1.5](../textbook/04_padic_and_adelic_heights/01_padic_numbers_and_valuations.md)).
  이제 유한 확장 수체 $F := \mathbb{Q}(\eta)$ (차수 $n = [F : \mathbb{Q}] \ge 1$)를 잡고 유리수 체 노름 $q := N_{F/\mathbb{Q}}(\eta) \in \mathbb{Q}^\times$를 생각하자. $F$에서 $\mathbb{C}$로 가는 $n$개의 서로 다른 $\mathbb{Q}$-매장 $\tau_1, \dots, \tau_n$을 각각 $\sigma_j \in \mathrm{Aut}(\mathbb{C})$로 확장하면 $|q| = \prod_{j=1}^n |\sigma_j(\eta)| \le (e^{r_0})^n$, 즉 $\log|q| \le n r_0$이다. 똑같이 임의의 소수 $\ell$에 대해 $F \hookrightarrow \overline{\mathbb{Q}}_\ell$로 가는 $n$개의 매장들을 각각 $\iota_j \mid \ell$로 확장하면 $|q|_\ell = \prod_{j=1}^n \|\eta\|_{\iota_j} \le \ell^{n h(\ell)}$, 즉 $\log|q|_\ell \le n h(\ell)\log \ell$이다.
  기약분수 $q = q_{\mathrm{num}} / q_{\mathrm{den}}$에 대하여 $M := |q_{\mathrm{num}}| + q_{\mathrm{den}} + 1$로 놓으면 $p \ge M$인 모든 소수는 분자와 분모 어느 쪽도 나누지 못하므로 $|q|_p = 1$ ($\log|q|_p = 0$)이다. 따라서 유리수 유일 소인수분해의 로그 곱 공식에 대입하면(그림 3.2(a) 참조)
  $$
  0 = \log|q| + \sum_{\ell < M} \log|q|_\ell \le n\left(r_0 + \sum_{\ell < M} h(\ell)\log \ell\right) \le n c
  $$
  이며, $n \ge 1$로 나누면 $c \ge 0$을 얻는다. 상수 $z \in \mathbb{C}^\times$에 관한 (ii)는 $\mathrm{ht}(z) \le c$와 $\mathrm{ht}(z^{-1}) \le c'$에 곱셈 덧셈성을 적용해 $\mathrm{ht}(1) = \mathrm{ht}(z \cdot z^{-1}) \le c + c' \implies c + c' \ge 0 \iff -c \le c'$로 즉시 증명된다.
- **(2)**: $G_0 \in M_{d_0}(\mathbb{Q})$는 유리수 행렬이므로 $\sigma(G_0) = G_0$이고 양정부호이다. 따라서 $\mathrm{coord}_\sigma$ 좌표계에서 그람 행렬들에 자크 아다마르(1893)의 행렬식 부등식, 에른스트 피셔(1908)의 블록 부등식, 그리고 $\bigwedge^n$ 위의 외거듭제곱 코시-슈바르츠 부등식([`00_bridge/04`단원 3.4~3.5절](../textbook/00_bridge/04_linear_algebra_and_hermitian_spaces.md) 직접 검산 및 [`appendix/02` 아다마르·피셔 부등식 문서](../appendix/02_algebra_and_geometry_theorems/hadamard_and_fischer_inequalities.md) 참고)을 차례로 적용하면 모든 주장이 성립한다. $\square$

---

### 3. 비틀린 격자 곱 공식 (정리 3.4)

이제 제3장의 최종 결론이자 제7장(정리 C 증명)에서 직접 활용되는 공식을 증명한다.

---

### 정리 3.4 (비틀린 격자 곱 공식, Twisted-Lattice Product Formula)

유한차원 복소 내적공간 $V$ 위에 모든 $\xi \in T$에 대하여 $\Theta_\xi$가 **단사(Injective)** 인 $T$-비틀린 격자가 주어졌다고 하자. $w = (y_1, \dots, y_n, z_1, \dots, z_{n'})$을 $V$의 기저라 하자($\dim_{\mathbb{C}} V = n + n'$). 각 $\iota \mid \ell$마다 $\ell$에서 허용되는 비틀림 $\xi_\iota \in T$가 하나씩 주어지고 함수 $\gamma : T \to \mathbb{C}^\times$가 주어졌을 때, 다음 네 가정이 성립한다고 하자.

1. 주 기저 $y$에 대한 공부피 및 지표 상계: $\mathrm{cov}(y) \le c$ 및 $\mathrm{ind}(y) \le \delta$;
2. 보조 기저 $z$에 대한 스칼라 적분성: 모든 $i \in \{1, \dots, n'\}$, 모든 $\iota \mid \ell$, 그리고 $\ell$에서 허용되는 모든 $\xi$에 대하여 $\gamma(\xi)\Theta_\xi(z_i) \in \Lambda_{\xi, \iota}$;
3. 보조 기저 $z$에 대한 아르키메데스 길이 상계: 모든 $i \in \{1, \dots, n'\}$와 모든 $\sigma \in \mathrm{Aut}(\mathbb{C})$에 대하여 $\|\Theta_1 z_i\|_\sigma^2 \le e^{b_{\mathrm{short}}}$;
4. 분모 및 부피 비의 아델 높이 상계: $\mathrm{ht}\big(\iota \mapsto |\gamma(\xi_\iota)|^{-2}\big) \le b_{\mathrm{denom}}$ 및 $\mathrm{ht}\big(\iota \mapsto Z(1)/Z(\xi_\iota)\big) \le b_{\mathrm{vol}}$.

그러면 다음 **비틀린 격자 곱 부등식(Twisted-lattice product inequality)** 이 성립한다.

$$
0 \le c + 2\delta + n'\big(b_{\mathrm{short}} + b_{\mathrm{denom}}\big) + b_{\mathrm{vol}}
$$

---

### 정리 3.4의 증명 및 단계별 해설

그림 3.2(b)의 흐름도를 따라 세 단계로 깔끔하게 완결된다.

![유리수 곱 공식 시소와 비틀린 격자 곱 공식의 3단계 조립 구조](../img/main_proof/03_twisted_lattice_product_formula.png)

> **그림 3.2**: (a) 유리수 $q = \frac{12}{35} = 2^2 \cdot 3 \cdot 5^{-1} \cdot 7^{-1}$에서 복소수 로그 크기와 각 $p$-진 로그 절댓값의 합이 정확히 $0$을 이루는 시소 법칙과 명제 3.3(1)의 하계 원리. (b) 정리 3.4의 3단계 증명 아키텍처: $\iota$마다 비틀림 $\xi_\iota$를 바꾸어 계산하더라도 그람 행렬식 비율 공식을 통해 $\iota$에 무관한 고정 상수 $\mathrm{Gram}(1) \neq 0$ 하나로 모여 곱 공식이 작동한다.

#### Step 1: 그람 행렬식 인수분해와 자리별 항등식

각 $\xi \in T$에 대하여 완비 기저 $w = (w_1, \dots, w_{n+n'})$의 상들이 이루는 그람 행렬식을 $\mathrm{Gram}(\xi) := \det\big(\langle \Theta_\xi w_i, \Theta_\xi w_k \rangle_{\mathbb{C}}\big)_{1 \le i,k \le n+n'}$이라 놓자. $w$가 $V$의 기저이므로 선형사상 합성에 대한 그람 행렬식 공식([`00_bridge/04`단원 정리 4.4](../textbook/00_bridge/04_linear_algebra_and_hermitian_spaces.md))에 의해
$$
\mathrm{Gram}(\xi) = Z(\xi)\det\big(\langle w_i, w_k \rangle_V\big)
$$
이다. 모든 $\Theta_\xi$가 단사이므로 $Z(\xi) > 0$ ($Z(\xi) \neq 0$)이고 $\mathrm{Gram}(1) \neq 0$이다. 따라서 미지의 내적 행렬식 $\det(\langle w_i, w_k \rangle_V) = \mathrm{Gram}(\xi_\iota)/Z(\xi_\iota)$를 대입하고 $|\gamma(\xi_\iota)|^{2n'}$을 곱했다 나누면, **모든** $\iota \mid \ell$에 대하여 좌변이 $\iota$에 무관한 단일 상수 $\mathrm{Gram}(1)$로 고정된 항등식을 얻는다.

$$
\mathrm{Gram}(1) = \Big(|\gamma(\xi_\iota)|^{2n'}\mathrm{Gram}(\xi_\iota)\Big) \cdot \Big(|\gamma(\xi_\iota)|^{-2}\Big)^{n'} \cdot \frac{Z(1)}{Z(\xi_\iota)}
$$

#### Step 2: 비틀린 그람 행렬식의 아델 높이 상계 ($2\delta$ 도출)

하나의 자리 $\iota \mid \ell$을 고정하고 $\xi := \xi_\iota$라 쓰자($\xi$는 $\ell$에서 허용됨). 가정 (1)의 $\mathrm{ind}(y) \le \delta$에 의해, 유한 소수 합 상계가 $\sum_{\ell \in U} e(\ell)\log \ell \le \delta$인 비음수 함수 $e$를 택하고, 자리 $\iota$와 켤레 자리 $\bar{\iota} \mid \ell$에서 각각 행렬식 손실이 $\|\det u\|_\iota, \|\det u'\|_{\bar{\iota}} \ge \ell^{-e(\ell)}$ 이하이면서 $y$를 $V^{\mathrm{int}}(\iota)$ 및 $V^{\mathrm{int}}(\bar{\iota})$ 안으로 보내는 행렬 $u \in M_n(\mathcal{O}_\iota)$와 $u' \in M_n(\mathcal{O}_{\bar{\iota}})$를 고른다.

이제 $(n + n') \times (n + n')$ 블록 대각행렬을 다음과 같이 조립한다.
$$
v := \mathrm{diag}\big(u,\, \gamma(\xi)I_{n'}\big), \qquad v' := \mathrm{diag}\big(u',\, \gamma(\xi)I_{n'}\big)
$$
$\sum_k u_{ik}\Theta_\xi(y_k) = \Theta_\xi\big(\sum_k u_{ik} y_k\big) \in \Lambda_{\xi, \iota}$이고 가정 (2)에 의해 $\gamma(\xi)\Theta_\xi(z_i) \in \Lambda_{\xi, \iota}$이므로, 행렬 $v$는 완비 기저의 상 $\{\Theta_\xi w_k\}$ 전체를 격자 $\Lambda_{\xi, \iota}$ 안으로 보낸다. 똑같은 이유로 $v'$는 $\{\Theta_\xi w_k\}$ 전체를 켤레 격자 $\Lambda_{\xi, \bar{\iota}}$ 안으로 보낸다.
변환된 두 벡터 모임 사이의 내적 행렬은 $\overline{v'} \, M_\xi \, v^\top$ 꼴(행렬식 $\overline{\det v'} \cdot \mathrm{Gram}(\xi) \cdot \det v$)이며, 그 모든 성분이 적분 내적 공리 $\|\langle \varphi, \varphi' \rangle_{\mathbb{C}}\|_\iota \le 1$에 의해 $\mathcal{O}_\iota$에 속한다. 라이프니츠 행렬식 전개에 초거리 삼각부등식을 적용하면 덧셈에서 계수 손실이 전혀 붙지 않고($\|\overline{\det v'}\|_\iota = \|\iota(\overline{\det v'})\|_{\overline{\mathbb{Q}}_\ell} = \|\bar{\iota}(\det v')\|_{\overline{\mathbb{Q}}_\ell} = \|\det v'\|_{\bar{\iota}}$이므로) 즉시 다음 부등식을 얻는다.

$$
\|\det v'\|_{\bar{\iota}} \cdot \|\mathrm{Gram}(\xi)\|_\iota \cdot \|\det v\|_\iota \le 1
$$

한편 $|\gamma(\xi)|^2 = \overline{\gamma(\xi)}\gamma(\xi)$이므로 $\|\gamma(\xi)\|_{\bar{\iota}}\|\gamma(\xi)\|_\iota = \|\iota(\overline{\gamma(\xi)}\gamma(\xi))\|_{\overline{\mathbb{Q}}_\ell} = \big\||\gamma(\xi)|^2\big\|_\iota$이다. 또한 $\beta := e(\ell)\log \ell$로 놓으면 $\|\det v\|_\iota = \|\det u\|_\iota \|\gamma(\xi)\|_\iota^{n'} \ge e^{-\beta}\|\gamma(\xi)\|_\iota^{n'}$이고 $\|\det v'\|_{\bar{\iota}} \ge e^{-\beta}\|\gamma(\xi)\|_{\bar{\iota}}^{n'}$이다. 이를 대입해 정리하면
$$
\begin{aligned}
\big\||\gamma(\xi)|^{2n'}\mathrm{Gram}(\xi)\big\|_\iota
&= e^{2\beta}\big(e^{-\beta}\|\gamma(\xi)\|_{\bar{\iota}}^{n'}\big) \|\mathrm{Gram}(\xi)\|_\iota \big(e^{-\beta}\|\gamma(\xi)\|_\iota^{n'}\big) \\
&\le e^{2\beta}\|\det v'\|_{\bar{\iota}} \cdot \|\mathrm{Gram}(\xi)\|_\iota \cdot \|\det v\|_\iota \le e^{2\beta} = \ell^{2e(\ell)}
\end{aligned}
$$
이다. 공통 승수를 $\eta = 1$ ($r_0 = 0$)로 잡고 $h(\ell) = 2e(\ell)$을 유한 소수 집합 $U$ 위에서 합산하면 $\sum_{\ell \in U} 2e(\ell)\log \ell \le 2\delta$이므로, 아델 높이 정의로부터 곧바로
$$
\mathrm{ht}\Big(\iota \mapsto |\gamma(\xi_\iota)|^{2n'}\mathrm{Gram}(\xi_\iota)\Big) \le 2\delta
$$
가 확립된다.

#### Step 3: 높이 덧셈성과 유리수 곱 공식에 의한 마감

Step 1의 항등식에 Step 2의 상계, 가정 (4)의 두 높이 상계, 그리고 명제 3.3(1)의 곱셈에 대한 높이 덧셈성을 결합하면, $0$이 아닌 고정 복소 상수 $\mathrm{Gram}(1) \neq 0$에 대하여
$$
\mathrm{ht}\big(\mathrm{Gram}(1)\big) \le 2\delta + n' b_{\mathrm{denom}} + b_{\mathrm{vol}}
$$
을 얻는다. 다른 한편으로 아르키메데스 쪽에서는 가정 (1)의 $\mathrm{cov}(y) \le c$와 가정 (3)의 $\|\Theta_1 z_i\|_\sigma^2 \le e^{b_{\mathrm{short}}}$에 명제 3.3(2)(피셔 부등식과 켤레 쌍대성)를 적용하면 $\mathrm{cov}(w) \le c + n' b_{\mathrm{short}}$이므로, 모든 $\sigma \in \mathrm{Aut}(\mathbb{C})$에 대하여
$$
\big|\sigma\big(\mathrm{Gram}(1)\big)\big| \le \exp(c + n' b_{\mathrm{short}})
$$
가 성립한다. 이제 상수 $z = \mathrm{Gram}(1) \neq 0$에 명제 3.3(1)(ii)($-H \le c'$)를 그대로 적용하면
$$
-\big(2\delta + n' b_{\mathrm{denom}} + b_{\mathrm{vol}}\big) \le c + n' b_{\mathrm{short}}
$$
를 얻으며, 우변으로 이항하면 원하는 부등식 $0 \le c + 2\delta + n'(b_{\mathrm{short}} + b_{\mathrm{denom}}) + b_{\mathrm{vol}}$이 완성된다. $\square$

---

## 제3장 참고 교재 및 부록 길잡이

| 본문 개념 및 정리 | 연결되는 기초 교과서 (`textbook/`) | 연결되는 고전 정리 부록 (`appendix/`) |
| :--- | :--- | :--- |
| 이차상호법칙으로 본 $p \mid q_1$ 완전분해성($\chi_K(p) = 1$), 원시 단위근 | [`00_bridge/01`~`02`단원](../textbook/00_bridge/02_modular_arithmetic_and_primes.md), [`03_algebraic_number_theory/01`단원](../textbook/03_algebraic_number_theory/01_quadratic_and_cyclotomic_cm_fields.md) | [`quadratic_reciprocity_and_two_squares.md`](../appendix/02_algebra_and_geometry_theorems/quadratic_reciprocity_and_two_squares.md) |
| 원분 CM 체 $E = K(\zeta_{q_1})$, 무한 자리 군 $\Phi$, 아이디얼 유군 $\mathrm{Cl}(\mathcal{O}_K)$, $\pi_N \bar{\pi}_N = N$ | [`03_algebraic_number_theory/01`~`02`단원](../textbook/03_algebraic_number_theory/02_ideals_splitting_and_class_group.md) | [`quadratic_reciprocity_and_two_squares.md`](../appendix/02_algebra_and_geometry_theorems/quadratic_reciprocity_and_two_squares.md) |
| 구면 베렌트 구성, 승강 보조정리, $\mathrm{Sparse}(s, kt, \Phi_b)$, 짧은 구간 지겔-발피시 정리 | [`00_bridge/03`단원 3절](../textbook/00_bridge/03_sets_groups_rings_fields.md), [`03_algebraic_number_theory/03`단원](../textbook/03_algebraic_number_theory/03_behrend_sets_and_siegel_walfisz.md) | [`behrend_ap_free_construction.md`](../appendix/02_algebra_and_geometry_theorems/behrend_ap_free_construction.md), [`siegel_walfisz_theorem.md`](../appendix/01_analytic_theorems/siegel_walfisz_theorem.md) |
| 에르미트 공간 사슬 $X_j, Y_j$, 대수적 보형 형식 $V_X, V_Y$, 중심 멱등원 $e_0$ | [`00_bridge/03`단원 2절](../textbook/00_bridge/03_sets_groups_rings_fields.md), [`05_unitary_modular_forms_overview/01`~`02`단원](../textbook/05_unitary_modular_forms_overview/README.md) | [`gross_algebraic_modular_forms.md`](../appendix/03_automorphic_and_theta_theorems/gross_algebraic_modular_forms.md) |
| 공길이 가분성 미적분(명제 3.2), 부치 정역 스미스 표준형, DVR 가군 길이 | [`04_padic_and_adelic_heights/02`단원](../textbook/04_padic_and_adelic_heights/02_modules_colength_and_smith_form.md) | [`smith_normal_form_and_nakayama.md`](../appendix/02_algebra_and_geometry_theorems/smith_normal_form_and_nakayama.md) |
| $\iota$-부치환 $\mathcal{O}_\iota$, 초거리 삼각부등식, 유리수 곱 공식, 아델 높이와 비틀린 격자(정리 3.4) | [`00_bridge/04`단원 3절](../textbook/00_bridge/04_linear_algebra_and_hermitian_spaces.md), [`04_padic_and_adelic_heights/01, 03`단원](../textbook/04_padic_and_adelic_heights/03_adelic_heights_and_twisted_lattices.md) | [`hadamard_and_fischer_inequalities.md`](../appendix/02_algebra_and_geometry_theorems/hadamard_and_fischer_inequalities.md) |

이제 2부의 피날레이자 전체 증명 1차 완주의 정점인 **[제4장: 세 가지 핵심 산술 정리(A·B·C)와 주증명의 완결](./04_core_theorems_and_closure.md)** 로 나아가, 세 핵심 기둥이 맞물리며 거대 주 높이항 $d_T\mathcal{M}$이 상쇄되고 일반화 리만 가설과 리만 가설이 최종 증명되는 장면을 확인하자.
