# 01. 허수 이차체, 원분 다항식, 원분 CM 체 $E = K(\zeta_{q_1})$와 갈루아 군

> **상위 목차**: [`textbook/03_algebraic_number_theory/`](./README.md) | **선수 단원**: [`00_bridge/01`단원](../00_bridge/01_complex_plane_and_euler.md), [`00_bridge/02`단원](../00_bridge/02_modular_arithmetic_and_primes.md), [`00_bridge/03`단원](../00_bridge/03_sets_groups_rings_fields.md) | **다음 단원**: [`02_ideals_splitting_and_class_group.md`](./02_ideals_splitting_and_class_group.md)

## 단원 개요

주증명 [제1장](../../main_proof/01_introduction_and_main_results.md)과 [제2장](../../main_proof/02_analytic_reduction.md)까지는 유리수 $\mathbb{Q}$와 복소평면 $\mathbb{C}$ 위에서 디리클레 $L$-함수의 영점을 추적하는 것만으로 충분했다. 그 결과 우리의 과제는 법 $q_0$의 등차수열 $n \equiv 1 \pmod{q_0}$에 속하면서 르장드르 지표가 $\chi_K(n) = -1$인 비분해 소수 거듭제곱들의 가중 나머지항 $R_{q_0}(y)$를 위에서 누르는 단측 부등식 하나로 압축되었다.

이제 [제3장](../../main_proof/03_admissible_data_and_lattice_heights.md)부터 가동되는 대수적 높이 엔진은 이 두 가지 산술 필터 — **이차 지표 필터 $\chi_K(n) = \left(\frac{n}{d}\right)$와** **합동류 필터 $n \equiv 1 \pmod{q_0}$** — 를 기하학적 공간 자체의 대칭성으로 체화한 확장된 수의 세계를 요구한다. 유리수 $\mathbb{Q}$에 $\sqrt{-d}$를 덧붙이면 평면 격자 대칭과 이차 지표 $\chi_K$를 품은 **허수 이차체(Imaginary quadratic field)** $K = \mathbb{Q}(\sqrt{-d})$가 만들어지고, 여기에 $q_1$차 단위근 $\zeta_{q_1} = e^{2\pi i / q_1}$을 한 번 더 덧붙이면 거대한 아벨 대칭군 $(\mathbb{Z}/q_1\mathbb{Z})^\times$가 작용하는 **원분 CM 체(Cyclotomic CM field)** $E = K(\zeta_{q_1})$가 탄생한다. 본 단원에서는 주증명 제3.1절의 배경 무대인 이 수체의 대수적 구조와 무한 자리 집합 $\Phi$의 정체를 바닥부터 밝힌다.

---

## 1. 허수 이차체 $K = \mathbb{Q}(\sqrt{-d})$와 가우스 합 포함 관계

### 1.1 유리수에 $\sqrt{-d}$를 덧붙이기: 대수적 수체와 확장 차수 $[K : \mathbb{Q}] = 2$

유리수체 $\mathbb{Q}$ 안에서는 사칙연산(덧셈·뺄셈·곱셈·나눗셈)이 완전히 자유롭지만, 이차방정식 $X^2 + d = 0$ ($d > 0$인 정수)의 해는 존재하지 않는다. 어떤 유리수를 제곱하더라도 $0$ 이상이 되어 음수 $-d$가 될 수 없기 때문이다.

이제 복소평면 $\mathbb{C}$ 안에서 $X^2 + d = 0$의 한 근인 순허수 $\sqrt{-d} := i\sqrt{d}$를 가져와 유리수들의 사칙연산 세계에 새 식구로 영입해 보자. 유리수 $a, b \in \mathbb{Q}$로 만들 수 있는 모든 일차결합들의 집합을 다음과 같이 쓴다.

$$
K := \mathbb{Q}(\sqrt{-d}) = \big\{a + b\sqrt{-d} : a, b \in \mathbb{Q}\big\}
$$

이 집합이 과연 덧셈·뺄셈·곱셈은 물론 **$0$ 아닌 원소로 나누는 나눗셈까지** 자기 자신 안에서 완결된 **체(Field)** ([`00_bridge/03`단원 2.2절](../00_bridge/03_sets_groups_rings_fields.md))를 이룰까? 직접 계산해 보면 고등학교 수학의 '분모의 실수화(유리화)'가 그대로 역원을 만들어 줌을 확인할 수 있다.

1. **덧셈·뺄셈·곱셈의 닫힘성**: $(\sqrt{-d})^2 = -d \in \mathbb{Q}$이므로, 임의의 두 원소를 곱해도
   $$
   (a_1 + b_1\sqrt{-d})(a_2 + b_2\sqrt{-d}) = (a_1 a_2 - d b_1 b_2) + (a_1 b_2 + b_1 a_2)\sqrt{-d} \in K
   $$
   가 되어 다시 $a + b\sqrt{-d}$ 꼴로 깔끔하게 정리된다.
2. **켤레 대칭, 상대 노름, 나눗셈 역원**: 원소 $z = a + b\sqrt{-d} \in K$ ($a, b \in \mathbb{Q}$)에 대하여 $\sqrt{-d}$의 부호만 반대로 뒤집은 원소 $\bar{z} := a - b\sqrt{-d} \in K$는 복소평면에서의 켤레복소수([`00_bridge/01`단원 1.3절](../00_bridge/01_complex_plane_and_euler.md))와 정확히 일치한다. 이때 $z$와 $\bar{z}$의 합과 곱을 각각 확장 $K/\mathbb{Q}$의 **상대 대각합(Relative trace)** 및 **상대 노름(Relative norm)이라** 부른다.
   $$
   \mathrm{Tr}_{K/\mathbb{Q}}(a + b\sqrt{-d}) := z + \bar{z} = 2a \in \mathbb{Q}, \qquad N_{K/\mathbb{Q}}(a + b\sqrt{-d}) := z\bar{z} = a^2 + db^2 \in \mathbb{Q}_{\ge 0}
   $$
   켤레복소수의 곱셈 보존 성질($\overline{zw} = \bar{z}\bar{w}$)에 의해 상대 노름 역시 완전 곱셈성 $N_{K/\mathbb{Q}}(zw) = N_{K/\mathbb{Q}}(z)N_{K/\mathbb{Q}}(w)$을 만족한다. 특히 $d > 0$이고 $a, b \in \mathbb{Q}$가 실수이므로, $z \neq 0$이면 $a$와 $b$ 중 적어도 하나가 $0$이 아니어서 분모 $N_{K/\mathbb{Q}}(z) = a^2 + db^2 > 0$은 절대 $0$이 되지 않는다. 따라서 곱셈 역원
   $$
   (a + b\sqrt{-d})^{-1} = \frac{\bar{z}}{z\bar{z}} = \left(\frac{a}{a^2 + db^2}\right) + \left(\frac{-b}{a^2 + db^2}\right)\sqrt{-d} \in K
   $$
   이 항상 $K$ 안에 존재하여 $K$는 완벽한 체를 이룬다.

이처럼 유리수체 $\mathbb{Q}$를 부분체로 포함하면서, $\mathbb{Q}$를 스칼라로 보는 벡터공간([`00_bridge/04`단원 1.1절](../00_bridge/04_linear_algebra_and_hermitian_spaces.md))으로서의 차원이 유한한 복소 부분체 $F \subset \mathbb{C}$를 **대수적 수체(Algebraic number field, 줄여서 수체)라** 부르고, 그 유리수 벡터공간 차원을 **확장 차수(Degree of field extension)** $[F : \mathbb{Q}] := \dim_{\mathbb{Q}} F$로 표기한다.
- 만약 $d$가 제곱수가 아닌 양의 정수(특히 주증명 제3.1절처럼 $d \equiv 7 \pmod 8$, $d > 64$인 소수)라면 $\sqrt{-d} \notin \mathbb{Q}$이므로 두 기저 원소 $\{1, \sqrt{-d}\}$는 $\mathbb{Q}$ 위에서 선형독립이다. 따라서 $K = \mathbb{Q}(\sqrt{-d})$의 확장 차수는 **$[K : \mathbb{Q}] = 2$이며**, 실수가 아닌 허수 원소를 포함하므로 **허수 이차체(Imaginary quadratic field)라** 부른다.
- 체의 탑 $\mathbb{Q} \subseteq K \subseteq E$처럼 확장을 두 번 연달아 쌓을 때는 $K$의 $\mathbb{Q}$-기저 $\{\alpha_i\}$와 $E$의 $K$-기저 $\{\beta_j\}$를 곱한 $\{\alpha_i \beta_j\}$가 $E$의 $\mathbb{Q}$-기저를 이루므로, 차수가 서로 곱해지는 **차수 탑 법칙(Tower law)**
  $$
  [E : \mathbb{Q}] = [E : K] \cdot [K : \mathbb{Q}]
  $$
  이 항상 성립한다.

> **왜 르장드르 기호 $\chi_K(n) = \left(\frac{n}{d}\right)$에 아래첨자 $K$를 붙일까?**:
> 다음 단원([`02`단원 1.2절](./02_ideals_splitting_and_class_group.md))에서 자세히 증명하겠지만, $d \equiv 7 \pmod 8$인 소수에 대하여 유리 소수 $p$가 허수 이차체 $K = \mathbb{Q}(\sqrt{-d})$ 안에서 두 조각으로 쪼개지는지($\chi_K(p) = +1$), 쪼개지지 않고 버티는지($\chi_K(p) = -1$), 중근으로 분기하는지($\chi_K(p) = 0$)를 결정하는 판별식이 법 $p$에서 $X^2 \equiv -d \pmod p$의 해의 존재성, 즉 $\left(\frac{-d}{p}\right)$이다. 그런데 $d \equiv 7 \equiv 3 \pmod 4$일 때는 가우스의 이차상호법칙([`00_bridge/02`단원 정리 2.7](../00_bridge/02_modular_arithmetic_and_primes.md))에 의해 모든 홀수 소수 $p \neq d$에서 $\left(\frac{-d}{p}\right) = (-1)^{\frac{p-1}{2}} \cdot (-1)^{\frac{p-1}{2}}\left(\frac{p}{d}\right) = \left(\frac{p}{d}\right)$가 성립하고, $p = 2$에서도 $d \equiv 7 \pmod 8 \implies \left(\frac{2}{d}\right) = +1$로 분해 성질과 정확히 일치한다. 즉, 법 $d$의 르장드르 지표 $\chi_K(n) = \left(\frac{n}{d}\right)$는 허수 이차체 $K$의 산술적 지문을 고스란히 담은 고유 이차 지표이다.

### 1.2 이차 가우스 합과 원분체 포함 관계 $K \subset \mathbb{Q}(\zeta_d)$

주증명 제3.1절(2)는 원분 CM 체 $E = K(\zeta_{q_1})$의 차수를 결정할 때 **"이차체 $K = \mathbb{Q}(\sqrt{-d})$가 $d$차 단위근 $\zeta_d = e^{2\pi i / d}$가 생성하는 원분체 $\mathbb{Q}(\zeta_d)$ 안에 부분체로 들어간다($K \subset \mathbb{Q}(\zeta_d)$)"** 는 사실을 핵심 징검다리로 사용한다.

정 $d$각형의 꼭짓점 좌표 $\cos\frac{2\pi}{d} + i\sin\frac{2\pi}{d}$들의 유리수 조합으로 어떻게 제곱근 $\sqrt{-d}$를 나타낼 수 있을까? 가우스(Carl Friedrich Gauss)가 도입한 핵심 식이 바로 르장드르 기호 $\left(\frac{a}{d}\right) \in \{+1, -1\}$을 단위근 $\zeta_d^a$의 부호 가중치로 붙여 모두 더한 **이차 가우스 합(Quadratic Gauss sum)이다.** [`00_bridge/`](../00_bridge/README.md)에서 배운 등비수열 직교 합과 르장드르 기호의 곱셈성만으로 이 공식을 유도해 보자.

**정리 1.1 (이차 가우스 합의 제곱 공식과 $K \subset \mathbb{Q}(\zeta_d)$)**
홀수 소수 $d$와 원시 $d$차 단위근 $\zeta_d := e^{2\pi i / d}$에 대하여 이차 가우스 합을
$$
G_d := \sum_{a=1}^{d-1} \left(\frac{a}{d}\right) \zeta_d^a \in \mathbb{Q}(\zeta_d)
$$
로 정의하자. 그러면 다음 등식이 성립한다.
$$
G_d^2 = \left(\frac{-1}{d}\right) d = (-1)^{\frac{d-1}{2}} d
$$
특히 $d \equiv 3 \pmod 4$(주증명의 $d \equiv 7 \pmod 8$ 포함)일 때는 $G_d^2 = -d$, 즉 $G_d = \pm \sqrt{-d} \in \mathbb{Q}(\zeta_d)$이므로 **허수 이차체 포함 관계 $K = \mathbb{Q}(\sqrt{-d}) \subset \mathbb{Q}(\zeta_d)$가** 성립한다.

**증명.**
합 $G_d$를 두 번 곱해 이중합으로 전개하고 르장드르 기호의 완전 곱셈성([`00_bridge/02`단원 정리 2.6(2)](../00_bridge/02_modular_arithmetic_and_primes.md))을 적용한다.
$$
G_d^2 = \left(\sum_{a=1}^{d-1} \left(\frac{a}{d}\right) \zeta_d^a\right)\left(\sum_{b=1}^{d-1} \left(\frac{b}{d}\right) \zeta_d^b\right) = \sum_{a=1}^{d-1} \sum_{b=1}^{d-1} \left(\frac{ab}{d}\right) \zeta_d^{a + b}
$$
고정된 각 $a \in \{1, \dots, d - 1\} = (\mathbb{Z}/d\mathbb{Z})^\times$에 대하여, 변수 $t$가 $(\mathbb{Z}/d\mathbb{Z})^\times$ 전체를 한 바퀴 돌 때 곱 $b \equiv at \pmod d$ 역시 왼쪽 곱셈 전단사 성질([`00_bridge/03`단원 정리 3.1](../00_bridge/03_sets_groups_rings_fields.md))에 의해 $(\mathbb{Z}/d\mathbb{Z})^\times$ 전체를 중복 없이 한 번씩 훑는다. 또한 $\zeta_d^m$과 $\left(\frac{m}{d}\right)$는 둘 다 주기 $d$를 가지며 $d \nmid a$일 때 $\left(\frac{a^2 t}{d}\right) = \left(\frac{a}{d}\right)^2\left(\frac{t}{d}\right) = 1 \cdot \left(\frac{t}{d}\right)$이므로, 안쪽 합을 $b \equiv at \pmod d$로 치환하고 합의 순서를 바꾸면
$$
G_d^2 = \sum_{a=1}^{d-1} \sum_{t=1}^{d-1} \left(\frac{a^2 t}{d}\right) \zeta_d^{a(1 + t)} = \sum_{t=1}^{d-1} \left(\frac{t}{d}\right) \left(\sum_{a=1}^{d-1} \zeta_d^{a(1 + t)}\right)
$$
을 얻는다. 이제 안쪽 등비수열 합을 계산하자. [`00_bridge/01`단원 정리 1.4](../00_bridge/01_complex_plane_and_euler.md)에 의해 $a = 0$($\zeta_d^0 = 1$)부터 더한 전체 합 $\sum_{a=0}^{d-1} \zeta_d^{a(1+t)}$는 $d \mid (1 + t)$일 때 $d$이고 그렇지 않을 때 $0$이다. 범위 $1 \le t \le d - 1$에서 $d \mid (1 + t)$가 되는 경우는 오직 **$t = d - 1 \equiv -1 \pmod d$** 하나뿐이므로, $a = 0$ 항인 $1$을 빼 주면
$$
\sum_{a=1}^{d-1} \zeta_d^{a(1 + t)} = \begin{cases} d - 1, & t = d - 1, \\ -1, & 1 \le t \le d - 2 \end{cases}
$$
이다. 한편 $(\mathbb{Z}/d\mathbb{Z})^\times$ 안에는 이차잉여($+1$)와 이차비잉여($-1$)가 정확히 $\frac{d - 1}{2}$개씩 반반 들어 있으므로 전체 합은 $\sum_{t=1}^{d-1} \left(\frac{t}{d}\right) = 0$이며, 따라서 $\sum_{t=1}^{d-2} \left(\frac{t}{d}\right) = -\left(\frac{d-1}{d}\right) = -\left(\frac{-1}{d}\right)$이다. 이를 위 식에 대입하면
$$
G_d^2 = \left(\frac{-1}{d}\right)(d - 1) + \sum_{t=1}^{d-2} \left(\frac{t}{d}\right)(-1) = \left(\frac{-1}{d}\right)(d - 1) + \left(\frac{-1}{d}\right) = \left(\frac{-1}{d}\right) d = (-1)^{\frac{d-1}{2}} d
$$
가 완성된다. 특히 $d \equiv 3 \pmod 4$이면 $\frac{d - 1}{2}$이 홀수여서 $G_d^2 = -d$이고, $\sqrt{-d} = \pm G_d$가 $\zeta_d$의 정수 계수 다항식으로 표현되므로 $K = \mathbb{Q}(\sqrt{-d}) \subset \mathbb{Q}(\zeta_d)$이다(참고로 가우스는 부호까지 결정하여 정확히 $G_d = +i\sqrt{d}$임을 증명하였다; 아래 **그림 1.1(a)** 의 $d = 7$ 벡터 합 참고). $\square$

---

## 2. 원분 다항식과 원분 CM 체 $E = K(\zeta_{q_1})$, 무한 자리 집합 $\Phi$

### 2.1 원분 다항식 $\Phi_{q_1}(X)$와 거듭제곱 치환 항등식

양의 정수 $n \ge 1$에 대하여 방정식 $X^n - 1 = 0$의 $n$개 복소수 근 중에서, 더 작은 거듭제곱에서는 $1$이 되지 않고 정확히 $n$제곱에서야 처음으로 $1$이 되는 **원시 $n$차 단위근(Primitive $n$-th root of unity)들의** 집합을 [`00_bridge/01`단원 2.3절](../00_bridge/01_complex_plane_and_euler.md)과 같이
$$
\mu_n^* := \big\{\zeta_n^a : 0 \le a < n,\; \gcd(a, n) = 1\big\} \qquad \big(\zeta_n := e^{2\pi i / n},\;\; |\mu_n^*| = \varphi(n)\big)
$$
이라 쓰자. 오일러 원시 단위근들만을 근으로 모아 만든 최고차항 계수 $1$인 다항식을 **$n$차 원분 다항식(Cyclotomic polynomial)이라** 부른다.

$$
\Phi_n(X) := \prod_{w \in \mu_n^*} (X - w), \qquad \deg \Phi_n = |\mu_n^*| = \varphi(n)
$$

임의의 $n$차 단위근 $\zeta_n^k$ ($0 \le k < n$)는 자신의 정확한 곱셈 위수 $m = \frac{n}{\gcd(k, n)} \mid n$에 대하여 원시 $m$차 단위근이 되므로, $X^n - 1$의 모든 근을 위수 $m \mid n$별로 분류하면 인수분해 항등식
$$
X^n - 1 = \prod_{m \mid n} \Phi_m(X)
$$
를 얻는다. 예를 들어 $\Phi_1(X) = X - 1$, $\Phi_2(X) = X + 1$, $\Phi_4(X) = (X - i)(X + i) = X^2 + 1$이며, $\Phi_n(X) = \frac{X^n - 1}{\prod_{m \mid n, m < n}\Phi_m(X)}$으로 작은 차수부터 차례로 다항식 나눗셈을 수행하면 최고차항 계수가 $1$인 정수 계수 다항식으로 나누는 나눗셈에서는 분수가 절대 생기지 않으므로 **모든 원분 다항식은 정수 계수 다항식 $\Phi_n(X) \in \mathbb{Z}[X]$이** 된다. 또한 $n > 2$일 때는 $\mu_n^*$에 실수 원소($\pm 1$)가 없으므로 원시 단위근들이 켤레 쌍 $\{w, \bar{w}\}$ ($w\bar{w} = |w|^2 = 1$)로 짝을 지어 $\varphi(n)$이 짝수가 되고, 상수항은 항상
$$
\Phi_n(0) = \prod_{w \in \mu_n^*} (-w) = (-1)^{\varphi(n)} \prod_{\{w, \bar{w}\}} (w\bar{w}) = (+1) \cdot 1 = 1 \qquad (n > 2)
$$
을 만족한다.

이제 주증명 제3.1절(2)와 제5.1절에서 원분 도체 $q_1 = q_0 T(s)$의 차수와 미분 크기를 간결하게 계산해 주는 **원분 다항식 거듭제곱 치환 공식** 을 증명하자.

**정리 1.2 (소인수 공유 배수의 원분 다항식 치환 항등식)**
두 양의 정수 $q_0 \ge 1$과 $T \ge 1$에서 **$T$를 나누는 모든 소수가 이미 $q_0$의 약수라고** 가정하자(주증명에서는 $T = T(s) = 3^{\lfloor \log_3 s \rfloor + 5} 2^s$의 소인수가 $2, 3$뿐이고 $2, 3 \mid 18480 \mid q_0$이다). 그러면 $q_1 := q_0 T$에 대하여 다음 다항식 항등식이 정확히 성립한다.
$$
\Phi_{q_1}(X) = \Phi_{q_0}\big(X^T\big)
$$

**증명.**
양변 모두 최고차항 계수가 $1$인 일변수 다항식이다. 먼저 차수를 비교하면, [`00_bridge/02`단원 정리 2.3(2)](../00_bridge/02_modular_arithmetic_and_primes.md)에서 증명한 소인수 공유 피 함수 공식 $\varphi(q_0 T) = \varphi(q_0) T$에 의해
$$
\deg \Phi_{q_1}(X) = \varphi(q_0 T) = \varphi(q_0) T = T \cdot \deg \Phi_{q_0}(X) = \deg \Phi_{q_0}\big(X^T\big)
$$
로 양변의 차수가 정확히 같다.
다음으로 좌변 $\Phi_{q_1}(X)$의 임의의 근 $z \in \mu_{q_1}^*$를 택하자. $z$는 곱셈 위수가 정확히 $q_1 = q_0 T$인 복소수이므로 $w := z^T$로 놓으면 $w^{q_0} = z^{q_0 T} = 1$이다. 만약 어떤 $1 \le r < q_0$에 대하여 $w^r = 1$, 즉 $z^{Tr} = 1$이라면 $z$의 위수 $q_0 T$가 $Tr$을 나누어야 하므로 $q_0 \mid r$이 되어 모순이다. 따라서 $w = z^T \in \mu_{q_0}^*$는 원시 $q_0$차 단위근이며, 우변 다항식에 $X = z$를 대입하면 $\Phi_{q_0}(z^T) = \Phi_{q_0}(w) = 0$이 된다.
즉, 최고차항 계수가 $1$이고 차수가 $\varphi(q_1)$로 같은 두 다항식에서 좌변의 서로 다른 $\varphi(q_1)$개 근이 모두 우변의 근이므로, 인수 정리에 의해 두 다항식은 항등적으로 일치한다($\Phi_{q_1}(X) = \Phi_{q_0}(X^T)$). $\square$

### 2.2 완전 허수 CM 체 $E = K(\zeta_{q_1})$와 갈루아 군 $\mathrm{Gal}(E/K)$

이제 주증명 제3.1절의 주인공인 수체 $E := K(\zeta_{q_1}) = \mathbb{Q}(\sqrt{-d}, \zeta_{q_1})$를 조립하자. [`00_bridge/02`단원 3.4절](../00_bridge/02_modular_arithmetic_and_primes.md)에서 고정 매개변수 조건($18480 \mid q_0$, $q_0 \mid 2(d + 1)$, $q_0 \nmid d + 1$)으로부터 **$\gcd(q_1, d) = 1$임이** 이미 확인되었다.

크로네커와 데데킨트의 고전 정리([`appendix/02` 원분 다항식·데데킨트 정역 문서](../../appendix/02_algebra_and_geometry_theorems/dedekind_domains_and_class_group_finiteness.md) 정리 A)에 의하면, $\Phi_n(X)$는 $\mathbb{Q}$ 위에서 기약다항식($[\mathbb{Q}(\zeta_n) : \mathbb{Q}] = \varphi(n)$)이며, 서로소인 두 도체 $\gcd(q_1, d) = 1$에 대한 두 원분체의 교집합은 $\mathbb{Q}(\zeta_{q_1}) \cap \mathbb{Q}(\zeta_d) = \mathbb{Q}$이고 합성체의 차수는 $[\mathbb{Q}(\zeta_{q_1}, \zeta_d) : \mathbb{Q}] = \varphi(q_1)\varphi(d)$이다. 여기에 방금 증명한 **정리 1.1** ($K \subset \mathbb{Q}(\zeta_d)$)을 결합하면:
- $K \cap \mathbb{Q}(\zeta_{q_1}) \subseteq \mathbb{Q}(\zeta_d) \cap \mathbb{Q}(\zeta_{q_1}) = \mathbb{Q}$이므로 두 수체 $K$와 $\mathbb{Q}(\zeta_{q_1})$은 $\mathbb{Q}$ 위에서 완전히 독립적(선형독립, Linearly disjoint)이다.
- 따라서 원분 다항식 $\Phi_{q_1}(X)$는 $K$ 위에서도 전혀 인수분해되지 않는 **기약다항식(Irreducible polynomial)으로** 남으며, 확장 차수는
  $$
  [E : K] = \deg \Phi_{q_1} = \varphi(q_1) = \varphi(q_0) T(s) =: f, \qquad [E : \mathbb{Q}] = [E : K][K : \mathbb{Q}] = 2f
  $$
  가 된다.

수체 확장 $E / K$에서 부분체 $K$의 모든 원소를 제자리에 고정($\sigma(k) = k$, $\forall k \in K$)하면서 $E$의 덧셈과 곱셈을 보존하는 체 자기동형사상 $\sigma : E \xrightarrow{\sim} E$들의 군을 확장 $E/K$의 **갈루아 군(Galois group)이라** 부르고 $\mathrm{Gal}(E/K)$로 표기한다.
- 임의의 $\sigma \in \mathrm{Gal}(E/K)$는 정수 계수(따라서 $K$ 계수) 다항식 $\Phi_{q_1}(X) = 0$의 근 $\zeta_{q_1}$을 다시 $\Phi_{q_1}(X) = 0$의 다른 근 $\sigma(\zeta_{q_1}) = \zeta_{q_1}^a \in \mu_{q_1}^*$ ($\gcd(a, q_1) = 1$)로 보내야 한다.
- 역으로 $\Phi_{q_1}(X)$가 $K$ 위에서 기약이므로, 각 $a \bmod q_1 \in (\mathbb{Z}/q_1\mathbb{Z})^\times$마다 $K$의 원소는 그대로 두고 $\zeta_{q_1} \mapsto \zeta_{q_1}^a$로 치환하는 체 자기동형사상 $\sigma_a \in \mathrm{Gal}(E/K)$가 유일하게 존재한다.
- 두 자기동형사상을 합성하면 $\sigma_a\big(\sigma_b(\zeta_{q_1})\big) = \sigma_a(\zeta_{q_1}^b) = \big(\sigma_a(\zeta_{q_1})\big)^b = \zeta_{q_1}^{ab} = \sigma_{ab}(\zeta_{q_1})$이므로, 다음 표준 아벨군 동형사상이 성립한다.
  $$
  \mathrm{Gal}(E / K) \xrightarrow{\;\sim\;} (\mathbb{Z}/q_1\mathbb{Z})^\times, \qquad \sigma_a \longmapsto (a \bmod q_1)
  $$

여기서 주증명이 수체 $E$를 **원분 CM 체(Cyclotomic CM field)라** 부르는 이유를 명확히 짚고 넘어가자. 'CM'은 다음 파트들에서 만날 타원곡선의 **복소곱셈(Complex Multiplication)** 이론에서 유래한 이름인데, 수체 자체의 정의는 아주 간명하다.
1. 수체 $F$에서 복소수체로 가는 **모든** 체 매장(단사 환 준동형사상) $\iota : F \hookrightarrow \mathbb{C}$의 치역이 실수직선 $\mathbb{R}$ 안에 들어갈 때($\iota(F) \subseteq \mathbb{R}$), $F$를 **완전 실수 체(Totally real field)라** 부른다. 반대로 실수로 들어가는 매장이 단 하나도 없을 때 **완전 허수 체(Totally imaginary field)라** 부른다.
2. **CM 체(CM field)란** 어떤 완전 실수 체 $E^+$ 위에 음수 원소의 제곱근을 덧붙여 만든 차수 $2$짜리 완전 허수 이차 확장체($[E : E^+] = 2$)를 뜻한다.

우리의 수체 $E = K(\zeta_{q_1})$이 왜 CM 체인지 직접 확인해 보자. $E$의 전체 갈루아 군 $\mathrm{Gal}(E/\mathbb{Q}) \cong \mathrm{Gal}(K/\mathbb{Q}) \times (\mathbb{Z}/q_1\mathbb{Z})^\times$는 **가환군(아벨군)이다.** 여기서 $\sqrt{-d} \mapsto -\sqrt{-d}$로 보내고 동시에 $\zeta_{q_1} \mapsto \zeta_{q_1}^{-1}$로 보내는 대합 자기동형사상 $c \in \mathrm{Gal}(E/\mathbb{Q})$ ($c^2 = \mathrm{id}_E$)를 생각하자.
- $\mathrm{Gal}(E/\mathbb{Q})$가 가환군이므로 $c$는 다른 모든 자기동형사상과 교환하며, 따라서 $E$를 복소평면 $\mathbb{C}$에 **어느 매장 $\iota : E \hookrightarrow \mathbb{C}$로 집어넣더라도** $c$의 작용은 항상 보통의 켤레복소수 연산과 일치한다:
  $$
  \iota\big(c(x)\big) = \overline{\iota(x)} \qquad (\forall x \in E,\; \forall \iota : E \hookrightarrow \mathbb{C})
  $$
- 이제 $c$에 의해 변하지 않는 원소들의 부분체 $E^+ := \{x \in E : c(x) = x\}$를 잡으면, 모든 매장 $\iota$에서 $\overline{\iota(x)} = \iota(c(x)) = \iota(x) \implies \iota(x) \in \mathbb{R}$이므로 $E^+$는 차수 $[E^+ : \mathbb{Q}] = f$인 **완전 실수 체이다** (예를 들어 $\zeta_{q_1} + \zeta_{q_1}^{-1} = 2\cos\frac{2\pi}{q_1}$이나 $(\sqrt{-d})(\zeta_{q_1} - \zeta_{q_1}^{-1}) = -2\sqrt{d}\sin\frac{2\pi}{q_1}$ 같은 실수들이 $E^+$에 속한다).
- 그리고 $E = E^+(\sqrt{-d})$는 완전 실수 체 $E^+$에 $(\sqrt{-d})^2 = -d < 0$의 제곱근을 얹은 완전 허수 이차 확장이다(그림 1.1(b) 상단 다이아몬드).

> **왜 에르미트 공간 사슬을 세우려면 반드시 CM 체여야 하는가?**:
> [`00_bridge/04`단원](../00_bridge/04_linear_algebra_and_hermitian_spaces.md)에서 보았듯 에르미트 내적 $\langle u, v \rangle$을 정의하려면 스칼라 체 자체에 $x \mapsto \bar{x}$라는 켤레 대합이 내장되어 있어야 하며, 대각선 값 $\langle u, u \rangle$이 모든 무한 자리에서 실수가 되어 양부호·음부호(정부호 vs 부정부호)를 판별할 수 있어야 한다. 일반 수체에서는 매장 $\iota$를 바꾸면 켤레복소수 연산이 뒤섞여 버리지만, **CM 체 $E / E^+$에서는 내재적 대합 $\bar{x} := c(x)$가 모든 복소 매장에서 동시에 켤레복소수로 작동하므로**, 주증명 제3.1절(3)처럼 $f$개의 무한 자리마다 에르미트 공간 $X_j, Y_j$의 부호수를 정밀하게 설계할 수 있다.

### 2.3 무한 자리 집합 $\Phi$, 유일한 $K$-매장 $\Phi_v$, 상대 노름과 자리 작용 기호

수체 $E$ ($[E : \mathbb{Q}] = 2f$)에서 복소수체 $\mathbb{C}$로 가는 체 매장 $\iota : E \hookrightarrow \mathbb{C}$는 정확히 차수만큼인 **$2f$개** 존재한다($\sqrt{-d}$를 $\pm i\sqrt{d}$ 중 어디로 보낼지 $2$가지, $\zeta_{q_1}$을 $\mu_{q_1}^*$의 $f$개 원소 중 어디로 보낼지 $f$가지).

이때 서로 복소 켤레 관계인 두 매장 $\iota$와 $\bar{\iota}$ ($\bar{\iota}(x) := \overline{\iota(x)}$)는 모든 원소 $x \in E$에 대하여 **완전히 똑같은 복소수 절댓값** $|\bar{\iota}(x)| = |\overline{\iota(x)}| = |\iota(x)|$를 부여한다. 수론에서는 원소의 크기를 재는 서로 다른 자(절댓값 동치류) 하나하나를 **자리(Place)라** 부르는데, 복소 매장 쌍 $\{\iota, \bar{\iota}\}$가 정의하는 아르키메데스 절댓값 자리를 $E$의 **무한 자리(Infinite place, 또는 아르키메데스 자리)라** 부르고 그 전체 집합을 $\Phi$로 표기한다($2f$개의 매장이 둘씩 짝을 이루므로 $|\Phi| = \frac{2f}{2} = f$).

주증명 제3.1절(2)의 핵심 관찰은 기준 매장을 하나 고정하는 순간, 켤레로 묶여 있던 각 무한 자리 $v = \{\iota, \bar{\iota}\} \in \Phi$에서 **정확히 한 쪽 매장만 골라내어 $\Phi$ 전체를 갈루아 군 $(\mathbb{Z}/q_1\mathbb{Z})^\times$와 동일시할 수 있다는** 점이다.

**정리 1.3 (무한 자리 집합 $\Phi$의 갈루아 동형, 상대 노름, 단위근 구조)**
기준 매장 $\iota_0 : E \hookrightarrow \mathbb{C}$ (예: $\iota_0(\sqrt{-d}) = +i\sqrt{d}$, $\iota_0(\zeta_{q_1}) = e^{2\pi i / q_1}$)를 고정하여 $K$를 $\iota_0(K) \subset \mathbb{C}$와 동일시하자. 그러면 다음이 성립한다.
1. **유일한 $K$-매장 선택과 표준 군 동형**: 각 무한 자리 $v = \{\iota, \bar{\iota}\} \in \Phi$ 안에는 부분체 $K$ 위에서 기준 매장 $\iota_0|_K$와 일치하는 **$K$-매장 $\Phi_v : E \hookrightarrow \mathbb{C}$가 정확히 단 하나 존재한다.** 대응 $v \mapsto \iota_0^{-1} \circ \Phi_v$를 통해 $\Phi$는 아벨군 구조를 물려받으며 다음 표준 동형사상이 성립한다.
   $$
   \Phi \xrightarrow{\;\sim\;} \mathrm{Gal}(E / K) \xrightarrow{\;\sim\;} (\mathbb{Z}/q_1\mathbb{Z})^\times, \qquad f := |\Phi| = \varphi(q_1) = \varphi(q_0) T(s)
   $$
2. **상대 노름 공식**: 모든 원소 $y \in E$에 대하여(기준 매장을 통해 $K \subset \mathbb{C}$로 볼 때) 확장 $E/K$의 상대 노름은
   $$
   N_{E/K}(y) = \prod_{\sigma \in \mathrm{Gal}(E/K)} \sigma(y) = \prod_{v \in \Phi} \Phi_v(y)
   $$
   로 주어진다. 특히 $q_1 > 2$이므로 **$N_{E/K}(\zeta_{q_1}) = 1$이다.**
3. **$E$ 내부의 단위근 결정**: 수체 $E = K(\zeta_{q_1})$ 안에 들어 있는 모든 단위근(거듭제곱하여 $1$이 되는 원소)은 $\zeta_{q_1}$의 거듭제곱이다.

**증명.**
1. 임의의 무한 자리 $v = \{\iota, \bar{\iota}\} \in \Phi$를 택하자. $\iota(\sqrt{-d})^2 = \iota(-d) = -d$이므로 $\iota(\sqrt{-d}) \in \{+i\sqrt{d}, -i\sqrt{d}\}$이다. 한편 켤레 매장 $\bar{\iota}$에서는 순허수의 부호가 반대로 뒤집혀
   $$
   \bar{\iota}(\sqrt{-d}) = \overline{\iota(\sqrt{-d})} = -\iota(\sqrt{-d}) \neq \iota(\sqrt{-d})
   $$
   가 된다. 즉, 쌍 $\{\iota, \bar{\iota}\}$의 두 원소 중 **하나는 $\sqrt{-d}$를 $+i\sqrt{d}$로 보내고 다른 하나는 $-i\sqrt{d}$로 보내므로**, 기준 매장($\sqrt{-d} \mapsto +i\sqrt{d}$)과 $K$ 위에서 일치하는 매장 $\Phi_v$는 **반드시 존재하며 유일하다** (그림 1.1(b) 하단).
   이제 임의의 $K$-매장 $\Phi_v : E \hookrightarrow \mathbb{C}$는 치역이 $\iota_0(E)$와 같으므로(정규 갈루아 성질: $\zeta_{q_1}$의 상이 $\mu_{q_1}^* \subset \iota_0(E)$에 속함) 유일한 $\sigma_v := \iota_0^{-1} \circ \Phi_v \in \mathrm{Gal}(E/K)$에 의해 $\Phi_v = \iota_0 \circ \sigma_v$로 표현된다. 역으로 각 $\sigma \in \mathrm{Gal}(E/K)$마다 $\iota_0 \circ \sigma$가 정의하는 무한 자리를 대응시키면 완벽한 전단사 $\Phi \xrightarrow{\sim} \mathrm{Gal}(E/K) \xrightarrow{\sim} (\mathbb{Z}/q_1\mathbb{Z})^\times$가 성립하며, 정리 1.2에서 확인했듯 원소 개수는 $f = \varphi(q_1) = \varphi(q_0) T(s)$이다.
2. 갈루아 확장에서 상대 노름 $N_{E/K}(y)$는 모든 갈루아 켤레들의 곱 $\prod_{\sigma \in \mathrm{Gal}(E/K)} \sigma(y) \in K$와 같으므로, (1)의 일대일 대응 $\Phi_v = \iota_0 \circ \sigma_v$를 대입하면 즉시 $\prod_{v \in \Phi} \Phi_v(y) = N_{E/K}(y)$를 얻는다. 여기에 $y = \zeta_{q_1}$을 대입하면 $\{\Phi_v(\zeta_{q_1}) : v \in \Phi\} = \mu_{q_1}^*$이므로, 2.1절의 원분 다항식 상수항 공식($q_1 \ge 18480 > 2$, $f$는 짝수)에 의해
   $$
   N_{E/K}(\zeta_{q_1}) = \prod_{w \in \mu_{q_1}^*} w = (-1)^f \Phi_{q_1}(0) = (+1) \cdot 1 = 1
   $$
   이다.
3. 만약 $E$ 안에 원시 $m$차 단위근 $\zeta_m \in E$가 들어 있다면 $\mathbb{Q}(\zeta_m) \subseteq E$이므로 합성체 $\mathbb{Q}(\zeta_{\mathrm{lcm}(q_1, m)}) = \mathbb{Q}(\zeta_{q_1}, \zeta_m) \subseteq E$가 성립한다. $M_0 := \mathrm{lcm}(q_1, m)$이라 놓으면 $q_1 \mid M_0$이고 차수 탑 법칙에 의해
   $$
   \frac{\varphi(M_0)}{\varphi(q_1)} = \big[\mathbb{Q}(\zeta_{M_0}) : \mathbb{Q}(\zeta_{q_1})\big] \,\Big|\, \big[E : \mathbb{Q}(\zeta_{q_1})\big] = 2
   $$
   이어야 한다. 만약 $M_0 > q_1$이라면 $\varphi(M_0)/\varphi(q_1) \in \{1, 2\}$를 만족하는 경우는 두 가지뿐이다:
   - $q_1$이 홀수여서 $M_0 = 2q_1$인 경우: 주증명에서는 $16 \mid q_0 \mid q_1$로 $q_1$이 이미 짝수이므로 불가능하다.
   - $\varphi(M_0)/\varphi(q_1) = 2$여서 $\mathbb{Q}(\zeta_{M_0}) = E$가 되는 경우: 이는 (i) $M_0 = 2q_1$ ($2 \mid q_1$)이거나, (ii) 홀수 소수 $p \nmid q_1$이 $\varphi(p) = p - 1 = 2$ ($p = 3$)를 만족해 $M_0 = 3q_1$인 경우뿐이다. 그런데 주증명에서는 이미 $3 \mid 18480 \mid q_1$이므로 (ii)는 불가능하고, (i)의 $\mathbb{Q}(\zeta_{2q_1})$에서는 오직 $q_1$의 소인수들만 판별식을 나누는 반면([`appendix/02` 정리 A(2)](../../appendix/02_algebra_and_geometry_theorems/dedekind_domains_and_class_group_finiteness.md)), $E = \mathbb{Q}(\zeta_{q_1})(\sqrt{-d})$에서는 $q_1$과 서로소인 소수 $d > 64$가 분기하므로 $E \neq \mathbb{Q}(\zeta_{2q_1})$이다.
   따라서 반드시 $M_0 = q_1$, 즉 $m \mid q_1$이어야 하며, 모든 $m$차 단위근은 $\zeta_{q_1}$의 거듭제곱이다. $\square$

마지막으로 주증명 제3장~제7장 전체에서 무한 자리 원소들을 다룰 때 쓰는 세 가지 표기 약속을 정리해 두자.
- **법 축소 준동형사상 $\pi_{m_0}$**: $q_1$의 임의의 약수 $m_0 \mid q_1$에 대하여, 표준 동형 $\Phi \cong (\mathbb{Z}/q_1\mathbb{Z})^\times$ 뒤에 법 $m_0$ 나머지 축소를 합성한 전사 군 준동형사상을 $\pi_{m_0} : \Phi \twoheadrightarrow (\mathbb{Z}/m_0\mathbb{Z})^\times$로 쓴다([`00_bridge/03`단원 1.4절 및 그림 3.1](../00_bridge/03_sets_groups_rings_fields.md)에서 $\Phi_a = \ker\pi_{q_0}$의 크기를 계산할 때 사용한 바로 그 사상이다).
- **정수 대응 사상 $u(\nu)$**: 임의의 정수 $\nu \in \mathbb{Z}$에 대하여, $\gcd(\nu, q_1) = 1$이면 기약잉여류 $\nu \bmod q_1 \in (\mathbb{Z}/q_1\mathbb{Z})^\times$에 대응하는 무한 자리를 $u(\nu) \in \Phi$라 쓰고, $\gcd(\nu, q_1) > 1$이면 군 $\Phi$의 항등원 $1 \in \Phi$로 약속한다.
- **자리 이동 약어 $\nu\sigma$**: 무한 자리 $\sigma \in \Phi$와 정수 $\nu \in \mathbb{Z}$에 대하여 군 $\Phi$ 안에서의 곱셈 이동 $u(\nu)\sigma$를 간단히
  $$
  \nu\sigma := u(\nu)\sigma
  $$
  로 줄여 적는다. 예를 들어 $(-\nu)\tau = u(-\nu)\tau$는 $\gcd(\nu, q_1) = 1$일 때 $\zeta_{q_1}$의 지수에 $-\nu \bmod q_1$을 곱해 자리를 옮기는 변환이며, 제5.1절에서 비분해 소수 $p \nmid q_1$의 프로베니우스 짝 자리를 나타내는 $\tau' = (-p^e)\tau = u(-p^e)\tau$ 역시 이 표기 그대로이다.

![이차 가우스 합의 벡터 합성과 원분 CM 체의 무한 자리 대응](../../img/03_algebraic_number_theory/01_gauss_sum_and_cm_places.png)

> **그림 1.1**: (a) $d = 7 \equiv 7 \pmod 8$에서 이차 가우스 합 $G_7 = \sum_{a=1}^6 \left(\frac{a}{7}\right)\zeta_7^a$의 벡터 합성. 켤레 쌍 $(a, 7 - a)$는 하나가 이차잉여($+1$, 청록), 다른 하나가 이차비잉여($-1$, 산호)이므로 가로 방향 실수부가 상쇄되고 허수축 위로만 차곡차곡 쌓여 정확히 $i\sqrt{7} = \sqrt{-7} \in \mathbb{Q}(\zeta_7)$에 도달한다. (b) 원분 CM 체 $E = K(\zeta_{q_1})$의 체 다이아몬드와 무한 자리 집합 $\Phi$의 구조. 각 무한 자리 $v = \{\iota, \bar{\iota}\}$의 두 켤레 매장 중 허수 이차체 $K$ 위에서 기준 매장과 부호가 일치하는 $\Phi_v$가 정확히 하나씩 선택되어 $\Phi \cong \mathrm{Gal}(E/K) \cong (\mathbb{Z}/q_1\mathbb{Z})^\times$ 동형을 이룬다.

---

## 3. 이 단원을 마치면 바로 읽을 수 있는 주증명(`main_proof/`) 대목

1. **[제3장 3.1절(1)~(2) 허수 이차체 $K$와 원분 CM 체 $E = K(\zeta_{q_1})$ 단락](../../main_proof/03_admissible_data_and_lattice_heights.md)**:
   - 정리 1.1($K \subset \mathbb{Q}(\zeta_d)$), 정리 1.2($\Phi_{q_1}(X) = \Phi_{q_0}(X^{T(s)})$), 정리 1.3($\Phi \cong \mathrm{Gal}(E/K) \cong (\mathbb{Z}/q_1\mathbb{Z})^\times$, $f = \varphi(q_0)T(s)$, $\prod_{v \in \Phi}\Phi_v(y) = N_{E/K}(y)$, $N_{E/K}(\zeta_{q_1}) = 1$, $E$의 단위근 구조)을 통해 제3.1절(2)의 대수적 진술 전체를 한 줄도 빠짐없이 직접 검증하며 읽을 수 있다.
2. **[제4장 4.1절 명제 4.1(2) 및 제5장 5.1절의 무한 자리 이동 연산](../../main_proof/04_core_theorems_and_closure.md)**:
   - 축소 준동형사상 $\pi_{m_0}$, 자리 이동 $(-\nu)\tau = u(-\nu)\tau$, 그리고 CM 대합 $\bar{x} = c(x)$가 어떻게 에르미트 공간과 가중치 합 $\sum_{\tau \in \Phi_a}\left(\frac{a}{\nu} - \kappa(-\nu\tau)\right)_+$ 위에서 작동하는지 명확히 파악할 수 있다.

다음 단원인 [`02_ideals_splitting_and_class_group.md`](./02_ideals_splitting_and_class_group.md)에서는 방금 세운 수체 $K$와 $E$ 안의 '정수' 세계인 대수적 정수환 $\mathcal{O}_K, \mathcal{O}_E$로 들어가, 소수 $p$의 3가지 분해 법칙, 아이디얼 유군 $\mathrm{Cl}(\mathcal{O}_K)$ 비둘기집 원리, 그리고 근판별식 $\mathrm{rd}_E$와 주기 상수 $\Omega$의 정체를 밝힌다.
