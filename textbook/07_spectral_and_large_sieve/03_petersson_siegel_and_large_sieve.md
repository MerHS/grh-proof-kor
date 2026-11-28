# 03. 페테르손 전개, 지겔 보조정리, 클루스터만-푸아송 대역 큰 체

> **상태**: 초안 설계 (Draft Blueprint) — 추후 본문 집필 시 아래 절별 구성을 바탕으로 동기·직관적 비유·수식 전개를 완전히 서술한다.
> **상위 목차**: [`textbook/07_spectral_and_large_sieve/`](./README.md) | **이전 단원**: [`02_discrete_series_and_bessel_periods.md`](./02_discrete_series_and_bessel_periods.md) | **다음 단원**: [`04_dispersion_and_submodular_greedy.md`](./04_dispersion_and_submodular_greedy.md)

## 단원 개요

제6장의 핵심 기술적 심장은 모든 군 평행이동 $s \in \mathfrak{G}$에 대한 푸앵카레 연산자의 **이차 모멘트 합** $\sum_{s \in \mathfrak{G}} \|P^* s P\|_{\mathrm{HS}}^2$이 주항 $\mathcal{D}_{\mathrm{main}}$을 거의 넘지 않음(오차 $9b^{-4}$ 이내)을 증명하는 6.3~6.4절이다. 기하학적 궤도들을 세포 계수(Cell rank)별로 해부하여, 퇴화 궤도는 **지겔 보조정리로** 짓누르고 일반 열린 궤도는 유한 자리 **클루스터만 합과** 무한 자리 실수 체를 아다마르 곱으로 엮은 **대역 큰 체로** 일망타진한다.

---

## 1. 페테르손 직교 전개, 브루하트·베셀 궤도 분류, 퇴화 나머지 억제

- **도입 동기 및 직관**: 두 푸앵카레 급수의 내적을 펼치면(페테르손 공식), 격자 원소 $\gamma$가 기준 쌍곡-직교 프레임을 어디로 보내는지에 따라 행렬식이 $0$인 '납작하게 찌그러진 충돌(퇴화 세포)'과 행렬식이 $0$이 아닌 '일반 위치 교차(열린 세포)'로 깔끔하게 나뉜다. 특히 완전히 겹치는 $j = 0$ 핵이 바로 우리가 원하는 항등 연산자(1차 모멘트 주항)이고, 어정쩡하게 겹치는 퇴화 항들은 짧은 격자 벡터 공리에 가로막혀 지수적으로 억제된다.
- **설명할 핵심 개념**:
  - 진폭 행렬 $A_\gamma(i, j)$를 통한 **페테르손 이차 모멘트 항등식(정리 6.3)** 과 판별식 $\mathfrak{g}(\gamma) := |\delta_n|^2 - N^2|\delta_{n-1}|^2$
  - 세포 계수 $j \in \{0, \dots, n\}$에 따른 분류: $j = n$ 열린 세포(링크 등거리 부분가군 $\mathrm{link}(\gamma)$ 유도), $1 \le j \le \varrho$ 퇴화 세포, $j = 0$ 스칼라 베셀 잉여류 $\zeta \cdot S_{\mathrm{Bes}}$
  - 같은 블록 내 근접 항들이 공유하는 짧은 벡터와 프레임 만남 노름(Frame meeting norm) $\nu_{\mathrm{meet}}(s)$
- **다룰 정리 및 보조정리**:
  - **수체 위의 정량적 봄비에리-발러 지겔 보조정리(Bombieri–Vaaler Siegel's lemma, 1983)** ([`appendix/02`](../../appendix/02_algebra_and_geometry_theorems/README.md) 연계) 및 구면 패킹 제타 상계: 저차원 부분공간에 갇힌 근접 쌍 $(\gamma, \gamma')$에서 주레벨 $M$ 합동이 강제하는 $(2/M)^{2if}$ 인자를 뽑아내어 모든 교차 섬유 항과 $\mathfrak{g} = 0$ 퇴화 항을 $b^{-kf}\mathcal{D}_{\mathrm{id}}$ 이하로 억제하는 **명제 6.4**.
- **이 절을 마치면 이해 가능한 `main_proof` 범위**:
  - [`main_proof` 제6장](../../main_proof/README.md) **6.3절 전체(정리 6.3 ~ 명제 6.4 증명 끝까지)** 를 이해할 수 있다.

---

## 2. 클루스터만·푸아송 대역 큰 체와 전체 군 이차 모멘트 상계(정리 6.5)

- **도입 동기 및 직관**: 이제 가장 덩치가 큰 '열린 세포 동일 링크 에너지' $\mathcal{M}_2^{\mathrm{link}}$를 잡아야 한다. 유한 자리(주레벨 $M$ 위)에서는 대수기하적 지수합 상쇄인 **클루스터만 합 체가** 작동하고, 무한 자리에서는 앞 단원 [`02`단원](./02_discrete_series_and_bessel_periods.md)의 대역 제한 커널이 만든 **실수 체가** 작동한다. 양반정부호 행렬 두 개를 성분별로 곱해도 여전히 양반정부호라는 **슈어 곱 정리** 하나로 두 체를 곱해 대역 체(Global sieve)를 만들고, 푸아송 합 공식을 돌리면 정확히 주항 $\mathcal{D}_{\mathrm{main}}$만 남는다.
- **설명할 핵심 개념**:
  - 열린 원소(Open element — $p_0$ 위의 선택된 자리 중 적어도 한 곳에서 선행 주 소행렬식들이 모두 $0$이 아닌 원소 $s \in \mathfrak{G}$)와 고정 벡터 안정자 부분군 $H(S_g, D)$
  - 유한 궤도 적분으로서의 **일반화 클루스터만 합(Generalized Kloosterman sums)**, 슈어 아다마르 곱 정리(Schur's product theorem), 단측 푸아송 합 공식(One-sided Poisson summation)
- **다룰 정리 및 보조정리**:
  - **대역 큰 체 및 전체 군 이차 모멘트 상계(정리 6.5(1)–(2))** (Deshouillers–Iwaniec 1982, Weil–Siegel 질량 상계 — [`appendix/03`](../../appendix/03_automorphic_and_theta_theorems/README.md) 연계):
    1. *열린 원소 동일 링크 경계*: 푸아송 합의 $0$-주파수 주항과 바일-지겔 질량 상계를 매칭해 각 고정 자리 $w \in S_g$마다 질량이 $b^{-6k}$배씩 줄어듦을 보인다.
    2. *전체 군 귀납 극대화 논법*: 가중 합 $M(S_g, D) := (b^{6k})^{|S_g|}\sum_{s \in H(S_g, D)} \|P^* s P\|_{\mathrm{HS}}^2$을 최대화하는 쌍 $(S_g, D)$를 택하는 극값 원리(Extremal principle). 만약 고정 안 된 자리가 남아 있다면 유한체 덧셈 지표 직교성을 이용한 특이 소행렬식 계수 보조정리에 의해 비-열린 원소들이 전체 질량의 $b^{-4}$ 분율 이하만 차지함을 보여 $\sum_{s \in \mathfrak{G}}\|P^* s P\|_{\mathrm{HS}}^2 \le (1 + 9b^{-4})\mathcal{D}_{\mathrm{main}}$을 완성한다.
- **이 절을 마치면 이해 가능한 `main_proof` 범위**:
  - [`main_proof` 제6장](../../main_proof/README.md) **6.4절 전체(정리 6.5 증명 끝까지)** 를 완전히 이해할 수 있다.
