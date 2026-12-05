# 02. 대수적 정수환, 소수 분해 법칙, 아이디얼 유군과 근판별식

> **상위 목차**: [`textbook/03_algebraic_number_theory/`](./README.md) | **이전 단원**: [`01_quadratic_and_cyclotomic_cm_fields.md`](./01_quadratic_and_cyclotomic_cm_fields.md) | **다음 단원**: [`03_behrend_sets_and_siegel_walfisz.md`](./03_behrend_sets_and_siegel_walfisz.md)

## 단원 개요

보통 정수 $\mathbb{Z}$의 세계에서 $2, 3, 5, 7$은 모두 더 이상 쪼개지지 않는 소수이다. 그러나 수 체계를 확장하면 소수들의 분해 양상이 세 갈래로 나뉜다. 예를 들어 가우스 정수 $\mathbb{Z}[i]$로 올라가면 $5 = (2 + i)(2 - i)$는 두 인수로 분해되지만, $3$은 여전히 기약원으로 남는다.

앞 단원([`01`단원](./01_quadratic_and_cyclotomic_cm_fields.md))에서 구성한 허수 이차체 $K = \mathbb{Q}(\sqrt{-d})$와 원분 CM 체 $E = K(\zeta_{q_1})$에서도 그 안의 '정수'들이 이루는 환 $\mathcal{O}_K, \mathcal{O}_E$를 정의할 수 있다. 본 단원에서는 소수 $p$가 $\mathcal{O}_K$ 안에서 겪는 세 가지 분해 양상이 왜 르장드르 지표 $\chi_K(p) \in \{+1, -1, 0\}$과 정확히 일치하는지 확인한다. 나아가 원소의 유일 소인수분해가 깨질 때 이를 복구하는 **아이디얼(Ideal)과** **아이디얼 유군(Ideal class group)** $\mathrm{Cl}(\mathcal{O}_K)$ 위에서 비둘기집 원리로 주레벨 원소 $\bar{\pi}_M \in \mathcal{O}_K$ ($M = p_0 p_1 = \bar{\pi}_M \pi_M$)를 구성하는 과정, 그리고 수체 격자의 기하학적 밀도를 재는 **근판별식(Root discriminant)** $\mathrm{rd}_E$와 **주기 상수(Period constant)** $\Omega$의 크기 공식을 정리한다.

---

## 1. 대수적 정수환 $\mathcal{O}_K, \mathcal{O}_E$와 소수의 세 가지 분해 법칙

### 1.1 수체 안의 '정수' 찾기: 대수적 정수환 $\mathcal{O}_K$와 아이디얼 소인수분해

유리수체 $\mathbb{Q}$ 안에 정수환 $\mathbb{Z}$가 들어 있듯, 확장된 수체 $F$ 안에서도 분모가 없는 '정수 역할의 원소'들을 추려 낼 수 있다. 복소수 $\alpha \in \mathbb{C}$가 **최고차항 계수가 $1$인(Monic) 정수 계수 다항방정식**
$$
X^n + c_{n-1} X^{n-1} + \cdots + c_1 X + c_0 = 0 \qquad (c_i \in \mathbb{Z})
$$
의 근이 될 때 $\alpha$를 **대수적 정수(Algebraic integer)라** 부르고, 수체 $F$에 속하는 모든 대수적 정수들의 모임을 $F$의 **대수적 정수환(Ring of integers)** $\mathcal{O}_F$라 한다.

왜 최고차항 계수가 반드시 $1$이어야 할까? 유리수 $\frac{1}{2}$은 $2X - 1 = 0$의 근이지만 최고차항 계수가 $2$여서 분모가 남는 반면, $X + c_0 = 0$ ($c_0 \in \mathbb{Z}$)의 유리수 근은 오직 보통 정수 $\mathbb{Z}$뿐이기 때문이다($\mathcal{O}_{\mathbb{Q}} = \mathbb{Z}$). 반면 허수 이차체 $K = \mathbb{Q}(\sqrt{-d})$ ($d \equiv 7 \pmod 8$인 소수)에서는 분모에 $2$가 적혀 있어 언뜻 분수처럼 보이는 원소
$$
\omega_K := \frac{1 + \sqrt{-d}}{2}
$$
가 어엿한 대수적 정수가 된다. 실제로 $2\omega_K - 1 = \sqrt{-d}$의 양변을 제곱해 정리하면
$$
4\omega_K^2 - 4\omega_K + 1 = -d \iff \omega_K^2 - \omega_K + \frac{d + 1}{4} = 0
$$
인데, $d \equiv 7 \pmod 8$이면 $8 \mid (d + 1)$이므로 상수항 $\frac{d + 1}{4}$가 완벽한 정수(심지어 짝수)가 되어 최고차항 계수가 $1$인 정수 계수 이차방정식을 만족하기 때문이다.

일반 원소 $\alpha = a + b\sqrt{-d} \in K$ ($a, b \in \mathbb{Q}$)가 $\mathcal{O}_K$에 속할 조건은 최소다항식 $X^2 - \mathrm{Tr}_{K/\mathbb{Q}}(\alpha)X + N_{K/\mathbb{Q}}(\alpha) = X^2 - 2a X + (a^2 + db^2)$의 계수들이 모두 정수인 것이다. $u := 2a \in \mathbb{Z}$로 놓으면 $4(a^2 + db^2) = u^2 + d(2b)^2 \in 4\mathbb{Z}$로부터 $v := 2b \in \mathbb{Z}$이고 $u^2 + dv^2 \equiv u^2 - v^2 \equiv 0 \pmod 4$, 즉 $u \equiv v \pmod 2$를 얻는다. 따라서 주증명의 $K$와 $E = K(\zeta_{q_1})$($\gcd(q_1, d) = 1$)의 정수환과 가역원 군은 다음과 같이 결정된다([`appendix/02` 원분 다항식·데데킨트 정역 문서](../../appendix/02_algebra_and_geometry_theorems/dedekind_domains_and_class_group_finiteness.md) 정리 A(2)~(3) 참고).

1. **$K$의 대수적 정수환과 가역원 군**:
   $$
   \mathcal{O}_K = \mathbb{Z}[\omega_K] = \big\{m + n\omega_K : m, n \in \mathbb{Z}\big\} = \left\{\frac{u + v\sqrt{-d}}{2} : u, v \in \mathbb{Z},\; u \equiv v \pmod 2\right\}
   $$
   또한 원소 $\alpha \in \mathcal{O}_K$가 가역원($\alpha \in \mathcal{O}_K^\times$)일 필요충분조건은 정수 노름이 $N_{K/\mathbb{Q}}(\alpha) = \frac{u^2 + dv^2}{4} = 1$, 즉 $u^2 + dv^2 = 4$인 것이다. 주증명에서는 $d > 64 > 4$이므로 $v \neq 0$이면 $dv^2 > 64 > 4$여서 불가능하고, 오직 $v = 0, u = \pm 2$만 가능하여 **$\mathcal{O}_K^\times = \{+1, -1\}$뿐이다.**
2. **$E$의 대수적 정수환**: 원분체 $\mathbb{Q}(\zeta_{q_1})$의 정수환은 $\mathbb{Z}[\zeta_{q_1}]$이고, $\gcd(q_1, d) = 1$로 두 수체의 판별식이 서로소이므로 합성체 $E = K(\zeta_{q_1})$의 정수환은 정확히 **$\mathcal{O}_E = \mathcal{O}_K[\zeta_{q_1}]$이다.**

그런데 일반 수체의 정수환 $\mathcal{O}_K$에서는 보통 정수 $\mathbb{Z}$에서 당연하게 누리던 **원소의 유일 소인수분해가 깨질 수 있다.** 바로 주증명 조건 $d \equiv 7 \pmod 8$을 만족하는 작은 소수 $d = 23$을 예로 들어 직접 눈으로 확인해 보자.
- $K = \mathbb{Q}(\sqrt{-23})$에서 $\omega = \frac{1 + \sqrt{-23}}{2} \in \mathcal{O}_K$와 $\bar{\omega} = \frac{1 - \sqrt{-23}}{2} \in \mathcal{O}_K$를 곱하면 $\frac{d + 1}{4} = \frac{24}{4} = 6$이므로 다음 두 가지 인수분해가 동시에 성립한다.
  $$
  6 = 2 \times 3 = \left(\frac{1 + \sqrt{-23}}{2}\right)\left(\frac{1 - \sqrt{-23}}{2}\right)
  $$
- 만약 $2$나 $3$이 $\mathcal{O}_K$ 안에서 가역원이 아닌 두 원소 $\alpha\beta$로 더 쪼개진다면, 양변에 노름을 취했을 때 $N(\alpha)N(\beta) = N(2) = 4$ 또는 $N(3) = 9$이므로 노름이 $2$ 또는 $3$인 원소 $\frac{u + v\sqrt{-23}}{2}$ ($u^2 + 23v^2 = 8$ 또는 $12$)가 있어야 한다. 그러나 $|v| \ge 1$이면 $23v^2 \ge 23 > 12$이고 $v = 0$이면 $u^2 \neq 8, 12$이므로 정수해가 전혀 없다. 즉 $2, 3, \omega, \bar{\omega}$는 모두 더 이상 쪼갤 수 없는 기약원인데도 $6$이 두 가지 서로 다른 방식으로 분해된 것이다.

19세기 에른스트 쿠머(Ernst Kummer)와 리하르트 데데킨트(Richard Dedekind)는 이 위기를 돌파하기 위해 개별 원소 대신 배수들의 묶음인 **아이디얼(Ideal)** ([`00_bridge/03`단원 2.1절](../00_bridge/03_sets_groups_rings_fields.md))로 관점을 넓혔다. 두 원소 $a, b \in \mathcal{O}_K$가 함께 생성하는 아이디얼을 $(a, b) := a\mathcal{O}_K + b\mathcal{O}_K$라 쓰고, 두 아이디얼 $I, J$의 곱 $IJ$를 $x \in I, y \in J$들의 곱 $xy$의 유한 합 전체로 정의하자. 그러면 위 $d = 23$ 예시에서 소 아이디얼 $\mathfrak{p}_2 := (2, \omega)$, $\bar{\mathfrak{p}}_2 := (2, \bar{\omega})$와 $\mathfrak{p}_3 := (3, \omega)$, $\bar{\mathfrak{p}}_3 := (3, \bar{\omega})$에 대하여
$$
(2) = \mathfrak{p}_2 \bar{\mathfrak{p}}_2, \quad (3) = \mathfrak{p}_3 \bar{\mathfrak{p}}_3, \quad (\omega) = \mathfrak{p}_2 \mathfrak{p}_3, \quad (\bar{\omega}) = \bar{\mathfrak{p}}_2 \bar{\mathfrak{p}}_3 \implies (6) = \mathfrak{p}_2 \bar{\mathfrak{p}}_2 \mathfrak{p}_3 \bar{\mathfrak{p}}_3
$$
가 성립하여, **아이디얼의 세계에서는 모든 $0$ 아닌 진 아이디얼이 소 아이디얼(Prime ideal)들의 곱으로 단 한 가지 방식으로만 유일하게 소인수분해된다** ([`appendix/02` 데데킨트 정역 문서](../../appendix/02_algebra_and_geometry_theorems/dedekind_domains_and_class_group_finiteness.md) 정리 B(1)).

### 1.2 유리 소수 $p$의 세 가지 운명과 르장드르 지표 $\chi_K(p)$의 정확한 일치

보통 소수 $p$가 생성하는 주 아이디얼 $p\mathcal{O}_K$는 $\mathcal{O}_K$ 안에서 어떻게 소 아이디얼들로 쪼개질까? $\mathcal{O}_K = \mathbb{Z}[\omega_K] \cong \mathbb{Z}[X]/(f(X))$ ($f(X) := X^2 - X + \frac{d + 1}{4}$)는 단일 원소 $\omega_K$로 생성되므로, 지표 예외 소수 없이 **모든 유리 소수 $p$에** 데데킨트-쿠머 분해 판정법([`appendix/02` 정리 B(2)](../../appendix/02_algebra_and_geometry_theorems/dedekind_domains_and_class_group_finiteness.md))을 그대로 적용할 수 있다. 즉, $f(X)$를 법 $p$로 환원한 이차다항식 $\bar{f}(X) \in \mathbb{F}_p[X]$가 유한체 $\mathbb{F}_p$ 위에서 어떻게 인수분해되는지가 곧 $p\mathcal{O}_K$의 소 아이디얼 분해를 결정한다.

**정리 2.1 (허수 이차체 $K = \mathbb{Q}(\sqrt{-d})$에서의 소수 분해 법칙)**
$d \equiv 7 \pmod 8$인 소수와 허수 이차체 $K = \mathbb{Q}(\sqrt{-d})$, 그리고 이차 지표 $\chi_K(n) = \left(\frac{n}{d}\right)$에 대하여 임의의 유리 소수 $p$는 정확히 다음 세 경우 중 하나를 따른다(그림 2.1(a)).

1. **완전분해(Split, $\chi_K(p) = +1$)**: $p\mathcal{O}_K = \mathfrak{p}\bar{\mathfrak{p}}$로 **서로 다른 두 소 아이디얼** $\mathfrak{p} \neq \bar{\mathfrak{p}}$의 곱으로 쪼개지며, 각각의 잉여체 크기는 $|\mathcal{O}_K/\mathfrak{p}| = |\mathcal{O}_K/\bar{\mathfrak{p}}| = p$이다.
2. **비활성 또는 관성(Inert, $\chi_K(p) = -1$)**: $p\mathcal{O}_K = \mathfrak{p}$가 더 이상 쪼개지지 않고 **그 자체로 소 아이디얼을** 유지하며, 잉여체는 원소 개수가 $q_p = p^2$개인 이차 유한체 $\mathcal{O}_K / p\mathcal{O}_K \cong \mathbb{F}_{p^2}$가 된다.
3. **분기(Ramified, $\chi_K(p) = 0 \iff p = d$)**: $d\mathcal{O}_K = \mathfrak{d}^2$ ($\mathfrak{d} = \sqrt{-d}\mathcal{O}_K = \bar{\mathfrak{d}}$)으로 **단일 소 아이디얼의 제곱으로** 합쳐지며, 잉여체 크기는 $|\mathcal{O}_K/\mathfrak{d}| = d$이다.

**증명.**
먼저 $p = 2$인 경우를 확인하자. $d \equiv 7 \pmod 8$이므로 [`00_bridge/02`단원 정리 2.7(3)](../00_bridge/02_modular_arithmetic_and_primes.md)에 의해 $\chi_K(2) = \left(\frac{2}{d}\right) = +1$이다. 한편 $8 \mid (d + 1)$이므로 상수항 $\frac{d + 1}{4}$는 짝수($\equiv 0 \pmod 2$)여서 법 $2$ 환원 다항식은
$$
\bar{f}(X) \equiv X^2 - X = X(X - 1) \pmod 2
$$
로 서로 다른 두 일차식으로 쪼개진다. 따라서 데데킨트-쿠머 정리에 의해 $2\mathcal{O}_K = (2, \omega_K)(2, \omega_K - 1) = (2, \omega_K)(2, -\bar{\omega}_K) = \mathfrak{p}_2 \bar{\mathfrak{p}}_2$ ($\mathfrak{p}_2 \neq \bar{\mathfrak{p}}_2$: 만약 같다면 $\omega_K - \bar{\omega}_K = \sqrt{-d} \in \mathfrak{p}_2 \implies d \in \mathfrak{p}_2 \cap \mathbb{Z} = 2\mathbb{Z}$로 모순)로 완전분해된다.

이제 $p$가 홀수 소수인 경우를 보자. $2$가 법 $p$에서 가역이므로 완전제곱식 변형 $4f(X) = (2X - 1)^2 + d$를 쓸 수 있다.
- 만약 $p = d$ ($\chi_K(d) = 0$)이면 $4\bar{f}(X) \equiv (2X - 1)^2 \pmod d$로 중근을 가지므로, $d\mathcal{O}_K = (d, 2\omega_K - 1)^2 = (d, \sqrt{-d})^2 = (\sqrt{-d})^2$ ($d = -(\sqrt{-d})^2 \in (\sqrt{-d})\mathcal{O}_K$)으로 분기한다.
- 만약 $p \neq d$인 홀수 소수라면, 방정식 $(2X - 1)^2 \equiv -d \pmod p$가 $\mathbb{F}_p$에서 서로 다른 두 근을 가질 조건은 $\left(\frac{-d}{p}\right) = +1$이고 근이 없을(기약일) 조건은 $\left(\frac{-d}{p}\right) = -1$이다. 여기서 $d \equiv 7 \equiv 3 \pmod 4$이므로 $\frac{d - 1}{2}$이 홀수여서 $1 + \frac{d - 1}{2}$은 짝수이다. 따라서 가우스의 이차상호법칙([`00_bridge/02`단원 정리 2.7](../00_bridge/02_modular_arithmetic_and_primes.md))을 적용하면
  $$
  \left(\frac{-d}{p}\right) = \left(\frac{-1}{p}\right)\left(\frac{d}{p}\right) = (-1)^{\frac{p-1}{2}} \cdot (-1)^{\frac{p-1}{2}\frac{d-1}{2}}\left(\frac{p}{d}\right) = (-1)^{\frac{p-1}{2}\left(1 + \frac{d-1}{2}\right)}\left(\frac{p}{d}\right) = \left(\frac{p}{d}\right) = \chi_K(p)
  $$
  가 모든 홀수 소수 $p \neq d$에서 정확히 성립한다. 데데킨트-쿠머 정리를 대입하면 $\chi_K(p) = +1$일 때 서로 다른 두 소 아이디얼 $\mathfrak{p}\bar{\mathfrak{p}}$로 완전분해되고, $\chi_K(p) = -1$일 때 $\bar{f}(X)$가 기약이므로 $p\mathcal{O}_K$ 자체가 소 아이디얼로 남으며 $\mathcal{O}_K/p\mathcal{O}_K \cong \mathbb{F}_p[X]/(\bar{f}(X)) \cong \mathbb{F}_{p^2}$를 얻는다. $\square$

> **주증명 제2·4·5장 핵심 연결**:
> 정리 2.1은 해석적 정수론(제2장)과 산술 기하학(제4~5장)을 하나로 묶는 번역기이다.
> - **왜 완전분해 소수($\chi_K(p) = +1$)에서는 가분성 이득이 없는가?**: $p\mathcal{O}_K = \mathfrak{p}\bar{\mathfrak{p}}$로 갈라지면 국소 완비화 $K \otimes_{\mathbb{Q}} \mathbb{Q}_p \cong \mathbb{Q}_p \times \mathbb{Q}_p$에서 CM 타원곡선이 보통 감소를 겪어 형식군 높이가 $1$이 되고 추가 미분 가분성이 생기지 않는다. 그래서 제4.2절은 비분해 소수 집합 $\mathcal{S}_{\mathrm{ns}} := \{\ell \le x_1 : \chi_K(\ell) \neq 1\}$ 위에서만 국소 이득 $\gamma_\ell$을 모으며, 제2.1절의 가중치 $1 - \chi_K(p)$도 정확히 $\chi_K(p) = +1$일 때 $0$이 되어 같은 소수들을 지워 버린다.
> - **왜 비활성 소수($\chi_K(p) = -1$)에서는 $q_p = p^2$제곱 합동이 나타나는가?**: 비활성 소수에서는 $\pi_p = p$로 생성되는 소 아이디얼의 잉여체가 원소 $q_p = p^2$개인 $\mathbb{F}_{p^2}$이므로, 제5장 명제 5.1(1)의 타원곡선 프로베니우스 합동 $\theta(\pi_p z) \equiv \theta(z)^{q_p} \pmod{\pi_p}$이 차수 $p^2$인 초특이(Supersingular) 형식군 합동을 만들어 거대한 테일러 미분 가분성 이득을 쏟아낸다.

### 1.3 페르마의 두 제곱수 합 정리와 레벨 소수 원소 $\pi_N \in \mathcal{O}_E$ 구성

주증명 제3.2절 정리 3.1 증명(3)의 후반부에서는 합동 조건 $N \equiv 1 \pmod{q_2^2}$을 만족하는 레벨 소수 $N$을 택한 뒤, 아이디얼이 아니라 **$\mathcal{O}_E$의 단일 원소 $\pi_N \in \mathcal{O}_E$로서 $\pi_N \bar{\pi}_N = N$을 만족하는 원소를** 구성한다. 수체 $E$의 유수를 계산하지 않고도 직접 단일 원소 분해를 얻는 방법을 확인하자.

**정리 2.2 (페르마의 두 제곱수 합 정리와 $\pi_N \in \mathcal{O}_E$ 분해)** *(P. de Fermat / L. Euler, 1754 — 상세 증명은 [`appendix/02` 이차상호법칙·두 제곱수 합 문서](../../appendix/02_algebra_and_geometry_theorems/quadratic_reciprocity_and_two_squares.md) 정리 B 참고)*
홀수 소수 $N$이 $N \equiv 1 \pmod 4$를 만족하면 $N = a_0^2 + b_0^2$를 만족하는 두 정수 $a_0, b_0 \in \mathbb{Z}$가 존재한다. 특히 주증명의 원분 CM 체 $E = K(\zeta_{q_1})$ ($4 \mid 5040 \mid q_1$)에서는 $4$차 단위근 $\sqrt{-1} := \zeta_{q_1}^{q_1/4} \in \mathcal{O}_E$가 존재하므로, 원소
$$
\pi_N := a_0 + b_0\sqrt{-1} \in \mathcal{O}_E
$$
는 CM 켤레 $\bar{\pi}_N = a_0 - b_0\sqrt{-1}$와 함께 정확한 원소 등식 **$\pi_N \bar{\pi}_N = N$을** 만족한다.

**검산.**
주증명에서 $16 \mid 18480 \mid q_0$이므로 $4 \mid q_0 \mid q_2^2$이고, 따라서 $N \equiv 1 \pmod{q_2^2}$이면 자동으로 $N \equiv 1 \pmod 4$가 성립해 $N = a_0^2 + b_0^2$로 쓸 수 있다. 또한 $4 \mid q_1$이므로 $\zeta_{q_1}^{q_1/4} = e^{2\pi i / 4} = i = \sqrt{-1}$은 $\mathbb{Z}[\zeta_{q_1}] \subset \mathcal{O}_E$의 원소이다. [`01`단원 2.2절](./01_quadratic_and_cyclotomic_cm_fields.md)에서 정의한 $E$의 내재적 CM 대합 $c$는 $\zeta_{q_1} \mapsto \zeta_{q_1}^{-1}$로 작용하므로 $c(\sqrt{-1}) = \zeta_{q_1}^{-q_1/4} = -\sqrt{-1}$이다. 그러므로 $\pi_N = a_0 + b_0\sqrt{-1} \in \mathcal{O}_E$에 대하여 $\bar{\pi}_N := c(\pi_N) = a_0 - b_0\sqrt{-1}$이고, 곱하면 $\pi_N \bar{\pi}_N = a_0^2 - (-1)b_0^2 = a_0^2 + b_0^2 = N$이 정확히 성립한다. $\square$

---

## 2. 아이디얼 유군($\mathrm{Cl}(\mathcal{O}_K)$), 상이 아이디얼, 근판별식($\mathrm{rd}_E$)과 주기 $\Omega$

### 2.1 아이디얼 유군 $\mathrm{Cl}(\mathcal{O}_K)$와 주레벨 $M = p_0 p_1 = \bar{\pi}_M \pi_M$ 비둘기집 구성

레벨 소수 $N$은 $\mathcal{O}_E$ 안의 $\sqrt{-1}$ 덕분에 단일 원소 $\pi_N \in \mathcal{O}_E$로 분해되었지만, 주레벨(Principal level) $M$에서는 원소 $\bar{\pi}_M$이 큰 체 $\mathcal{O}_E$가 아니라 **아래쪽 허수 이차체 정수환 $\mathcal{O}_K$ 안에** 들어 있어야 한다($\bar{\pi}_M \in \mathcal{O}_K$).

왜 소수 하나짜리 $p_0 \equiv 1 \pmod{q_2^2}$만으로는 $p_0 = \bar{\pi}\pi$ ($\bar{\pi} \in \mathcal{O}_K$)를 장담할 수 없을까? 가우스-헤그너-스타크의 고전 정리에 따르면 $d \equiv 7 \pmod 8$인 소수 중 모든 아이디얼이 주 아이디얼인 경우($h_K = 1$)는 $d = 7$ 단 하나뿐이며, 주증명처럼 **$d > 64$인 모든 허용 소수에서는 예외 없이 유일 소인수분해가 깨져 있다** ($h_K > 1$). 따라서 하나의 분해 소수 $(p_0) = I_0 J_0$를 뽑았을 때 소 아이디얼 $I_0$ 자체는 한 원소의 배수가 아닐 가능성이 매우 높다.

이 장애물을 정면으로 우회하는 도구가 **아이디얼 유군(Ideal class group)과 비둘기집 원리의 결합이다.** 수체 $K$에서 $0$ 아닌 분수 아이디얼들($c^{-1} I$ 꼴, $c \in \mathcal{O}_K \setminus \{0\}, I \subseteq \mathcal{O}_K$)은 아이디얼 곱셈 아래 아벨군 $\mathcal{I}_K$를 이루고(항등원은 $\mathcal{O}_K = (1)$, 소 아이디얼 $\mathfrak{p}$의 역원은 $\mathfrak{p}^{-1}$), 그 안에서 단일 원소로 생성되는 주 분수 아이디얼들의 부분군 $\mathcal{P}_K := \{x\mathcal{O}_K : x \in K^\times\}$로 나눈 몫군([`00_bridge/03`단원 1.2절](../00_bridge/03_sets_groups_rings_fields.md))을
$$
\mathrm{Cl}(\mathcal{O}_K) := \mathcal{I}_K / \mathcal{P}_K, \qquad h_K := \big|\mathrm{Cl}(\mathcal{O}_K)\big|
$$
라 정의한다. 아이디얼 $I$가 속한 동치류(방)를 $[I] \in \mathrm{Cl}(\mathcal{O}_K)$라 쓰면, **$I$가 단일 원소로 생성되는 주 아이디얼일 필요충분조건은 유군 안에서 항등원 $[I] = [1]$이 되는 것이다.** 헤르만 민코프스키는 1896년 볼록체 격자점 정리를 통해 모든 수체에서 유수 $h_K < \infty$가 항상 유한한 자연수임을 증명하였다.

**정리 2.3 (아이디얼 유군의 유한성과 비둘기집 주레벨 구성)** *(H. Minkowski, 1896 — 유한성 증명은 [`appendix/02` 데데킨트·민코프스키 문서](../../appendix/02_algebra_and_geometry_theorems/dedekind_domains_and_class_group_finiteness.md) 정리 C 참고)*
허수 이차체 $K = \mathbb{Q}(\sqrt{-d})$ ($d \equiv 7 \pmod 8$, $d > 64$인 소수)의 아이디얼 유군 $\mathrm{Cl}(\mathcal{O}_K)$는 유한 아벨군($h_K = |\mathrm{Cl}(\mathcal{O}_K)| < \infty$)이다. 만약 구간 $[b^{10}, b^{11}]$ 안에 $p_i \equiv 1 \pmod d$를 만족하는 **$h_K + 1$개의 서로 다른 소수** $p_0, p_1, \dots, p_{h_K}$가 주어지면, 서로 다른 두 번호 $i \neq j$와 단일 원소 $\bar{\pi}_M \in \mathcal{O}_K$ ($\pi_M := \overline{\bar{\pi}_M}$)가 존재하여
$$
\bar{\pi}_M \pi_M = p_i p_j =: M \in [b^{20}, b^{22}]
$$
를 정확히 만족한다.

**증명.**
단계별로 유군 연산을 추적하자(그림 2.1(b)).
1. **각 소수의 완전분해와 켤레 역원 관계**: 각 $m \in \{0, 1, \dots, h_K\}$에 대하여 $p_m \equiv 1 \pmod d$이므로 $\chi_K(p_m) = \left(\frac{p_m}{d}\right) = \left(\frac{1}{d}\right) = +1$이다. 정리 2.1(1)에 의해 주 아이디얼 $(p_m) = p_m \mathcal{O}_K$는 서로 다른 두 소 아이디얼의 곱
   $$
   (p_m) = I_m J_m \qquad \big(J_m := \bar{I}_m\big)
   $$
   으로 분해된다. 좌변 $(p_m)$이 단일 원소 $p_m$으로 생성된 주 아이디얼이므로 유군 안에서 $[I_m][J_m] = [I_m J_m] = [(p_m)] = [1]$이며, 따라서 **켤레 아이디얼의 유군 류는 원래 류의 정확한 곱셈 역원 $[J_m] = [I_m]^{-1}$이다.**
2. **비둘기집 충돌과 주 아이디얼 탄생**: $h_K + 1$개의 유군 원소 $[I_0], [I_1], \dots, [I_{h_K}]$가 원소 개수 $h_K$개인 유한군 $\mathrm{Cl}(\mathcal{O}_K)$에 들어가므로, 비둘기집 원리([`00_bridge/03`단원 3.1절](../00_bridge/03_sets_groups_rings_fields.md))에 의해 $[I_i] = [I_j]$를 만족하는 서로 다른 두 번호 $i \neq j$ ($p_i \neq p_j$)가 반드시 존재한다. 이제 $I_i$에 $j$번째 켤레 아이디얼 $J_j$를 곱해 유군 류를 계산하면
   $$
   [I_i J_j] = [I_i][J_j] = [I_j][I_j]^{-1} = [1]
   $$
   이 된다. 항등원 방 $[1]$에 들어왔으므로 정수 아이디얼 $I_i J_j \subseteq \mathcal{O}_K$는 **단일 원소 $\bar{\pi}_M \in \mathcal{O}_K$로 생성되는 주 아이디얼** $I_i J_j = (\bar{\pi}_M)$이다.
3. **가역원 부호 고정과 정확한 원소 등식**: 양변에 복소 켤레를 취하면 $\bar{I}_i \bar{J}_j = J_i I_j = (\pi_M)$ ($\pi_M := \overline{\bar{\pi}_M} \in \mathcal{O}_K$)이다. 두 주 아이디얼을 곱하면
   $$
   (\bar{\pi}_M \pi_M) = (I_i J_j)(J_i I_j) = (I_i J_i)(I_j J_j) = (p_i)(p_j) = (p_i p_j)
   $$
   이다. 두 원소가 같은 주 아이디얼을 생성하므로 어떤 가역원 $u \in \mathcal{O}_K^\times$에 대하여 $\bar{\pi}_M \pi_M = u \cdot p_i p_j$이다. 그런데 1.1절에서 $d > 64 \implies \mathcal{O}_K^\times = \{+1, -1\}$임을 보였고, 좌변 $\bar{\pi}_M \pi_M = |\bar{\pi}_M|^2 > 0$과 우변의 소수 곱 $p_i p_j > 0$이 모두 양의 실수이므로 부호는 $u = +1$이어야 한다. 따라서 $\bar{\pi}_M \pi_M = p_i p_j =: M \in [b^{20}, b^{22}]$가 성립한다. $\square$

![정수환 격자의 소수 분해 기하학과 아이디얼 유군 비둘기집 구성](../../img/03_algebraic_number_theory/02_prime_splitting_and_class_group.png)

> **그림 2.1**: (a) $K = \mathbb{Q}(\sqrt{-7})$의 정수환 격자 $\mathcal{O}_K = \mathbb{Z}\left[\frac{1+\sqrt{-7}}{2}\right]$에서 유리 소수의 세 가지 운명. 노름 원 $|z|^2 = 2$($\chi_K(2)=+1$)는 격자점 $\omega, \bar{\omega}$를 지나며 완전분해되고, $|z|^2 = 3$($\chi_K(3)=-1$) 위에는 격자점이 없어 비활성 소수로 남으며, $|z|^2 = 7$($\chi_K(7)=0$)은 순허수 격자점 $\pm\sqrt{-7}$에서 켤레 쌍이 합쳐져 분기한다. (b) 유한군 $\mathrm{Cl}(\mathcal{O}_K)$ ($h_K$개 방)에 $h_K + 1$개의 분해 소수를 넣으면 같은 방에 들어간 $I_i$와 켤레 역원 $J_j = \bar{I}_j$의 곱 $I_i J_j$가 주 아이디얼 $(\bar{\pi}_M)$이 되어 $M = p_i p_j = \bar{\pi}_M \pi_M$을 완성한다.

### 2.2 판별식 $|d_E|$, 근판별식 $\mathrm{rd}_E$, 상이 아이디얼 생성원 $\delta_E$와 주기 $\Omega$

이제 주증명 제3.1절(2)와 제5.1절을 잇는 기하학적 척도인 **판별식(Discriminant)**, **근판별식(Root discriminant)** $\mathrm{rd}_E$, 그리고 **상이 아이디얼(Different ideal)을** 살펴보자.

차수 $[F : \mathbb{Q}] = N$인 수체 $F$의 정수환 $\mathcal{O}_F$가 $\mathbb{Z}$-기저 $\{\alpha_1, \dots, \alpha_N\}$을 가질 때, $N$개의 복소 매장 $\iota_1, \dots, \iota_N : F \hookrightarrow \mathbb{C}$로 만든 $N \times N$ 행렬 $A = \big(\iota_r(\alpha_s)\big)$의 행렬식 제곱 $d_F := (\det A)^2 \in \mathbb{Z} \setminus \{0\}$을 수체 $F$의 **절대 판별식(Absolute discriminant)이라** 부른다([`00_bridge/04`단원](../00_bridge/04_linear_algebra_and_hermitian_spaces.md)의 평행육면체 부피 해석처럼, $\sqrt{|d_F|}$는 수체 격자의 $N$차원 기본 영역 부피에 비례한다). 예를 들어 $K = \mathbb{Q}(\sqrt{-d})$ ($d \equiv 7 \pmod 8$)의 기저 $\{1, \omega_K\}$에 대해서는
$$
d_K = \det\begin{pmatrix} 1 & \frac{1 + i\sqrt{d}}{2} \\ 1 & \frac{1 - i\sqrt{d}}{2} \end{pmatrix}^2 = (-i\sqrt{d})^2 = -d, \qquad |d_K| = d
$$
이다. 차원 $N = [E : \mathbb{Q}] = 2f$가 커지면 $2f$차원 부피 제곱인 $|d_E|$는 지수적으로 거대해지므로, 차원당 평균 한 변의 길이를 재기 위해 $[E : \mathbb{Q}]$제곱근을 취한 값을 $E$의 **근판별식(Root discriminant)이라** 정의한다.

$$
\mathrm{rd}_E := |d_E|^{\frac{1}{[E:\mathbb{Q}]}} = |d_E|^{\frac{1}{2f}}
$$

판별식 $|d_E|$를 실제로 계산하는 가장 강력한 도구는 대각합 쌍대 격자의 역아이디얼로 정의되는 **상대 상이 아이디얼(Relative different ideal)** $\mathfrak{D}_{E/K}$이다([`appendix/02` 데데킨트·민코프스키 문서](../../appendix/02_algebra_and_geometry_theorems/dedekind_domains_and_class_group_finiteness.md) 정리 D). $\mathcal{O}_E = \mathcal{O}_K[\zeta_{q_1}]$이고 $\zeta_{q_1}$의 $K$ 위 최소다항식이 $\Phi_{q_1}(X)$이므로, 오일러 상이 공식에 의해 **$\mathfrak{D}_{E/K}$는 정확히 원분 다항식의 미분값 $\Phi'_{q_1}(\zeta_{q_1})$ 하나로 생성되는 주 아이디얼이며** ($\mathfrak{D}_{E/K} = \Phi'_{q_1}(\zeta_{q_1})\mathcal{O}_E$), 마찬가지로 $\mathfrak{D}_{K/\mathbb{Q}} = (2\omega_K - 1)\mathcal{O}_K = \sqrt{-d}\mathcal{O}_K$이다.

이 미분 공식을 [`01`단원 정리 1.2](./01_quadratic_and_cyclotomic_cm_fields.md)의 치환 항등식 $\Phi_{q_1}(X) = \Phi_{q_0}(X^{T(s)})$와 결합하면, 왜 주증명 표 3.1의 $\mathrm{rd}_E \in [x^{10}, x^{12}]$, 정리 3.1(3)의 $1 \le \mathrm{rd}_E \le q_1 d$, 제5.1절의 순허수 생성원 $\delta_E$, 그리고 $C_0(P)$ 속의 합 $\sum_{w \in \mu_{q_0}^*} |\log|\Phi'_{q_0}(w)||$가 동시에 성립하는지 한눈에 드러난다.

**정리 2.4 (원분 CM 체 $E$의 근판별식, 순허수 상이 생성원 $\delta_E$, 주기 상수 $\Omega$)**
고정 매개변수 $P = (q_0, d)$와 원분 CM 체 $E = K(\zeta_{q_1})$ ($q_1 = q_0 T(s)$, $f = \varphi(q_1) = \varphi(q_0)T(s)$)에 대하여 다음이 성립한다.

1. **근판별식 공식과 초등 부등식**:
   $$
   \mathrm{rd}_E = \sqrt{d} \left(\prod_{w \in \mu_{q_1}^*} \big|\Phi'_{q_1}(w)\big|\right)^{\frac{1}{f}} = T(s)\sqrt{d}\left(\prod_{w_0 \in \mu_{q_0}^*} \big|\Phi'_{q_0}(w_0)\big|\right)^{\frac{1}{\varphi(q_0)}}, \qquad 1 \le \mathrm{rd}_E \le q_1 d.
   $$
2. **순허수 상이 생성원 $\delta_E$와 자리별 균등성 (제5.1절 연결)**: 단위근 위상을 조정한 순허수 대수적 정수
   $$
   \delta_E := i\sqrt{-d}\,\zeta_{q_1}^{-\frac{f - 2}{2}} \Phi'_{q_1}(\zeta_{q_1}) \in \mathcal{O}_E \qquad \big(\overline{\delta_E} = -\delta_E\big)
   $$
   는 기하평균 등식 $\prod_{\tau \in \Phi} |\tau(\delta_E)|^{2/f} = \mathrm{rd}_E^2$을 만족하며, 모든 무한 자리 $\tau \in \Phi$에서 탑 높이 $s$와 무관한 균등 편차 상계
   $$
   \big|\log|\tau(\delta_E)| - \log\mathrm{rd}_E\big| \le 2\sum_{w_0 \in \mu_{q_0}^*} \big|\log|\Phi'_{q_0}(w_0)|\big| \le 2 C_0(P)
   $$
   를 만족한다. 특히 제3.1절의 허용 데이터 척도($2^s = m^{22} \in [x^{11}, 2^{22}x^{11}]$, $10^{12} C_0(P) \le \log\log b$) 아래에서 충분히 큰 $x$에 대하여 $\mathrm{rd}_E \in [x^{10}, x^{12}]$ 및 $|\tau(\delta_E)| \in [x^{10}, x^{12}]$ ($\forall \tau \in \Phi$)이다.
3. **주기 상수 $\Omega$의 크기 범위**: $\Omega := \exp\left(\gamma - \mathrm{Re}\frac{L'}{L}(1, \chi_K)\right)\frac{2\pi}{\mathrm{rd}_E}$는 허용 데이터 척도 아래에서 $\Omega \in [x^{-13}, 1]$을 만족한다.

**증명.**
1. [`appendix/02` 정리 A(3)·정리 D](../../appendix/02_algebra_and_geometry_theorems/dedekind_domains_and_class_group_finiteness.md)에 의해 $|d_E| = d^f |d_{\mathbb{Q}(\zeta_{q_1})}|^2$이고 $|d_{\mathbb{Q}(\zeta_{q_1})}| = |N_{\mathbb{Q}(\zeta_{q_1})/\mathbb{Q}}(\Phi'_{q_1}(\zeta_{q_1}))| = \prod_{w \in \mu_{q_1}^*} |\Phi'_{q_1}(w)|$이므로, $(2f)$제곱근을 취하면 첫 번째 등식을 얻는다. 이제 [`01`단원 정리 1.2](./01_quadratic_and_cyclotomic_cm_fields.md)의 $\Phi_{q_1}(X) = \Phi_{q_0}(X^{T(s)})$를 연쇄법칙으로 미분하자.
   $$
   \Phi'_{q_1}(X) = T(s) X^{T(s) - 1} \Phi'_{q_0}\big(X^{T(s)}\big)
   $$
   임의의 $w \in \mu_{q_1}^*$는 $|w| = 1$이고, 사상 $w \mapsto w^{T(s)}$는 $\mu_{q_1}^*$에서 $\mu_{q_0}^*$로 가는 정확히 $T(s)$ 대 $1$ 전사 사상이므로
   $$
   \big|\Phi'_{q_1}(w)\big| = T(s)\big|\Phi'_{q_0}\big(w^{T(s)}\big)\big|, \qquad \left(\prod_{w \in \mu_{q_1}^*}\big|\Phi'_{q_1}(w)\big|\right)^{\frac{1}{\varphi(q_0)T(s)}} = T(s)\left(\prod_{w_0 \in \mu_{q_0}^*}\big|\Phi'_{q_0}(w_0)\big|\right)^{\frac{1}{\varphi(q_0)}}
   $$
   가 성립한다(그림 2.2(a)).
   또한 $|d_E| \ge 1$인 정수이므로 $\mathrm{rd}_E \ge 1$이다. 위쪽 상계를 얻기 위해 $X^{q_1} - 1 = \Phi_{q_1}(X)Q(X)$ ($Q(X) \in \mathbb{Z}[X]$)의 양변을 미분해 $X = \zeta_{q_1}$을 대입하면 $q_1 \zeta_{q_1}^{q_1 - 1} = \Phi'_{q_1}(\zeta_{q_1})Q(\zeta_{q_1})$이다. $Q(\zeta_{q_1}) \in \mathbb{Z}[\zeta_{q_1}] \setminus \{0\}$는 $0$ 아닌 대수적 정수이므로 노름 절댓값이 $|N_{\mathbb{Q}(\zeta_{q_1})/\mathbb{Q}}(Q(\zeta_{q_1}))| \ge 1$이고, 따라서 $|d_{\mathbb{Q}(\zeta_{q_1})}| \le q_1^f \implies |d_{\mathbb{Q}(\zeta_{q_1})}|^{1/f} \le q_1$이 되어 $\mathrm{rd}_E \le \sqrt{d}\,q_1 \le q_1 d$가 즉시 증명된다.
2. $16 \mid q_1$이므로 $8 = \varphi(16) \mid f$여서 $\frac{f - 2}{2}$는 정수이고, $4 \mid q_1$이므로 $i = \zeta_{q_1}^{q_1/4} \in \mathcal{O}_E$와 $\sqrt{-d} = 2\omega_K - 1 \in \mathcal{O}_K \subset \mathcal{O}_E$에 의해 $\delta_E \in \mathcal{O}_E$이다. $q_1 > 2$일 때 원분 다항식의 자기역수 대칭식 $\Phi_{q_1}(X) = X^f \Phi_{q_1}(X^{-1})$을 미분해 $X = \zeta_{q_1}$ ($\Phi_{q_1}(\zeta_{q_1}^{-1}) = 0$)을 대입하면 $\Phi'_{q_1}(\zeta_{q_1}) = -\zeta_{q_1}^{f-2}\overline{\Phi'_{q_1}(\zeta_{q_1})}$이다. 양변에 $\zeta_{q_1}^{-(f-2)/2}$을 곱하면 $\eta := \zeta_{q_1}^{-(f-2)/2}\Phi'_{q_1}(\zeta_{q_1})$가 $\bar{\eta} = -\eta$를 만족하고, CM 대합 아래에서 $\overline{i\sqrt{-d}} = (-i)(-\sqrt{-d}) = +i\sqrt{-d}$이므로 $\overline{\delta_E} = (i\sqrt{-d})(-\eta) = -\delta_E$ (순허수)가 확인된다.
   각 자리 $\tau \in \Phi$에서 $|i\zeta_{q_1}^{-(f-2)/2}| = 1$이므로 $|\tau(\delta_E)| = \sqrt{d}\,|\Phi'_{q_1}(\tau(\zeta_{q_1}))| = T(s)\sqrt{d}\,|\Phi'_{q_0}(w_\tau)|$ ($w_\tau := \tau(\zeta_{q_1})^{T(s)} \in \mu_{q_0}^*$)이다. (1)과 결합하면 $\prod_{\tau \in \Phi}|\tau(\delta_E)|^{2/f} = \mathrm{rd}_E^2$이고, 로그 차이는
   $$
   \log|\tau(\delta_E)| - \log\mathrm{rd}_E = \log\big|\Phi'_{q_0}(w_\tau)\big| - \frac{1}{\varphi(q_0)}\sum_{w_0 \in \mu_{q_0}^*}\log\big|\Phi'_{q_0}(w_0)\big|
   $$
   이어서 삼각부등식으로 $2\sum_{w_0 \in \mu_{q_0}^*}|\log|\Phi'_{q_0}(w_0)|| \le 2C_0(P)$ 이하로 눌린다(그림 2.2(b)). 마지막으로 $2^s = m^{22} \in [x^{11}, 2^{22}x^{11}]$이고 $T(s) = 3 l_0(s) 2^s \in [81s \cdot x^{11}, 243s \cdot 2^{22}x^{11}]$ ($1 \le s \le 32\log x$), 그리고 척도 부등식 $10^{12}C_0(P) \le \log\log b$와 $(\log b)^{100} \le x$로부터 $C_0(P) < \frac{1}{10}\log x$이므로, $|\tau(\delta_E)|$와 $\mathrm{rd}_E$는 둘 다 $[x^{10}, x^{12}]$ 안에 여유롭게 들어간다.
3. 정의에 의해 $\big|\gamma - \mathrm{Re}\frac{L'}{L}(1, \chi_K)\big| \le C_0(P) < \frac{1}{10}\log x$이므로 지수 인자는 $[x^{-1/10}, x^{1/10}]$ 사이에 있고, $\frac{2\pi}{\mathrm{rd}_E} \in [2\pi x^{-12}, 2\pi x^{-10}]$과 곱하면 충분히 큰 $x$에서 $\Omega \in [x^{-13}, 1]$을 얻는다. $\square$

![상이 아이디얼 미분의 현 길이 기하학과 무한 자리 균등 분포](../../img/03_algebraic_number_theory/02_different_and_root_discriminant.png)

> **그림 2.2**: (a) 원분 다항식의 미분 절댓값 $|\Phi'_n(\zeta_n)| = \prod_{w \in \mu_n^* \setminus \{\zeta_n\}} |\zeta_n - w|$는 단위원 위에서 한 원시 단위근으로부터 나머지 원시 단위근들까지 그은 현들의 길이 곱이다. 치환식 $\Phi_{q_1}(X) = \Phi_{q_0}(X^{T(s)})$ 덕분에 탑 인자 $T(s)$가 밖으로 깔끔하게 분리된다. (b) $q_0 = 120$, $T = 36$ ($f = 1152$) 수치 시뮬레이션. $T(s)$가 아무리 커져도 $\log|\tau(\delta_E)|$와 $\log\mathrm{rd}_E$의 편차는 고정된 $q_0$에만 의존하는 좁은 띠 $\pm C_0(P)$ 안에 갇힌다.

---

## 3. 이 단원을 마치면 바로 읽을 수 있는 주증명(`main_proof/`) 대목

1. **[제3장 3.1절(1)~(2) 및 표 3.1의 $C_0(P), \mathrm{rd}_E, \Omega$ 범위](../../main_proof/03_admissible_data_and_lattice_heights.md)**:
   - 왜 $C_0(P)$ 정의식에 $\left|\gamma - \mathrm{Re}\frac{L'}{L}(1, \chi_K)\right|$와 $\sum_{w \in \mu_{q_0}^*}|\log|\Phi'_{q_0}(w)||$가 들어 있는지, 그리고 표 3.1에서 왜 $\mathrm{rd}_E \in [x^{10}, x^{12}]$, $\Omega \in [x^{-13}, 1]$이 되는지 정리 2.4로 완벽히 이해할 수 있다.
2. **[제3장 3.2절 정리 3.1 증명(3)의 $\bar{\pi}_M \in \mathcal{O}_K$ 및 $\pi_N \in \mathcal{O}_E$ 구성](../../main_proof/03_admissible_data_and_lattice_heights.md)**:
   - 정리 2.3(유군 비둘기집 원리로 $M = p_0 p_1 = \bar{\pi}_M \pi_M$ 도출)과 정리 2.2(페르마 두 제곱수 합 정리와 $4 \mid q_1$로 $N = \pi_N \bar{\pi}_N$ 도출)의 대수적 단계가 모두 해결되었다.
3. **제5장 5.1절 도입부의 순허수 상이 생성원 $\delta_E$와 차울라-셀베르그 주기 정규화**:
   - 제5장 첫 문단에 등장하는 $\prod_{\tau \in \Phi}|\tau(\delta_E)|^{2/f} = \mathrm{rd}_E^2$와 $|\tau(\delta_E)| \in [x^{10}, x^{12}]$가 정리 2.4(2) 그대로이며, [`02_analytic_number_theory/01`단원 1.2절](../02_analytic_number_theory/01_zeta_and_dirichlet_l_functions.md)의 $c_1 = -1 - \left(\gamma - \mathrm{Re}\frac{L'}{L}(1, \chi_K)\right)$과 주기 $\Omega$가 어떻게 연결되는지 미리 조망할 수 있다.

다음 단원인 [`03_behrend_sets_and_siegel_walfisz.md`](./03_behrend_sets_and_siegel_walfisz.md)에서는 본 파트의 대단원으로서, 구면 베렌트 희소 집합 $\Phi_b$와 짧은 구간의 지겔-발피시 정리를 결합해 **주증명 제3.2절(정리 3.1: 허용 데이터의 존재성) 전체를 완주한다.**
