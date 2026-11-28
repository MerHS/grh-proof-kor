# 03. 아델 높이($\mathrm{ht}$), 공부피($\mathrm{cov}$), 비틀린 격자 곱 공식

> **상태**: 초안 설계 (Draft Blueprint) — 추후 본문 집필 시 아래 절별 구성을 바탕으로 동기·직관적 비유·수식 전개를 완전히 서술한다.
> **상위 목차**: [`textbook/04_padic_and_adelic_heights/`](./README.md) | **이전 단원**: [`02_modules_colength_and_smith_form.md`](./02_modules_colength_and_smith_form.md) | **선수 단원**: [`00_bridge/04`단원](../00_bridge/04_linear_algebra_and_hermitian_spaces.md) | **다음 파트**: [`05_unitary_modular_forms_overview/`](../05_unitary_modular_forms_overview/README.md)

## 단원 개요

이 단원에서는 [`01`단원](./01_padic_numbers_and_valuations.md)의 유리수 곱 공식과 [`02`단원](./02_modules_colength_and_smith_form.md)의 격자 지표를 결합하여, 본 증명 전체의 디오판토스 심장인 **비틀린 격자 곱 공식(Twisted-Lattice Product Formula, 정리 3.4)을** 완성한다. 왜 소수 $\ell$마다 서로 다른 비틀림 $\xi_\iota$를 골라 계산했는데도 결국 하나의 부등식으로 깔끔하게 합쳐지는지 그 정교한 설계의 묘미를 맛본다.

---

## 1. 아델 높이($\mathrm{ht}$)의 정의와 기본 미적분

- **도입 동기 및 직관**: 유리수 $\frac{a}{b}$의 복잡도(높이)는 분모 $b$를 곱해 정수로 만든 뒤 절댓값 로그 $\log \max(|a|, |b|)$를 재면 된다. 이와 똑같은 아이디어를 일반 복소수 가족 $\alpha = (\alpha_\iota)_{\iota \mid \ell}$로 확장한 것이 **아델 높이이다**: 모든 자리에서 동시에 분모를 지워 주는 '공통 분모 제거자 $\eta \in \mathbb{C}^\times$'를 곱했을 때 감수해야 하는 아르키메데스 크기 $r_0$와 남은 $\ell$-진 잉여 지수 $\sum h(\ell)\log \ell$의 총합이 바로 높이 상계 $H$이다.
- **설명할 핵심 개념**:
  - 가족 $\alpha = (\alpha_\iota)_{\iota \mid \ell}$에 대한 **아델 높이 부등식(Adelic height bound)** $\mathrm{ht}(\alpha) \le H$의 정확한 정의:
    - $\iota$에 무관한 공통 비영 복소수 $\eta \in \mathbb{C}^\times$, 실수 $r_0 \in \mathbb{R}$, 비음수 함수 $h : \mathbb{N} \to \mathbb{R}_{\ge 0}$가 존재하여
    - 모든 $\sigma \in \operatorname{Aut}(\mathbb{C})$에서 $|\sigma(\eta)| \le e^{r_0}$, 모든 $\iota \mid \ell$에서 $\|\eta\alpha_\iota\|_\iota \le \ell^{h(\ell)}$, 그리고 모든 유한 소수 집합 $T$에서 $r_0 + \sum_{\ell \in T} h(\ell)\log \ell \le H$를 만족함
- **다룰 정리 및 보조정리**:
  - **아델 높이 미적분과 기본 하계(명제 3.3(1))**:
    1. *곱셈에 대한 덧셈성*: $\mathrm{ht}(\alpha) \le H$ (승수 $\eta$)와 $\mathrm{ht}(\beta) \le H'$ (승수 $\eta'$)이면 승수 $\eta\eta'$에 의해 $\mathrm{ht}(\alpha\beta) \le H + H'$이며, 거듭제곱에 대해 $\mathrm{ht}(\alpha^n) \le nH$이다.
    2. *상수의 역수 높이*: 상수 $z \in \mathbb{C}^\times$가 모든 $\sigma \in \operatorname{Aut}(\mathbb{C})$에서 $|\sigma(z)| \le e^{c'}$이면 승수 $\eta = z$ ($r_0 = c', h = 0$)를 택해 $\|\eta \cdot z^{-1}\|_\iota = \|1\|_\iota = 1$이므로 $\mathrm{ht}(z^{-1}) \le c'$이다.
    3. *곱 공식 폐쇄*: [`01`단원](./01_padic_numbers_and_valuations.md)의 유리수 곱 공식에 의해 $\mathrm{ht}(1) \le c \implies c \ge 0$이며, 상수 $z \in \mathbb{C}^\times$가 $\mathrm{ht}(z) \le c$와 $|\sigma(z)| \le e^{c'}$ ($\forall \sigma$)를 만족하면 $1 = z \cdot z^{-1}$에 덧셈성을 써서 $\mathrm{ht}(1) \le c + c' \implies -c \le c'$를 얻는다.
- **이 절을 마치면 이해 가능한 `main_proof` 범위**:
  - [`main_proof` 제3장](../../main_proof/README.md) **3.3절의 아델 높이 정의와 명제 3.3(1) 전체를** 완전히 이해할 수 있다.

---

## 2. 비틀린 격자($T$-Twisted Lattice)와 비틀린 격자 곱 공식(정리 3.4)

- **도입 동기 및 직관**: 만약 자명한 사상 $\Theta_1$ 하나만 쓰면 그람 행렬식 $\operatorname{Gram}(1)$이 $\ell$-진적으로 $1$ 이하라는 평범한 부등식밖에 못 얻는다. 그러나 각 자리 $\iota \mid \ell$마다 특별히 맞춘 비틀림 $\xi_\iota \in T$로 사상 $\Theta_{\xi_\iota}$를 바꿔 끼우면, 비틀린 부피 $Z(\xi_\iota) = \det(\Theta_{\xi_\iota}^* \Theta_{\xi_\iota})$가 거대하게 불어나면서 비율 $Z(1)/Z(\xi_\iota)$의 아델 높이 $b_{\mathrm{vol}}$이 **거대한 음수**($-\mathcal{M}$)가 되어 강력한 하계를 뿜어낸다.
- **설명할 핵심 개념**:
  - 복소 내적공간 $V$ 위의 **$T$-비틀린 격자($T$-twisted lattice)** 데이터: 단사 선형사상들 $\Theta_\xi : V \to S(\xi)$, 허용 관계, 적분 내적 공리($\varphi \in \Lambda_{\xi, \bar{\iota}}, \varphi' \in \Lambda_{\xi, \iota} \implies \|\langle \varphi, \varphi' \rangle\|_\iota \le 1$), 자명한 공간 $S(1)$의 유리수 양정부호 행렬 $G_0$, 비틀린 부피 $Z(\xi) := \det(\Theta_\xi^* \Theta_\xi)$
  - 적분 벡터 공간 $V^{\mathrm{int}}(\iota)$, **로그 지표 상계** $\mathrm{ind}(y) \le \delta$, 켤레 노름 $\|\Theta_1 v\|_\sigma^2$ 및 **공부피 상계** $\mathrm{cov}(y) \le c$
- **다룰 정리 및 보조정리**:
  - **비틀린 격자 곱 공식(정리 3.4)** (완결 3단계 증명): $V$의 기저 $w = (y_1, \dots, y_n, z_1, \dots, z_{n'})$에 대하여
    1. *Step 1 (그람 행렬식 교환 항등식)*: [`00_bridge/04`단원](../00_bridge/04_linear_algebra_and_hermitian_spaces.md)의 공식 $\operatorname{Gram}(\xi) = Z(\xi)\det(\langle w_i, w_k \rangle)$ 덕분에 기저 고유의 행렬식 $\det(\langle w_i, w_k \rangle)$를 매개로 모든 $\iota$에서
       $$
       \operatorname{Gram}(1) = \Big(|\gamma(\xi_\iota)|^{2n'}\operatorname{Gram}(\xi_\iota)\Big)\cdot \Big(|\gamma(\xi_\iota)|^{-2}\Big)^{n'} \cdot \frac{Z(1)}{Z(\xi_\iota)}
       $$
       가 성립한다. (좌변은 $\iota$에 무관한 고정 상수임에 주목)
    2. *Step 2 ($\ell$-진 적분성 평가)*: 블록 대각 행렬 $v = \operatorname{diag}(u, \gamma(\xi_\iota)I_{n'})$로 벡터들을 $\Lambda_{\xi_\iota, \iota}$ 안에 집어넣으면 적분 내적 공리와 초거리 부등식에 의해 첫 번째 인자의 높이가 $2\delta$ 이하가 된다.
    3. *Step 3 (곱 공식 마감)*: 높이 덧셈성으로 $\mathrm{ht}(\operatorname{Gram}(1)) \le 2\delta + n'b_{\mathrm{denom}} + b_{\mathrm{vol}}$을 얻고, 아르키메데스 쪽에서는 피셔 부등식으로 $|\sigma(\operatorname{Gram}(1))| \le \exp(c + n'b_{\mathrm{short}})$를 얻어 앞 절의 $-H \le c'$에 넣으면 즉시
       $$
       0 \le c + 2\delta + n'(b_{\mathrm{short}} + b_{\mathrm{denom}}) + b_{\mathrm{vol}}
       $$
       이 도출된다.
- **이 절을 마치면 이해 가능한 `main_proof` 범위**:
  - [`main_proof` 제3장](../../main_proof/README.md) **3.3절 전체(명제 3.2, 명제 3.3, 정리 3.4 증명 끝까지)** 를 100% 자력으로 읽고 이해할 수 있으며, [`main_proof` 제7장](../../main_proof/README.md) **7.4절(정리 C의 완결 증명)** 이 왜 정확히 위 공식에 숫자들을 대입하는 것으로 끝나는지 즉시 꿰뚫어 볼 수 있다.
