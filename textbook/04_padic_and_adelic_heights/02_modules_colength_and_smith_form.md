# 02. 가군의 공길이(Colength) 미적분과 스미스 표준형

> **상태**: 초안 설계 (Draft Blueprint) — 추후 본문 집필 시 아래 절별 구성을 바탕으로 동기·직관적 비유·수식 전개를 완전히 서술한다.
> **상위 목차**: [`textbook/04_padic_and_adelic_heights/`](./README.md) | **이전 단원**: [`01_padic_numbers_and_valuations.md`](./01_padic_numbers_and_valuations.md) | **다음 단원**: [`03_adelic_heights_and_twisted_lattices.md`](./03_adelic_heights_and_twisted_lattices.md)

## 단원 개요

정수 격자 $\mathbb{Z}^n$ 안에서 부분격자 $L \subseteq \mathbb{Z}^n$이 얼마나 듬성듬성한지(지표 $[\mathbb{Z}^n : L]$)는 기저 변환 행렬의 행렬식으로 잴 수 있다. 그런데 앞 단원 [`01_padic_numbers_and_valuations.md`](./01_padic_numbers_and_valuations.md)의 거대한 부치환 $\mathcal{O}_\iota$ 위에서는 가군이 이산적이지 않거나 유한생성이 아닐 수도 있다. 제3.3절은 이 문제를 우아하게 해결하기 위해 행렬식 약수 조건만으로 작동하는 **공길이 가분성(Colength divisibility)** 개념을 도입한다.

---

## 1. 가군(Module)과 공길이 가분성의 대수적 미적분

- **도입 동기 및 직관**: 체 위의 벡터공간에서는 $0$ 아닌 스칼라를 마음대로 나눌 수 있지만, 환 $O$(예: $\mathbb{Z}$나 $\mathcal{O}_\iota$) 위의 **가군(Module)에서는** 나눗셈 대신 '행렬식이 $z$를 나누는 행렬 $m$을 곱하면 부분가군 $N$ 안으로 쏙 들어간다'는 방식으로 부분가군의 상대적 손실 비용($z$)을 추적할 수 있다.
- **설명할 핵심 개념**:
  - 가환환 $O$ 위의 가군 $U, V$와 부분가군 $N \subseteq M \subseteq V$, $O$-선형사상 $f : U \to_O V$
  - **공길이 가분성(Colength divisibility)** 정의: 임의의 유한 원소 모임 $\phi_1, \dots, \phi_n \in M$에 대하여 $\det m \mid z$이고 모든 $i$에 대해 $\sum_{k=1}^n m_{ik}\phi_k \in N$을 만족하는 정사각 행렬 $m \in M_{n \times n}(O)$가 존재할 때, **"$N$은 $M$ 안에서 $z$를 나누는 공길이를 갖는다"** 고 한다
  - 자기준동형사상 $y \in \operatorname{End}_O(V)$의 법 $p^n$ 전사 공길이 상계 조건($y(M) + p^n M$이 $M$ 안에서 $p^l$을 나누는 공길이를 가짐, $l \le c$)
- **다룰 정리 및 보조정리**:
  - **공길이 가분성 연산 법칙(명제 3.2(1)–(2))**:
    1. *단조성과 추이성*: $N$이 $M$에서 $z$를 나누는 공길이를 갖고 $P$가 $N$에서 $a$를 나누는 공길이를 가지면, 두 변환 행렬을 곱한 $m'm$ ($\det(m'm) = \det m' \det m \mid za$)에 의해 $P$는 $M$에서 $za$를 나누는 공길이를 갖는다.
    2. *당김(Pullback)과 밀어내기(Pushforward)*: 선형사상 아래에서 역상 조건($f(x) \in N \implies x \in N'$)이나 생성 포함 조건($M' \subseteq f(M) + N', f(N) \subseteq N'$)이 만족되면 동일한 약수 $z$의 공길이 성질이 그대로 전달된다.
    3. *합성 덧셈성*: 여러 연산자 $\prod T_\alpha$를 합성할 때 법 $p^n$ 전사 공길이 지수 상계들이 단순히 더해진다(귀납법으로 직접 증명).
- **이 절을 마치면 이해 가능한 `main_proof` 범위**:
  - [`main_proof` 제3장](../../main_proof/README.md) **3.3절 명제 3.2(1)–(2)의 진술과 증명 전체**, [`main_proof` 제5장](../../main_proof/README.md) 5.3절 정리 5.4(2)에서 $m$번 거듭제곱 $Y^m$의 공길이를 누적하는 계산, 그리고 5.4절 정리 A(2) 증명에서 공길이를 목표 격자 지표 상계 $\mathrm{ind}(y)$로 변환하는 과정을 완벽히 이해할 수 있다.

---

## 2. 부치환 위의 피벗 소거와 스미스 표준형, DVR 길이 경계

- **도입 동기 및 직관**: 일반 환에서는 두 원소 $a, b$ 중 누가 누구를 나누는지 비교할 수 없을 때가 있지만, **부치 정역(Valuation domain)** 위에서는 항상 $a \mid b$이거나 $b \mid a$ 중 하나가 성립한다. 따라서 가장 큰 값(최소 부치)을 갖는 원소 하나를 대장(피벗)으로 뽑으면 나머지 원소들을 분모 없이 깔끔하게 소거할 수 있다.
- **설명할 핵심 개념**:
  - **부치 정역(Valuation domain)** 과 정수 지수 부치를 갖는 **이산부치환(Discrete valuation ring, DVR)** (예: $\mathbb{Z}_p$)
  - 유한생성 가군 몫 $M/N$의 조르당-횔더 사슬 길이인 **가군 길이(Length of a module)** $\ell_O(M/N)$
- **다룰 정리 및 보조정리**:
  - 부치환 위 선형범함수의 핵 공길이 보조정리(명제 3.2(3) 전반부): 부치 정역 $O$ 위의 선형형식 $f : V \to_O O$와 $a \in O$에 대하여, $M \cap f^{-1}(aO)$는 $M$ 안에서 $a$를 나누는 공길이를 갖는다($\phi_1, \dots, \phi_n$ 중 아이디얼 $(f(\phi_p))$를 최대화하는 인덱스 $p$를 잡고 $f(\phi_i) = c_i f(\phi_p)$, $c_i \in O$로 써서 단위행렬의 $p$번째 열만 바꾼 행렬 $\det m = a$를 명시적으로 구성해 직접 증명)
  - **스미스 표준형(Smith normal form)** 과 DVR 길이 부등식(명제 3.2(3) 후반부, [`appendix/02`](../../appendix/02_algebra_and_geometry_theorems/README.md) 연계): 유한생성 DVR 가군에서 $m = Q \operatorname{diag}(a_1, \dots, a_n) P$ 대각화를 쓰면 $M / (M \cap N)$이 $\bigoplus_j O / (a_j)$의 몫이 되므로 $\ell_O(M / N) \le \sum_j v(a_j) = v(\det m) \le v(z)$가 성립한다
- **이 절을 마치면 이해 가능한 `main_proof` 범위**:
  - [`main_proof` 제3장](../../main_proof/README.md) **3.3절 명제 3.2 전체를** 완독할 수 있으며, 제5.1절 명제 5.1(3)의 영-프레임(Zero-frame) 유계 분모 소거법과 제7장의 셀머 군 가군 길이 계산으로 이어지는 기초가 완성된다.
