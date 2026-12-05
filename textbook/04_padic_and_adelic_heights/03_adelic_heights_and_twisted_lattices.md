# 03. 아델 높이($\mathrm{ht}$), 공부피($\mathrm{cov}$), 그리고 비틀린 격자 곱 공식

> **상위 목차**: [`textbook/04_padic_and_adelic_heights/`](./README.md) | **이전 단원**: [`02_modules_colength_and_smith_form.md`](./02_modules_colength_and_smith_form.md) | **선수 단원**: [`00_bridge/04`단원](../00_bridge/04_linear_algebra_and_hermitian_spaces.md) | **다음 파트**: [`05_unitary_modular_forms_overview/`](../05_unitary_modular_forms_overview/README.md)

## 단원 개요

이 단원에서는 [`01`단원](./01_padic_numbers_and_valuations.md)의 유리수 곱 공식과 [`02`단원](./02_modules_colength_and_smith_form.md)의 격자 지표 개념을 결합하여, 주증명 [제3장 3.3절](../../main_proof/03_admissible_data_and_lattice_heights.md)의 두 핵심 결과인 **아델 높이 미적분(명제 3.3)** 과 **비틀린 격자 곱 공식(Twisted-lattice product formula, 정리 3.4)** 을 완성한다.

먼저 모든 비-아르키메데스 자리 $\iota \mid \ell$에 걸친 복소수 가족을 단일 공통 승수 $\eta \in \mathbb{C}^\times$로 묶어 측정하는 아델 높이 $\mathrm{ht}(\alpha) \le H$의 정의와 연산 성질을 살펴본다. 이어서 소수 $\ell$마다 서로 다른 비틀림 선형사상 $\Theta_{\xi_\iota}$를 적용해 계산한 그람 행렬식들이 어떻게 단일 상수 $\mathrm{Gram}(1)$로 환산되어 하나의 부등식을 이루는지 3단계 증명을 통해 확인한다.

---

## 1. 아델 높이($\mathrm{ht}$)의 정의와 기본 연산 법칙

### 1.1 공통 승수 $\eta$를 이용한 아델 높이 부등식 $\mathrm{ht}(\alpha) \le H$

[`01`단원 1.2절](./01_padic_numbers_and_valuations.md)의 기호를 따라, 각 소수 $\ell$과 체 동형사상 $\iota : \mathbb{C} \xrightarrow{\sim} \overline{\mathbb{Q}}_\ell$ ($\iota \mid \ell$)에 대하여 $\|x\|_\iota = \|\iota(x)\|_{\overline{\mathbb{Q}}_\ell}$ 및 $\mathcal{O}_\iota = \{z \in \mathbb{C} : \|z\|_\iota \le 1\}$이라 쓰자.
주증명 제3.3절과 제7장에서는 단일 숫자뿐 아니라, 각 자리 $\iota \mid \ell$마다 복소수 $\alpha_\iota \in \mathbb{C}$가 하나씩 지정된 가족(Family) $\alpha = (\alpha_\iota)_{\iota \mid \ell}$의 전체적인 $\ell$-진 크기(분모 손실 또는 가분성 이득)를 하나의 실수 $H \in \mathbb{R}$로 상계해야 한다. 이를 위해 도입하는 개념이 **아델 높이(Adelic height)** 부등식이다.

**정의 (아델 높이 상계 $\mathrm{ht}(\alpha) \le H$)**
자리 $\iota \mid \ell$들로 색인된 복소수 가족 $\alpha = (\alpha_\iota)$와 실수 $H \in \mathbb{R}$가 주어졌다고 하자. 만약 다음 세 조건을 동시에 만족하는 **$\iota$에 무관한 공통 비영 승수(Common nonzero multiplier)** $\eta \in \mathbb{C}^\times$, 실수 $r_0 \in \mathbb{R}$, 그리고 비음수 함수 $h : \mathbb{N} \to \mathbb{R}_{\ge 0}$가 존재할 때 **$\mathrm{ht}(\alpha) \le H$** 라 표기한다.
1. **승수의 아르키메데스 상계**: 모든 복소 자기동형사상 $\sigma \in \mathrm{Aut}(\mathbb{C})$에 대하여 $|\sigma(\eta)| \le e^{r_0}$이다.
2. **곱의 비-아르키메데스 상계**: 모든 소수 $\ell$과 모든 자리 $\iota \mid \ell$에 대하여 $\|\eta \alpha_\iota\|_\iota \le \ell^{h(\ell)}$이다.
3. **총 비용 상계**: 모든 유한 소수 집합 $T$에 대하여
   $$
   r_0 + \sum_{\ell \in T} h(\ell)\log \ell \le H
   $$
   가 성립한다.

*(표기 약속: 단일 복소수 $z \in \mathbb{C}$에 대하여 $\mathrm{ht}(z) \le H$라 쓰는 것은 모든 $\iota \mid \ell$에서 $\alpha_\iota = z$인 상수 가족에 대한 약칭이다.)*

정의에서 공통 승수 $\eta \in \mathbb{C}^\times$와 비음수 함수 $h(\ell) \ge 0$가 어떻게 맞물려 작동하는지 세 가지 간단한 예시로 확인해 보자(아래 **그림 3.1(a)** 참고).

1. **분모가 있는 유리수 상수 $\alpha = \frac{1}{5}$ ($\mathrm{ht}(1/5) \le \log 5$)**:
   - 방법 A ($\eta = 1$ 선택): $|\sigma(1)| = 1 = e^0$이므로 $r_0 = 0$이다. 비-아르키메데스 쪽에서는 $\ell = 5$일 때 $\|1/5\|_\iota = |1/5|_5 = 5^1$이므로 $h(5) = 1$, $\ell \neq 5$일 때 $\|1/5\|_\iota = 1 = \ell^0$이므로 $h(\ell) = 0$으로 잡으면 조건을 만족하고 총합은 $0 + 1 \cdot \log 5 = \log 5$이다.
   - 방법 B ($\eta = 5$로 분모 제거): 모든 $\sigma \in \mathrm{Aut}(\mathbb{C})$에서 $|\sigma(5)| = 5 = e^{\log 5}$이므로 $r_0 = \log 5$를 지불하는 대신, 모든 소수에서 $\|\eta \alpha\|_\iota = \|5 \cdot (1/5)\|_\iota = \|1\|_\iota = 1$이 되어 $h \equiv 0$으로 둘 수 있다. 총합은 역시 $\log 5 + 0 = \log 5$이다.
2. **소인수로 나누어떨어지는 정수 상수 $\alpha = 5$ (음수 아델 높이 $\mathrm{ht}(5) \le -\log 5$)**:
   함수 $h(\ell)$은 정의상 $0$ 이상의 값만 가질 수 있으므로($h(\ell) \ge 0$), 만약 $\eta = 1$을 고집하면 $\|5\|_\iota = 5^{-1} \le 5^0$에서 $h(5) = 0$으로 둘 수밖에 없어 $5$로 나누어떨어진다는 이득이 $H$에 반영되지 않는다.
   이때 **공통 승수로 역수 $\eta = \frac{1}{5}$을 택해 보자.** 모든 $\sigma \in \mathrm{Aut}(\mathbb{C})$는 유리수를 고정하므로 $|\sigma(1/5)| = \frac{1}{5} = e^{-\log 5}$가 되어 **$r_0 = -\log 5 < 0$** 으로 음수 값을 얻는다. 동시에 모든 소수 $\ell$과 $\iota \mid \ell$에서 $\|\eta\alpha\|_\iota = \|(1/5) \cdot 5\|_\iota = \|1\|_\iota = 1 = \ell^0$이므로 여전히 $h \equiv 0$이 성립한다. 따라서 총합은
   $$
   r_0 + \sum_{\ell \in T} h(\ell)\log \ell = -\log 5 + 0 = -\log 5
   $$
   가 되어 **$\mathrm{ht}(5) \le -\log 5$** 를 얻는다. 이처럼 공통 승수 $\eta$는 모든 소수 자리에서 동시에 확보된 가분성 여유분을 아르키메데스 지수 $r_0$의 음수 값으로 환전해 주는 매개체 역할을 한다.
3. **자리마다 값이 달라지는 가족 $\alpha = (\alpha_\iota)$**:
   예를 들어 $\ell = 2$ 위의 자리에서는 $\alpha_\iota = \frac{1}{2}$, $\ell = 3$ 위의 자리에서는 $\alpha_\iota = \frac{1}{3}$, 나머지 소수 자리에서는 $\alpha_\iota = 1$인 가족은 단일 상수가 아니지만, $\eta = 1$ ($r_0 = 0$, $h(2) = 1$, $h(3) = 1$, 그 외 $h(\ell) = 0$)을 통해 $\mathrm{ht}(\alpha) \le \log 2 + \log 3 = \log 6$으로 측정할 수 있다.

### 1.2 아델 높이의 연산 성질과 유리수 곱 공식 하계 (명제 3.3(1))

이제 아델 높이가 곱셈에 대해 덧셈적으로 행동하며, [`01`단원](./01_padic_numbers_and_valuations.md)의 유리수 곱 공식 덕분에 상수 가족에 대해 아래쪽 경계를 제공함을 증명하자.

**정리 3.1 (아델 높이 미적분과 곱 공식 하계 — 주증명 명제 3.3(1))**
1. **곱셈 덧셈성과 거듭제곱**: $\mathrm{ht}(\alpha) \le H$이고 $\mathrm{ht}(\beta) \le H'$이면, 점별 곱 가족 $\alpha\beta := (\alpha_\iota \beta_\iota)$에 대하여 $\mathrm{ht}(\alpha\beta) \le H + H'$이다. 귀납적으로 임의의 자연수 $n \ge 1$에 대하여 $\mathrm{ht}(\alpha^n) \le nH$이다($n = 0$일 때도 $\eta = 1, r_0 = 0, h \equiv 0$에 의해 $\mathrm{ht}(1) \le 0$이 성립한다).
2. **상수의 역수 높이**: $0$이 아닌 복소수 상수 $z \in \mathbb{C}^\times$가 모든 $\sigma \in \mathrm{Aut}(\mathbb{C})$에서 $|\sigma(z)| \le e^{c'}$을 만족하면, $\mathrm{ht}(z^{-1}) \le c'$이다.
3. **유리수 곱 공식에 의한 하계**:
   - **(i)** 상수 가족 $1$에 대하여 $\mathrm{ht}(1) \le c$이면 반드시 $c \ge 0$이다.
   - **(ii)** 상수 $z \in \mathbb{C}^\times$가 $\mathrm{ht}(z) \le c$이고 모든 $\sigma \in \mathrm{Aut}(\mathbb{C})$에서 $|\sigma(z)| \le e^{c'}$을 만족하면, 반드시 $-c \le c'$ (즉 $0 \le c + c'$)이다.

**증명.**
(1) $\mathrm{ht}(\alpha) \le H$를 보증하는 데이터를 $(\eta, r_0, h)$, $\mathrm{ht}(\beta) \le H'$를 보증하는 데이터를 $(\eta', r'_0, h')$이라 하자. 새로운 승수를 $\eta'' := \eta\eta' \in \mathbb{C}^\times$로 놓고 $r''_0 := r_0 + r'_0$, $h''(\ell) := h(\ell) + h'(\ell) \ge 0$으로 정의하자.
- 모든 $\sigma \in \mathrm{Aut}(\mathbb{C})$는 곱셈을 보존하므로 $|\sigma(\eta\eta')| = |\sigma(\eta)| \cdot |\sigma(\eta')| \le e^{r_0} e^{r'_0} = e^{r''_0}$이다.
- 모든 $\iota \mid \ell$에서 $\|\eta''(\alpha_\iota \beta_\iota)\|_\iota = \|\eta\alpha_\iota\|_\iota \cdot \|\eta'\beta_\iota\|_\iota \le \ell^{h(\ell)} \ell^{h'(\ell)} = \ell^{h''(\ell)}$이다.
- 임의의 유한 소수 집합 $T$에서 $r''_0 + \sum_{\ell \in T} h''(\ell)\log \ell = \big(r_0 + \sum_{\ell \in T} h(\ell)\log \ell\big) + \big(r'_0 + \sum_{\ell \in T} h'(\ell)\log \ell\big) \le H + H'$이다.

따라서 $\mathrm{ht}(\alpha\beta) \le H + H'$가 성립하며, 같은 가족을 $n$번 곱하면 $\mathrm{ht}(\alpha^n) \le nH$를 얻는다.

(2) 상수 가족 $\alpha_\iota = z^{-1}$에 대하여 공통 승수를 $\eta := z \in \mathbb{C}^\times$로 택하고 $r_0 := c'$, $h \equiv 0$으로 놓자. 가정에 의해 모든 $\sigma \in \mathrm{Aut}(\mathbb{C})$에서 $|\sigma(\eta)| = |\sigma(z)| \le e^{c'} = e^{r_0}$이고, 모든 $\iota \mid \ell$에서 $\|\eta z^{-1}\|_\iota = \|1\|_\iota = 1 = \ell^0$이며, 임의의 유한 소수 집합 $T$에서 $r_0 + 0 = c'$이므로 정의에 의해 $\mathrm{ht}(z^{-1}) \le c'$이다.

(3)-(i) $\mathrm{ht}(1) \le c$가 $(\eta, r_0, h)$에 의해 보증된다고 하자. 여기서 $\alpha_\iota = 1$이므로 둘째 조건은 모든 소수 $\ell$과 모든 $\iota \mid \ell$에서 $\|\eta\|_\iota \le \ell^{h(\ell)}$임을 뜻한다.
특히 $\ell = 2$ 위의 모든 체 동형사상 $\iota \mid 2$에서 $\|\eta\|_\iota \le 2^{h(2)}$로 유계이므로, [`01`단원 정리 1.5(1)](./01_padic_numbers_and_valuations.md)에 의해 $\eta$는 반드시 대수적 수($\eta \in \overline{\mathbb{Q}}^\times$)이다.
이제 유한 확장 수체 $F := \mathbb{Q}(\eta)$ (확장 차수 $n := [F : \mathbb{Q}] \ge 1$)의 유리수 체 노름 $q := N_{F/\mathbb{Q}}(\eta) \in \mathbb{Q}^\times$를 생각하자. [`01`단원 정리 1.5(2)](./01_padic_numbers_and_valuations.md)에 의해

$$
\log |q| \le n r_0 \qquad \text{및} \qquad \log |q|_\ell \le n h(\ell)\log \ell \quad (\forall \text{ 소수 } \ell)
$$

이 성립한다. 기약분수 $q = q_{\mathrm{num}} / q_{\mathrm{den}}$에 대하여 $M := |q_{\mathrm{num}}| + q_{\mathrm{den}} + 1$로 잡고 유한 소수 집합 $T := \{\ell \text{ 소수} : \ell < M\}$을 택하자. [`01`단원 정리 1.4(유리수 로그 곱 공식)](./01_padic_numbers_and_valuations.md)와 셋째 조건을 차례로 대입하면

$$
0 = \log |q| + \sum_{\ell < M} \log |q|_\ell \le n\left(r_0 + \sum_{\ell \in T} h(\ell)\log \ell\right) \le n c
$$

이다. 양변을 $n \ge 1$로 나누면 $c \ge 0$을 얻는다.

(3)-(ii) 상수 $z \in \mathbb{C}^\times$에 대하여 가정 $\mathrm{ht}(z) \le c$와 (2)에서 얻은 $\mathrm{ht}(z^{-1}) \le c'$에 (1)의 곱셈 덧셈성을 적용하면 $\mathrm{ht}(1) = \mathrm{ht}(z \cdot z^{-1}) \le c + c'$이다. 여기에 (3)-(i)을 적용하면 $c + c' \ge 0$, 즉 $-c \le c'$가 성립한다. $\square$

---

## 2. 비틀린 격자($T$-Twisted Lattice)와 비틀린 격자 곱 공식

### 2.1 왜 자리마다 사상을 바꾸어 끼우는 '비틀린 격자'가 필요한가

유한차원 복소 내적공간 $V$ 안에 선형독립인 벡터들의 기저 $w = (w_1, \dots, w_d)$가 놓여 있다고 하자. 만약 단일 선형사상 $\Theta_1 : V \to S(1)$과 단일 적분 격자 $\Lambda_{1, \iota}$만 사용하여 모든 소수에서 그람 행렬식 $\mathrm{Gram}(1) = \det(\langle \Theta_1 w_i, \Theta_1 w_k \rangle_{\mathbb{C}})$의 크기가 $\|\mathrm{Gram}(1)\|_\iota \le 1$임을 확인한다면, 정리 3.1(3)(ii)가 주는 결론은 $\mathrm{ht}(\mathrm{Gram}(1)) \le 0 \implies \max_\sigma \log|\sigma(\mathrm{Gram}(1))| \ge 0$, 즉 로그 공부피가 $0$ 이상이라는 기본 하계에 그친다.

그러나 주증명 제4장과 제7장에서 목표 공간 $V_Y$의 적분 기저에 대해 얻어야 하는 하계는 $0$이 아니라 큰 양수인 **$d_T(\mathcal{M} - 3\mathcal{L})$** 이다. 이 크기를 끌어내기 위해 주증명은 비틀림 첨자 집합 $T$($1 \in T$)에 속하는 여러 개의 단사 선형사상 $\Theta_\xi : V \to S(\xi)$를 함께 준비한다.
- 아르키메데스 자리($\sigma \in \mathrm{Aut}(\mathbb{C})$)에서는 기준 사상 $\Theta_1$ 하나로 벡터들의 부피 $\mathrm{Gram}(1)$을 잰다.
- 반면 비-아르키메데스 자리 $\iota \mid \ell$에서는 그 소수 $\ell$에서 허용되면서도 사상 자체의 부피 확대율 $Z(\xi_\iota) := \det(\Theta_{\xi_\iota}^* \Theta_{\xi_\iota})$가 $\ell$-진적으로 크게 불어나는(즉 비율 $Z(1)/Z(\xi_\iota)$가 $\ell$의 높은 거듭제곱으로 나누어떨어지는) 맞춤형 비틀림 $\xi_\iota \in T$로 사상을 바꾸어 측정한다.

자리 $\iota$마다 서로 다른 사상 $\Theta_{\xi_\iota}$의 그람 행렬식 $\mathrm{Gram}(\xi_\iota)$를 재었음에도 이들을 다시 하나로 합칠 수 있는 이유는 [`00_bridge/04`단원 정리 4.4](../00_bridge/04_linear_algebra_and_hermitian_spaces.md)의 선형사상 합성 그람 행렬식 공식

$$
\mathrm{Gram}(\xi) = \det\big(\langle \Theta_\xi w_i, \Theta_\xi w_k \rangle_{\mathbb{C}}\big) = \det(\Theta_\xi^* \Theta_\xi)\det\big(\langle w_i, w_k \rangle_V\big) = Z(\xi)\det\big(\langle w_i, w_k \rangle_V\big)
$$

에 있다. 우변의 $\det(\langle w_i, w_k \rangle_V)$는 출발 공간 $V$ 위의 기저 내적 행렬식으로서 비틀림 $\xi$에 전혀 의존하지 않는다. 따라서 $\xi = 1$일 때의 식과 $\xi = \xi_\iota$일 때의 식을 나누면 $\det(\langle w_i, w_k \rangle_V)$가 소거되어, 자리마다 달랐던 $\mathrm{Gram}(\xi_\iota) \cdot \frac{Z(1)}{Z(\xi_\iota)}$의 값이 항상 $\iota$에 무관한 단일 복소 상수 $\mathrm{Gram}(1)$과 같아진다. 이 상수 $\mathrm{Gram}(1)$에 정리 3.1(3)(ii)를 적용하는 것이 비틀린 격자 곱 공식의 핵심 구조이다.

### 2.2 $T$-비틀린 격자의 공리계와 공부피 상계 (명제 3.3(2))

주증명 제3.3절에서 사용하는 $T$-비틀린 격자의 정확한 정의와 세 가지 측정치를 정리하자.

**정의 ($T$-비틀린 격자와 적분 벡터, 지표 $\mathrm{ind}$, 공부피 $\mathrm{cov}$)**
유한차원 복소 내적공간 $V$와 항등원 $1$을 포함하는 비틀림 첨자 집합 $T$가 주어졌을 때, $V$ 위의 **$T$-비틀린 격자($T$-twisted lattice)** 는 다음 데이터로 이루어진다.
1. **비틀림 선형사상과 적분 내적 공리**: 각 $\xi \in T$마다 복소 내적공간 $S(\xi)$로 가는 복소 선형사상 $\Theta_\xi : V \to_{\mathbb{C}} S(\xi)$, 각 소수 $\ell$에서 어떤 $\xi \in T$가 허용되는지 정하는 허용 관계(Admissibility relation), 그리고 각 자리 $\iota \mid \ell$마다 주어진 $\mathcal{O}_\iota$-부분가군 $\Lambda_{\xi, \iota} \subseteq S(\xi)$로서, $\xi$가 소수 $\ell$에서 허용될 때마다 모든 $\varphi \in \Lambda_{\xi, \bar{\iota}}$와 $\varphi' \in \Lambda_{\xi, \iota}$에 대하여
   $$
   \big\|\langle \varphi, \varphi' \rangle_{\mathbb{C}}\big\|_\iota \le 1
   $$
   을 만족한다.
   *(참고: 복소 에르미트 내적 $\langle \varphi, \varphi' \rangle_{\mathbb{C}}$는 첫째 인자에 대해 켤레 선형($\langle c\varphi, \varphi' \rangle = \bar{c}\langle \varphi, \varphi' \rangle$)이고 둘째 인자에 대해 선형이다. 만약 스칼라 $c \in \mathcal{O}_{\bar{\iota}}$이면 $\|\bar{c}\|_\iota = \|\iota(\bar{c})\|_{\overline{\mathbb{Q}}_\ell} = \|\bar{\iota}(c)\|_{\overline{\mathbb{Q}}_\ell} = \|c\|_{\bar{\iota}} \le 1$이어서 $\bar{c} \in \mathcal{O}_\iota$가 되므로, 첫째 인자를 켤레 격자 $\Lambda_{\xi, \bar{\iota}}$에서 뽑고 둘째 인자를 $\Lambda_{\xi, \iota}$에서 뽑아야 스칼라 곱과 내적의 적분성이 자연스럽게 양립한다.)*
2. **자명한 공간 $S(1)$의 유리수 내적 행렬**: $S(1)$ 위에 주어진 복소 선형 좌표 사상 $\mathrm{coord} : S(1) \to \mathbb{C}^{d_0}$와 **양정부호 유리수 행렬** $G_0 \in M_{d_0}(\mathbb{Q})$로서, 모든 $\varphi, \varphi' \in S(1)$에 대하여 $\langle \varphi, \varphi' \rangle_{\mathbb{C}} = (\mathrm{coord}\,\varphi)^* G_0 (\mathrm{coord}\,\varphi')$를 만족한다.

이 구조 위에서 **비틀린 부피(Twisted volume)** 를 $Z(\xi) := \det(\Theta_\xi^* \Theta_\xi)$로 놓고 다음 세 개념을 정의한다.
- **적분 벡터 공간**: 각 $\iota \mid \ell$에 대하여, $\ell$에서 허용되는 모든 비틀림 아래 격자에 들어가는 원소들의 $\mathcal{O}_\iota$-부분가군을
  $$
  V^{\mathrm{int}}(\iota) := \big\{y \in V \;\big|\; \ell\text{에서 허용되는 모든 }\xi \in T\text{에 대하여 } \Theta_\xi(y) \in \Lambda_{\xi, \iota}\big\}
  $$
  라 한다.
- **로그 지표 상계 $\mathrm{ind}(y) \le \delta$**: 벡터 튜플 $y = (y_1, \dots, y_n) \in V^n$과 실수 $\delta \in \mathbb{R}$에 대하여, 모든 유한 소수 집합 $U$에서 $\sum_{\ell \in U} e(\ell)\log \ell \le \delta$를 만족하는 비음수 함수 $e : \mathbb{N} \to \mathbb{R}_{\ge 0}$가 존재하고, 모든 $\iota \mid \ell$마다 행렬 $u \in M_{n \times n}(\mathcal{O}_\iota)$가 존재하여
  $$
  \|\det u\|_\iota \ge \ell^{-e(\ell)} \qquad \text{및} \qquad \sum_{k=1}^{n} u_{ik} y_k \in V^{\mathrm{int}}(\iota) \quad (\forall i \in \{1, \dots, n\})
  $$
  을 만족할 때 $\mathrm{ind}(y) \le \delta$라 쓴다.
- **켤레 노름과 공부피 상계 $\mathrm{cov}(y) \le c$**: 각 $\sigma \in \mathrm{Aut}(\mathbb{C})$에 대하여 $\mathrm{coord}_\sigma(v) := \sigma \circ \mathrm{coord}(\Theta_1 v) \in \mathbb{C}^{d_0}$라 놓고, 켤레 노름 제곱을 $\|\Theta_1 v\|_\sigma^2 := \mathrm{Re}\big(\mathrm{coord}_\sigma(v)^* G_0 \mathrm{coord}_\sigma(v)\big) = \mathrm{coord}_\sigma(v)^* G_0 \mathrm{coord}_\sigma(v) \ge 0$으로 정의한다. 모든 $\sigma \in \mathrm{Aut}(\mathbb{C})$에 대하여
  $$
  \Big|\det\big(\mathrm{coord}_\sigma(y_i)^* G_0 \mathrm{coord}_\sigma(y_k)\big)_{1 \le i, k \le n}\Big| \le e^c
  $$
  가 성립할 때 $\mathrm{cov}(y) \le c$라 표기한다.

아르키메데스 공부피 $\mathrm{cov}$가 만족하는 행렬식 부등식들은 이미 [`00_bridge/04`단원 3.5절](../00_bridge/04_linear_algebra_and_hermitian_spaces.md)에서 증명하였으므로, 여기서 정리 형태로 간결히 확인해 두자.

**정리 3.2 (아다마르·피셔 공부피 상계와 켤레 쌍대성 — 주증명 명제 3.3(2))** *(상세 증명은 [`00_bridge/04`단원 3.5절](../00_bridge/04_linear_algebra_and_hermitian_spaces.md) 및 [`appendix/02` 아다마르·피셔 부등식 문서](../../appendix/02_algebra_and_geometry_theorems/hadamard_and_fischer_inequalities.md) 참고)*
1. $\sigma \in \mathrm{Aut}(\mathbb{C})$에 대하여 $\sigma'(z) := \overline{\sigma(\bar{z})} \in \mathrm{Aut}(\mathbb{C})$라 놓으면, 유리수 행렬 $G_0$는 $\sigma(G_0) = G_0$이므로 모든 $v, w \in V$에 대해 $\sigma\big(\langle \Theta_1 v, \Theta_1 w \rangle_{\mathbb{C}}\big) = \mathrm{coord}_{\sigma'}(v)^* G_0 \mathrm{coord}_\sigma(w)$이다.
2. 만약 $\mathrm{cov}(y) \le c$이면, $\sigma'$와 $\sigma$ 양쪽에 가정을 적용하고 외거듭제곱 코시-슈바르츠 부등식 $|\det(X^* G_0 Y)|^2 \le \det(X^* G_0 X)\det(Y^* G_0 Y)$를 써서 모든 $\sigma \in \mathrm{Aut}(\mathbb{C})$에 대해 $\big|\sigma\big(\det(\langle \Theta_1 y_i, \Theta_1 y_k \rangle_{\mathbb{C}})\big)\big| \le e^c$를 얻는다.
3. 만약 $z = (z_1, \dots, z_{n'}) \in V^{n'}$이 모든 $i$와 $\sigma \in \mathrm{Aut}(\mathbb{C})$에 대해 $\|\Theta_1 z_i\|_\sigma^2 \le e^h$를 만족하면 아다마르 부등식에 의해 $\mathrm{cov}(z) \le n'h$이며, 이를 $\mathrm{cov}(y) \le c$와 결합하면 블록 양반정부호 피셔 부등식 $\det\begin{pmatrix} A & B \\ B^* & D \end{pmatrix} \le \det(A)\det(D)$에 의해 합친 튜플 $(y, z)$에 대해 $\mathrm{cov}(y, z) \le c + n'h$가 성립한다.

![아델 높이의 공통 승수 환전 원리와 비틀린 격자 곱 공식의 구조](../../img/04_padic_and_adelic_heights/03_adelic_height_and_twisted_lattice.png)

> **그림 3.1**: (a) 아델 높이 $\mathrm{ht}(\alpha) \le H$에서 공통 승수 $\eta$의 역할: $\alpha = 1/5$의 분모 비용 $+\log 5$와 반대로, 정수로 나누어떨어지는 $\alpha = 5$에서는 역수 승수 $\eta = 1/5$ ($r_0 = -\log 5$, $h \equiv 0$)을 곱해 음수 높이 $-\log 5$를 얻는다. (b) 비틀린 격자 곱 공식(정리 3.3 / 주증명 정리 3.4)의 3단계 흐름: 각 자리 $\iota \mid \ell$의 허용 비틀림 $\Theta_{\xi_\iota}$와 켤레 쌍 $(v', v)$ 적분성 평가가 고정 상수 $\mathrm{Gram}(1) \neq 0$에서 아르키메데스 공부피 상계와 결합된다.

### 2.3 비틀린 격자 곱 공식(정리 3.4)의 진술과 3단계 증명

주증명 제6장(정리 B)에서 구성하는 짧은 벡터들의 선형독립 튜플 $y = (y_1, \dots, y_n)$은 목표 공간 전체 차원 $d_T$의 $100\%$가 아니라 $\left(1 - \frac{4}{b^2}\right)d_T$ 이상을 덮는다. 따라서 선형사상 합성 그람 행렬식 공식을 쓰려면 남는 작은 여차원 $n' = d_T - n \le \frac{4}{b^2}d_T$만큼 보조 벡터 $z = (z_1, \dots, z_{n'})$을 보충하여 전체 공간 $V$의 완비 기저 $w = (y, z)$를 만들어야 한다. 정리 3.4는 이 완비 기저 구성을 반영하여 다음과 같이 정식화된다.

**정리 3.3 (비틀린 격자 곱 공식 — 주증명 정리 3.4)**
유한차원 복소 내적공간 $V$ 위에, 모든 $\xi \in T$에 대하여 $\Theta_\xi$가 **단사(Injective)** 인 $T$-비틀린 격자가 주어졌다고 하자. $w = (y_1, \dots, y_n, z_1, \dots, z_{n'})$을 $V$의 기저라 하자($\dim_{\mathbb{C}} V = n + n'$). 각 자리 $\iota \mid \ell$마다 소수 $\ell$에서 허용되는 비틀림 $\xi_\iota \in T$가 하나씩 주어지고 함수 $\gamma : T \to \mathbb{C}^\times$가 주어졌을 때, 다음 네 가정이 성립한다고 하자.
1. **주 기저 $y$의 공부피 및 지표 상계**: $\mathrm{cov}(y) \le c$ 및 $\mathrm{ind}(y) \le \delta$;
2. **보조 기저 $z$의 스칼라 적분성**: 모든 $i \in \{1, \dots, n'\}$, 모든 자리 $\iota \mid \ell$, 그리고 $\ell$에서 허용되는 모든 $\xi \in T$에 대하여 $\gamma(\xi)\Theta_\xi(z_i) \in \Lambda_{\xi, \iota}$;
3. **보조 기저 $z$의 아르키메데스 길이 상계**: 모든 $i \in \{1, \dots, n'\}$와 모든 $\sigma \in \mathrm{Aut}(\mathbb{C})$에 대하여 $\|\Theta_1 z_i\|_\sigma^2 \le e^{b_{\mathrm{short}}}$;
4. **보조 분모와 부피 비의 아델 높이 상계**:
   $$
   \mathrm{ht}\big(\iota \mapsto |\gamma(\xi_\iota)|^{-2}\big) \le b_{\mathrm{denom}}, \qquad \mathrm{ht}\big(\iota \mapsto Z(1) / Z(\xi_\iota)\big) \le b_{\mathrm{vol}}.
   $$

그러면 다음 **비틀린 격자 곱 부등식** 이 성립한다.

$$
0 \le c + 2\delta + n'\big(b_{\mathrm{short}} + b_{\mathrm{denom}}\big) + b_{\mathrm{vol}}
$$

**증명.**
**Step 1 (그람 행렬식 인수분해와 자리별 항등식).**
각 $\xi \in T$에 대하여 기저 $w = (w_1, \dots, w_{n+n'})$의 상이 이루는 그람 행렬식을 $\mathrm{Gram}(\xi) := \det\big(\langle \Theta_\xi w_i, \Theta_\xi w_k \rangle_{\mathbb{C}}\big)_{1 \le i, k \le n+n'}$이라 놓자. $w$가 $V$의 기저이므로 선형사상 합성 그람 행렬식 공식([`00_bridge/04`단원 정리 4.4](../00_bridge/04_linear_algebra_and_hermitian_spaces.md))에 의해

$$
\mathrm{Gram}(\xi) = Z(\xi)\det\big(\langle w_i, w_k \rangle_V\big)
$$

이다. 모든 $\Theta_\xi$가 단사이므로 $\Theta_\xi w_1, \dots, \Theta_\xi w_{n+n'}$ 역시 선형독립이고, 양정부호 내적 위에서 $Z(\xi) > 0$ ($Z(\xi) \neq 0$) 및 $\mathrm{Gram}(1) > 0$ ($\mathrm{Gram}(1) \neq 0$)이다. 따라서 $\det(\langle w_i, w_k \rangle_V) = \mathrm{Gram}(\xi_\iota) / Z(\xi_\iota)$를 $\mathrm{Gram}(1) = Z(1)\det(\langle w_i, w_k \rangle_V)$에 대입하고 양수 $|\gamma(\xi_\iota)|^{2n'} \neq 0$을 곱했다 나누면, 모든 자리 $\iota \mid \ell$에 대하여 좌변이 $\iota$에 무관한 상수 $\mathrm{Gram}(1)$인 항등식을 얻는다.

$$
\mathrm{Gram}(1) = \Big(|\gamma(\xi_\iota)|^{2n'}\mathrm{Gram}(\xi_\iota)\Big) \cdot \Big(|\gamma(\xi_\iota)|^{-2}\Big)^{n'} \cdot \frac{Z(1)}{Z(\xi_\iota)}
$$

**Step 2 (비틀린 그람 행렬식의 아델 높이 상계 $2\delta$ 도출).**
하나의 소수 $\ell$과 자리 $\iota \mid \ell$을 고정하고 $\xi := \xi_\iota$라 쓰자(가정에 의해 $\xi$는 $\ell$에서 허용된다). 가정 (1)의 $\mathrm{ind}(y) \le \delta$에 의해, 모든 유한 소수 집합 $U$에서 $\sum_{\ell \in U} e(\ell)\log \ell \le \delta$를 만족하는 비음수 함수 $e : \mathbb{N} \to \mathbb{R}_{\ge 0}$를 택한다. 그리고 같은 소수 $\ell$ 위에 놓인 두 자리 $\iota \mid \ell$과 $\bar{\iota} \mid \ell$에 각각 지표 조건을 적용하여:
- $\|\det u\|_\iota \ge \ell^{-e(\ell)}$이고 각 $i \in \{1, \dots, n\}$에 대해 $\sum_{k=1}^n u_{ik} y_k \in V^{\mathrm{int}}(\iota)$인 행렬 $u \in M_{n \times n}(\mathcal{O}_\iota)$,
- $\|\det u'\|_{\bar{\iota}} \ge \ell^{-e(\ell)}$이고 각 $i \in \{1, \dots, n\}$에 대해 $\sum_{k=1}^n u'_{ik} y_k \in V^{\mathrm{int}}(\bar{\iota})$인 행렬 $u' \in M_{n \times n}(\mathcal{O}_{\bar{\iota}})$

를 각각 선택한다. 이제 완비 기저 $w = (y, z)$에 맞추어 $(n + n') \times (n + n')$ 블록 대각행렬 두 개를 조립한다.

$$
v := \mathrm{diag}\big(u,\, \gamma(\xi)I_{n'}\big), \qquad v' := \mathrm{diag}\big(u',\, \gamma(\xi)I_{n'}\big)
$$

변환된 벡터들을 $\tilde{w}_a := \sum_{b=1}^{n+n'} v_{ab}\Theta_\xi(w_b)$ 및 $\tilde{w}'_a := \sum_{b=1}^{n+n'} v'_{ab}\Theta_\xi(w_b)$ ($1 \le a \le n + n'$)라 하자.
- 처음 $n$개 번호($1 \le a \le n$)에서는 $\tilde{w}_a = \Theta_\xi\big(\sum_{k=1}^n u_{ak} y_k\big) \in \Theta_\xi(V^{\mathrm{int}}(\iota)) \subseteq \Lambda_{\xi, \iota}$이고, 마찬가지로 $\tilde{w}'_a \in \Lambda_{\xi, \bar{\iota}}$이다($\xi$가 $\ell$에서 허용되므로).
- 뒤의 $n'$개 번호($a = n + i$, $1 \le i \le n'$)에서는 가정 (2)에 의해 $\tilde{w}_{n+i} = \gamma(\xi)\Theta_\xi(z_i) \in \Lambda_{\xi, \iota}$이고, 가정 (2)를 자리 $\bar{\iota} \mid \ell$에도 적용하면 $\tilde{w}'_{n+i} = \gamma(\xi)\Theta_\xi(z_i) \in \Lambda_{\xi, \bar{\iota}}$이다.

따라서 모든 $a, c \in \{1, \dots, n + n'\}$에 대하여 $\tilde{w}'_a \in \Lambda_{\xi, \bar{\iota}}$이고 $\tilde{w}_c \in \Lambda_{\xi, \iota}$이므로, 적분 내적 공리에 의해 내적 행렬 $B = (B_{ac})$ ($B_{ac} := \langle \tilde{w}'_a, \tilde{w}_c \rangle_{\mathbb{C}}$)의 모든 성분은 $\|B_{ac}\|_\iota \le 1$, 즉 $B \in M_{n+n'}(\mathcal{O}_\iota)$를 만족한다.
한편 에르미트 내적의 좌-켤레 선형성과 우-선형성에 의해 $M_\xi := \big(\langle \Theta_\xi w_b, \Theta_\xi w_d \rangle_{\mathbb{C}}\big)$ ($\det M_\xi = \mathrm{Gram}(\xi)$)라 쓰면

$$
B_{ac} = \left\langle \sum_{b=1}^{n+n'} v'_{ab}\Theta_\xi(w_b),\; \sum_{d=1}^{n+n'} v_{cd}\Theta_\xi(w_d) \right\rangle_{\mathbb{C}} = \sum_{b=1}^{n+n'} \sum_{d=1}^{n+n'} \overline{v'_{ab}} (M_\xi)_{bd} v_{cd} = (\overline{v'} M_\xi v^\top)_{ac}
$$

이므로 $\det B = \overline{\det v'} \cdot \mathrm{Gram}(\xi) \cdot \det v$이다. 여기에 [`01`단원 정리 1.2(2)(초거리 행렬식 상계)](./01_padic_numbers_and_valuations.md)와 등식 $\|\overline{\det v'}\|_\iota = \|\det v'\|_{\bar{\iota}}$를 적용하면

$$
\|\det v'\|_{\bar{\iota}} \cdot \|\mathrm{Gram}(\xi)\|_\iota \cdot \|\det v\|_\iota = \|\det B\|_\iota \le 1
$$

을 얻는다.
이제 블록 대각행렬의 행렬식 $\det v = (\det u)\gamma(\xi)^{n'}$ 및 $\det v' = (\det u')\gamma(\xi)^{n'}$을 대입하자. $\beta := e(\ell)\log \ell \ge 0$으로 놓으면 $\|\det u\|_\iota \ge \ell^{-e(\ell)} = e^{-\beta}$이고 $\|\det u'\|_{\bar{\iota}} \ge e^{-\beta}$이므로, $\|\det v\|_\iota \ge e^{-\beta}\|\gamma(\xi)\|_\iota^{n'}$ 및 $\|\det v'\|_{\bar{\iota}} \ge e^{-\beta}\|\gamma(\xi)\|_{\bar{\iota}}^{n'}$이다. 또한 $|\gamma(\xi)|^2 = \overline{\gamma(\xi)}\gamma(\xi)$이므로 $\|\gamma(\xi)\|_{\bar{\iota}}\|\gamma(\xi)\|_\iota = \|\iota(\overline{\gamma(\xi)}\gamma(\xi))\|_{\overline{\mathbb{Q}}_\ell} = \big\||\gamma(\xi)|^2\big\|_\iota$이다. 이를 모으면

$$
\begin{aligned}
\big\||\gamma(\xi)|^{2n'}\mathrm{Gram}(\xi)\big\|_\iota
&= \big(\|\gamma(\xi)\|_{\bar{\iota}}^{n'} \|\gamma(\xi)\|_\iota^{n'}\big)\|\mathrm{Gram}(\xi)\|_\iota \\
&= e^{2\beta}\big(e^{-\beta}\|\gamma(\xi)\|_{\bar{\iota}}^{n'}\big)\|\mathrm{Gram}(\xi)\|_\iota \big(e^{-\beta}\|\gamma(\xi)\|_\iota^{n'}\big) \\
&\le e^{2\beta}\|\det v'\|_{\bar{\iota}} \cdot \|\mathrm{Gram}(\xi)\|_\iota \cdot \|\det v\|_\iota \le e^{2\beta} = \ell^{2e(\ell)}
\end{aligned}
$$

이다(내적의 양쪽에 놓인 두 자리 $\iota$와 $\bar{\iota}$에서 각각 $e(\ell)$만큼의 지표 손실이 합쳐지기 때문에 계수 $2$가 붙는다). 이제 공통 승수 $\eta = 1$ ($r_0 = 0$)과 비음수 함수 $h(\ell) := 2e(\ell)$을 택하면 임의의 유한 소수 집합 $U$에서 $0 + \sum_{\ell \in U} 2e(\ell)\log \ell \le 2\delta$이므로, 아델 높이 정의로부터 바로

$$
\mathrm{ht}\Big(\iota \mapsto |\gamma(\xi_\iota)|^{2n'}\mathrm{Gram}(\xi_\iota)\Big) \le 2\delta
$$

를 얻는다.

**Step 3 (높이 덧셈성과 곱 공식 하계에 의한 완결).**
Step 1의 항등식 우변에 있는 세 인자에 Step 2의 상계($2\delta$), 가정 (4)의 두 상계($\mathrm{ht}((|\gamma|^{-2})^{n'}) \le n'b_{\mathrm{denom}}$ 및 $b_{\mathrm{vol}}$), 그리고 정리 3.1(1)의 곱셈 덧셈성을 적용하면, 고정된 상수 $\mathrm{Gram}(1) \neq 0$에 대하여

$$
\mathrm{ht}\big(\mathrm{Gram}(1)\big) \le 2\delta + n' b_{\mathrm{denom}} + b_{\mathrm{vol}}
$$

이 성립한다.
다른 한편으로 아르키메데스 자리에서는 가정 (1)의 $\mathrm{cov}(y) \le c$와 가정 (3)의 $\|\Theta_1 z_i\|_\sigma^2 \le e^{b_{\mathrm{short}}}$에 정리 3.2(3)(아다마르 및 피셔 부등식)을 적용하여 완비 기저 $w = (y, z)$에 대한 공부피 상계 $\mathrm{cov}(w) \le c + n'b_{\mathrm{short}}$를 얻는다. 이어서 정리 3.2(2)(켤레 쌍대성)를 $w$에 적용하면 모든 $\sigma \in \mathrm{Aut}(\mathbb{C})$에 대하여

$$
\big|\sigma\big(\mathrm{Gram}(1)\big)\big| = \Big|\sigma\big(\det(\langle \Theta_1 w_i, \Theta_1 w_k \rangle_{\mathbb{C}})\big)\Big| \le \exp\big(c + n' b_{\mathrm{short}}\big)
$$

이다. 마지막으로 상수 $z = \mathrm{Gram}(1) \in \mathbb{C}^\times$에 정리 3.1(3)(ii) ($-H \le c'$)를 대입하면

$$
-\big(2\delta + n' b_{\mathrm{denom}} + b_{\mathrm{vol}}\big) \le c + n' b_{\mathrm{short}}
$$

를 얻으며, 좌변의 항들을 우변으로 이항하면 원하는 부등식 $0 \le c + 2\delta + n'(b_{\mathrm{short}} + b_{\mathrm{denom}}) + b_{\mathrm{vol}}$이 완성된다(**그림 3.1(b)** 참고). $\square$

---

## 2.4 주증명 제3장·제7장과의 연결 점검표

정리 3.3(주증명 정리 3.4)의 각 항이 제7장 7.4절(정리 C의 완결 증명)에서 어떤 구체적 산술량으로 대입되는지 미리 대조해 두면 전체 증명의 구조를 파악하기 쉽다.

| 정리 3.4의 기호 | 의미 | 제7장 7.4절(정리 C 증명)에서의 대입값 및 크기 |
| :--- | :--- | :--- |
| $V,\; \dim_{\mathbb{C}} V$ | 목표 복소 내적공간과 전체 차원 | 좋은 보형 형식 공간 $V_Y$, 차원 $d_T = \dim_{\mathbb{C}} V_Y = n + n'$ |
| $y = (y_1, \dots, y_n)$ | 주 선형독립 적분 벡터들 | $n \ge \left(1 - \frac{4}{b^2}\right)d_T$, $\mathrm{cov}(y) \le c$, $\mathrm{ind}(y) \le \delta$ |
| $z = (z_1, \dots, z_{n'})$ | 여차원을 메우는 보조 기저 벡터들 | $n' = d_T - n \le \frac{4}{b^2}d_T$ |
| $b_{\mathrm{short}},\; b_{\mathrm{denom}}$ | 보조 기저 1개당 노름·분모 비용 | $b_{\mathrm{short}} = 2x_1^2 b^2$, $b_{\mathrm{denom}} = b \implies n'(b_{\mathrm{short}} + b_{\mathrm{denom}}) \le d_T b$ |
| $b_{\mathrm{vol}}$ | 비틀린 사슬 부피 비 $Z(1)/Z(\theta\iota)$의 높이 | $b_{\mathrm{vol}} = d_T(b + \mathcal{L} - \mathcal{M})$ (갈루아·셀머·키신 가군 합동으로 유도) |
| **최종 도출 결과** | $0 \le c + 2\delta + n'(b_{\mathrm{short}} + b_{\mathrm{denom}}) + b_{\mathrm{vol}}$ | $b \le \mathcal{L}$ 정리 시 **$d_T(\mathcal{M} - 3\mathcal{L}) \le c + 2\delta$ (정리 C 완성)** |

이로써 `textbook/04_padic_and_adelic_heights/`의 세 단원을 모두 마쳤다. 이제 주증명 [제3장 3.3절](../../main_proof/03_admissible_data_and_lattice_heights.md) 전체를 막힘없이 완독할 수 있으며, 이어지는 [`05_unitary_modular_forms_overview/`](../05_unitary_modular_forms_overview/README.md)에서 유니타리 군 위의 대수적 보형 형식과 세타 리프트의 큰 그림을 익히면 주증명 제3장과 제4장까지의 1차 완주 코스가 마무리된다.
