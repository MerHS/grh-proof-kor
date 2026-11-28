# 04. $p$-진 호지 이론 입문과 브뢰유-키신 가군의 큰 가중치 결함 제어

> **상태**: 초안 설계 (Draft Blueprint) — 추후 본문 집필 시 아래 절별 구성을 바탕으로 동기·직관적 비유·수식 전개를 완전히 서술한다.
> **상위 목차**: [`textbook/08_rallis_galois_and_selmer/`](./README.md) | **이전 단원**: [`03_selmer_groups_and_stickelberger.md`](./03_selmer_groups_and_stickelberger.md) | **선수 단원**: [`03_algebraic_number_theory/03`단원](../03_algebraic_number_theory/03_behrend_sets_and_siegel_walfisz.md), [`04_padic_and_adelic_heights/03`단원](../04_padic_and_adelic_heights/03_adelic_heights_and_twisted_lattices.md)

## 단원 개요

교과서 전체의 대미를 장식하는 이 단원은 제7장의 마지막 퍼즐 조각인 **작은 소수($\ell \ll b$)에서의 큰 가중치 국소 크리스탈린 결함 제어(정리 7.5(3)–(4))** 와 **정리 C의 최종 완결 증명(7.4절)** 을 다룬다. 제3장에서 심어 놓았던 $\Phi_b$의 **베렌트 희소성이** 브뢰유-키신 가군 속에서 마지막 결정타를 터뜨리며 모든 오차를 예산 $\mathcal{B}_{\mathrm{den}}$ 안으로 가두는 극적인 수미상관을 감상한다.

---

## 1. $p$-진 호지 이론 입문과 브뢰유-키신 가군(Breuil–Kisin Modules)

- **도입 동기 및 직관**: 소수 $\ell$이 보형 형식의 가중치 $b$보다 클 때($\ell > b$)는 고전 퐁텐-라파유 이론 덕분에 적분 격자를 자르거나 붙여도 국소 크리스탈린 조건에서 손실이 생기지 않는다. 하지만 우리의 가중치 $b \approx \exp(x^\varepsilon)$는 천문학적으로 거대해서 수많은 작은 소수 $\ell \ll b$들이 이 범위를 벗어난다. 이때 무한 분기 쿠머 탑 위에서 갈루아 표현의 적분 격자를 변수 $u$에 대한 멱급수 가군과 프로베니우스 사상 $\varphi$로 번역해 주는 현대 $p$-진 호지 이론의 핵심 도구가 바로 **브뢰유-키신 가군이다.**
- **설명할 핵심 개념**:
  - 자리 $v \mid \ell$에서의 **크리스탈린 표현(Crystalline representation)**, **국소 테이트 쌍대성(Local Tate duality)** 과 컵곱(Cup-product) 직교 여가군에 대한 크리스탈린 코사이클 결함(Defect)
  - 퐁텐 주기 환 $A_{\inf}$의 쿠머 차트 위에서 정의되는 국소화 **브뢰유-키신 가군(Breuil–Kisin module)** 과 프로베니우스 반선형 연산자 $\varphi$의 극점 차수 전파
- **다룰 정리 및 보조정리**:
  - **브뢰유-키신 격자 이론을 통한 국소 크리스탈린 결함 변환** (Kisin 2006, Scholze 2013, Bhatt–Scholze 2023 — [`appendix/04`](../../appendix/04_galois_and_padic_hodge_theorems/README.md) 연계): 법 $\ell^m$ 환원 사상의 잉여 길이를 쌍대 격자 위의 크리스탈린 코사이클 결함으로 바꾸고, 완만 소수 $\ell \in \{p_0, p_1\}$에서의 다항식 경계를 확인한다.
- **이 절을 마치면 이해 가능한 `main_proof` 범위**:
  - [`main_proof` 제7장](../../main_proof/README.md) **7.3절 정리 7.5 증명(3) 전반부를** 이해할 수 있다.

---

## 2. 베렌트 희소성에 의한 긴 공백 절단과 정리 C의 최종 완결(7.4절)

- **도입 동기 및 직관**: 브뢰유-키신 가군에서 프로베니우스 궤도를 한 걸음씩 거슬러 올라갈 때, 만약 거대 가중치 $b$를 가진 자리($\Phi_b$)를 계속 연달아 밟게 되면 분모(극점 차수)가 걷잡을 수 없이 눈덩이처럼 불어나 예산 $\mathcal{B}_{\mathrm{den}}$이 터져 버린다. 바로 이 순간 제3.2절([`03_algebraic_number_theory/03`단원](../03_algebraic_number_theory/03_behrend_sets_and_siegel_walfisz.md))에서 건설해 둔 **베렌트 희소성** $\mathrm{Sparse}(s, kt, \Phi_b)$가 등장한다: 궤도 위에서 제한된 간격 안에 $\Phi_b$ 원소가 **절대 세 번 연속 나타날 수 없으므로**, 기껏해야 두 번 부딪힌 뒤에는 반드시 광활한 빈 구간(Long gap, 가중치 $a/x_1$ 영역)이 나타나 극점 차수의 누적을 단칼에 끊어 버린다.
- **설명할 핵심 개념**:
  - 프로베니우스 역추적(Backtracking)에서의 **긴 공백 절단점(Long gap truncation point)** 과 낮은 음수 도약 개수 상계 $\le rm / k$의 결합
  - 대역 분모 예산 $\mathcal{B}_{\mathrm{den}} = \frac{\mathcal{E}}{mk} = \frac{f a \log^3 b}{mk}$ 검증과 정칙 $m$-중 비틀림 족 $\theta$의 완성
- **다룰 정리 및 보조정리**:
  - **큰 가중치 국소 크리스탈린 결함 상계 및 정칙 비틀림 족 존재성 완료(정리 7.5 증명(3)–(4))**: 팩토리얼 $(2b)!$과 근방 곱의 $\ell$-진 부치에 $\log\ell$을 곱해 모든 소수 $\ell$에 대해 합산하면 총합이 $4 \cdot 10^6 e^{180} f(m/k)b\log b$ 이하로 묶이며, 척도 부등식 $x \ge (\log b)^{100}$ 덕분에 여유롭게 $\mathcal{B}_{\mathrm{den}}$ 안에 들어감을 확인한다.
  - **정리 C의 최종 완결 증명(7.4절)**:
    1. *사슬 부피 높이*: 정리 7.5가 준 정칙 족 $\theta$를 [`01`단원](./01_siegel_weil_and_rallis_formula.md)의 정리 7.2(4)와 정리 7.1(2)에 대입해 $j = 1, \dots, m$에 대해 합산하면($\mathcal{M} = mk\cdot\mathrm{dir}$), 사슬 부피 비 높이 상계
       $$
       \mathrm{ht}\!\left(\iota \mapsto \frac{Z_{\mathrm{ch}}(1)}{Z_{\mathrm{ch}}(\theta\iota)}\right) \le d_T(b + \mathcal{L} - \mathcal{M})
       $$
       을 얻는다.
    2. *보조 기저 완비와 비틀린 격자 곱 공식 대입*: 주어진 선형독립 튜플 $y_1, \dots, y_n$ ($n \ge (1 - 4/b^2)d_T$)에 정리 7.1(3)의 짧은 보조 기저 $n' = d_T - n \le \frac{4}{b^2}d_T$개를 보태 전체 기저를 만들고(보조 기저 비용 $\frac{4}{b^2}d_T(2x_1^2 b^2 + b) \le d_T b$), [`04_padic_and_adelic_heights/03`단원](../04_padic_and_adelic_heights/03_adelic_heights_and_twisted_lattices.md)의 **비틀린 격자 곱 공식(정리 3.4)** 에 대입하면
       $$
       0 \le c + 2\delta + d_T b + d_T(b + \mathcal{L} - \mathcal{M}) \le c + 2\delta + 3d_T\mathcal{L} - d_T\mathcal{M}
       $$
       이 되어 이항 한 번으로 마침내 $d_T(\mathcal{M} - 3\mathcal{L}) \le c + 2\delta$가 증명된다.
- **이 절을 마치면 이해 가능한 `main_proof` 범위**:
  - **🏛️ 세 번째 기둥(정리 C) 및 전 7장 대장정 완전 정복** [`main_proof` 제7장 전체(`07_proof_of_theorem_C.md`: 정리 7.1 ~ 7.4절 완결 증명까지 전 과정)](../../main_proof/README.md)을 포함하여, **원문 [`GRH_Proof_EN.tex`](../../GRH_Proof_EN.tex)의 제1장부터 제7장까지 단 하나의 블랙박스도 남기지 않고 전체 증명을 바닥부터 끝까지 완전히 이해할 수 있다.**
