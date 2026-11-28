# 01. 수를 재는 새로운 자: $p$-진 부치, $\overline{\mathbb{Q}}_\ell$, 유리수 곱 공식

> **상태**: 초안 설계 (Draft Blueprint) — 추후 본문 집필 시 아래 절별 구성을 바탕으로 동기·직관적 비유·수식 전개를 완전히 서술한다.
> **상위 목차**: [`textbook/04_padic_and_adelic_heights/`](./README.md) | **선수 단원**: [`00_bridge/03`단원](../00_bridge/03_sets_groups_rings_fields.md), [`03_algebraic_number_theory/01`단원](../03_algebraic_number_theory/01_quadratic_and_cyclotomic_cm_fields.md) | **다음 단원**: [`02_modules_colength_and_smith_form.md`](./02_modules_colength_and_smith_form.md)

## 단원 개요

보통의 자(실수 절댓값 $|x|$)로는 $1000$이 $1$보다 훨씬 크지만, "$2$와 $5$로 얼마나 많이 나누어떨어지는가?"라는 산술적 자로 재면 $1000 = 2^3 \cdot 5^3$은 $0$에 훨씬 가까운 '작은 수'가 된다. 이렇게 각 소수 $p$마다 독립된 현미경을 들이대는 **$p$-진 절댓값과** 모든 현미경의 측정값을 하나로 묶는 **유리수 곱 공식을** 배운다.

---

## 1. $p$-진 부치($v_p$)와 초거리 삼각부등식, $\iota$-부치환 $\mathcal{O}_\iota$

- **도입 동기 및 직관**: 정수론에서 '두 수가 법 $p^{100}$으로 합동이다'라는 말을 기하학적으로 '두 점 사이의 거리가 $p^{-100}$ 이하로 아주 가깝다'라고 번역하는 순간, 합동식 이론 전체가 미적분과 거리 공간의 기하학으로 변신한다.
- **설명할 핵심 개념**:
  - 소수 $p$에 대한 **$p$-진 부치($p$-adic valuation)** $v_p(x)$ ($x = p^k \frac{a}{b}, p \nmid ab$일 때 $v_p(x) = k$, $v_p(0) = +\infty$) 및 **$p$-진 절댓값($p$-adic absolute value)** $|x|_p := p^{-v_p(x)}$
  - 완비체 $\mathbb{Q}_\ell$, 대수적 폐포 $\overline{\mathbb{Q}}_\ell$로의 절댓값 유일 확장 $\|\cdot\|_{\overline{\mathbb{Q}}_\ell}$
  - 복소수체와의 비-위상적 체 동형사상 $\iota : \mathbb{C} \xrightarrow{\sim} \overline{\mathbb{Q}}_\ell$ ($\iota \mid \ell$로 표기), 켤레 동형사상 $\bar{\iota}(z) := \iota(\bar{z})$, $\iota$-노름 $\|x\|_\iota := \|\iota(x)\|_{\overline{\mathbb{Q}}_\ell}$, 그리고 **$\iota$-부치환(Valuation ring)** $\mathcal{O}_\iota := \{z \in \mathbb{C} : \|z\|_\iota \le 1\}$ ('$\ell$-진적으로 분모가 없는 복소수들의 환')
- **다룰 정리 및 보조정리**:
  - **초거리 삼각부등식(Ultrametric / Strong triangle inequality)**: 모든 $x, y$에 대하여
    $$
    \|x + y\|_\iota \le \max(\|x\|_\iota, \|y\|_\iota)
    $$
    가 성립한다 (공통 거듭제곱 인자를 묶어 내어 직접 유도 — 덧셈을 아무리 많이 해도 $N$배가 붙지 않고 최댓값 $1$ 안에 그대로 머무는 기적 같은 성질)
  - 초거리 행렬식 부등식: $n \times n$ 행렬 $A$의 모든 성분이 $\|A_{ij}\|_\iota \le 1$을 만족하면, 라이프니츠 전개 $\det A = \sum_{\pi \in S_n} \operatorname{sgn}(\pi)\prod_i A_{i, \pi(i)}$에 초거리 삼각부등식을 적용해 즉시 $\|\det A\|_\iota \le 1$을 얻는다.
  - **르장드르 팩토리얼 부치 공식**: $v_p(m!) = \sum_{k=1}^\infty \lfloor m / p^k \rfloor = \frac{m - s_p(m)}{p - 1} < \frac{m}{p - 1}$, 따라서 $\|m!\|_p \approx p^{-m/(p-1)}$
- **이 절을 마치면 이해 가능한 `main_proof` 범위**:
  - [`main_proof` 제3장](../../main_proof/README.md) 3.3절의 $\iota \mid \ell$, $\mathcal{O}_\iota$, $\|x\|_\iota$ 정의와, **정리 3.4 증명 Step 2에서** 내적 적분성 $\|\langle \varphi, \varphi'\rangle\|_\iota \le 1$과 초거리 삼각부등식만으로 행렬식 상계 $\|\det v'\|_{\bar{\iota}} \|\operatorname{Gram}(\xi)\|_\iota \|\det v\|_\iota \le 1$을 단번에 도출하는 핵심 단계를 이해할 수 있으며, [`main_proof` 제5장](../../main_proof/README.md) 5.1절 명제 5.1(3)의 팩토리얼 부치 균형 계산도 대비된다.

---

## 2. 유리수 곱 공식(Product Formula)과 대수적 수 판정

- **도입 동기 및 직관**: 분수 $q = -\frac{12}{35} = -2^2 \cdot 3^1 \cdot 5^{-1} \cdot 7^{-1}$의 실수 절댓값($\frac{12}{35}$)과 모든 소수에서의 $p$-진 절댓값($|q|_2 = \frac{1}{4}, |q|_3 = \frac{1}{3}, |q|_5 = 5, |q|_7 = 7$, 나머지 소수는 $1$)을 전부 곱하면 분자·분모의 모든 소인수가 정확히 약분되어 **$1$이 된다.** 이 소박한 약분 법칙이 현대 디오판토스 기하학의 기둥인 곱 공식이다.
- **설명할 핵심 개념**:
  - 대수적 수 $\overline{\mathbb{Q}} \subset \mathbb{C}$와 초월수(Transcendental number)의 구분: 초월수 $t$는 다른 초월수(또는 역수 등)로 보내는 체 동형사상이 무수히 많아 $\|t\|_\iota$를 임의로 키울 수 있음.
- **다룰 정리 및 보조정리**:
  - **유리수 로그 곱 공식(Logarithmic product formula)**: 모든 $q \in \mathbb{Q}^\times$와 분자·분모보다 큰 $M > |q_{\mathrm{num}}| + q_{\mathrm{den}}$에 대하여
    $$
    \log |q| + \sum_{p < M} \log |q|_p = 0
    $$
    이 성립한다 (유일 소인수분해에 로그를 취해 직접 증명)
  - 유계 $\iota$-노름 대수성 보조정리 및 체 노름 투영: 복소수 $\eta \in \mathbb{C}^\times$가 어떤 소수(예: $\ell = 2$) 위의 모든 동형사상 $\iota \mid 2$에서 $\|\eta\|_\iota \le C$로 유계이면 반드시 $\eta \in \overline{\mathbb{Q}}^\times$이다(만약 초월수라면 $2^{-k}$로 보내는 동형사상을 만들어 유계성을 깰 수 있음). 나아가 유한 확장 $F = \mathbb{Q}(\eta)$ ($n = [F : \mathbb{Q}]$)의 유리수 노름 $q = N_{F/\mathbb{Q}}(\eta) \in \mathbb{Q}^\times$는 $n$개의 $\mathbb{Q}$-매장들의 곱이므로 $|\sigma(\eta)| \le e^{r_0} \implies \log |q| \le n r_0$ 및 $\|\eta\|_\iota \le \ell^{h(\ell)} \implies \log |q|_\ell \le n h(\ell)\log \ell$을 만족한다.
- **이 절을 마치면 이해 가능한 `main_proof` 범위**:
  - [`main_proof` 제3장](../../main_proof/README.md) **3.3절 명제 3.3(1) 증명의 핵심부 전체** — 왜 $\mathrm{ht}(1) \le c$를 보증하는 복소 승수 $\eta$가 자동으로 대수적 수가 되고, $q = N_{F/\mathbb{Q}}(\eta) \in \mathbb{Q}^\times$에 유리수 곱 공식을 대입해 $0 \le n(r_0 + \sum h(\ell)\log\ell) \le nc \implies c \ge 0$을 얻는지 한 치의 빈틈 없이 이해할 수 있다.
