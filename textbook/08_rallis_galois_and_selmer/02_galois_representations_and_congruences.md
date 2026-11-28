# 02. 켤레 자기쌍대 갈루아 표현과 리벳·테일러-와일스 분모 다리

> **상태**: 초안 설계 (Draft Blueprint) — 추후 본문 집필 시 아래 절별 구성을 바탕으로 동기·직관적 비유·수식 전개를 완전히 서술한다.
> **상위 목차**: [`textbook/08_rallis_galois_and_selmer/`](./README.md) | **이전 단원**: [`01_siegel_weil_and_rallis_formula.md`](./01_siegel_weil_and_rallis_formula.md) | **다음 단원**: [`03_selmer_groups_and_stickelberger.md`](./03_selmer_groups_and_stickelberger.md)

## 단원 개요

앞 단원 [`01`단원](./01_siegel_weil_and_rallis_formula.md)의 정리 7.2(4)가 작동하려면 결정적인 미결 조건 하나를 해결해야 한다: 참 리프트 부분공간 위로의 직교 사영 $\operatorname{pr}$이 만드는 **$\ell$-진 분모를 작은 행렬식 손실($\beta_\ell$)만으로 깨끗이 지워 주는 연산자 $\Lambda$가 존재하는가?** 본 단원(7.3절 전반부)에서는 보형 형식에 **갈루아 표현을** 부착하고, 리벳(Ribet)과 테일러-와일스(Taylor–Wiles)의 합동 이론을 동원해 '사영 분모 크기 $\le$ 셀머 군 길이'라는 다리를 건설한다.

---

## 1. 보형 형식에 부착된 켤레 자기쌍대 갈루아 표현과 주 직합항 분해(명제 7.3)

- **도입 동기 및 직관**: 보형 형식의 세계(해석학·기하학)와 수체의 방정식 해 대칭군인 절대 갈루아 군 $\operatorname{Gal}(\overline{\mathbb{Q}}/E)$의 세계(대수학)가 1:1로 대응한다는 현대 수학 최대의 통일 이론이 **랭글랜즈 프로그램(Langlands program)이다.** 특히 세타 리프트로 한 계단 들어 올린 보형 형식의 갈루아 표현을 뜯어보면, 원래 표현 $R$에 비틀림 $\vartheta^{-1}$이 곱해진 '주 직합항'과 단순한 원분 지표 거듭제곱들의 직합으로 깔끔하게 쪼개진다.
- **설명할 핵심 개념**:
  - 수체 $E$의 절대 갈루아 군 $G_E$의 **$\ell$-진 갈루아 표현($\ell$-adic Galois representation)** 과 켤레 자기쌍대성(Conjugate self-duality), 프로베니우스 대각합과 사타케 매개변수(헤케 고유값)의 일치
  - 호지-테이트 가중치 도약(Hodge–Tate jumps)의 낮은 창 $[-\eta, \eta]$ ($\eta = r^{16} + 1$)과 간극 $\Delta = 2r^8$ 너머 먼 창 분리
- **다룰 정리 및 보조정리**:
  - **좋은 고유형식에 부착된 주 직합항 갈루아 표현 및 대각합 분해(명제 7.3)** (Harris–Taylor 2001, Clozel–Harris–Taylor 2008, Barnet-Lamb–Gee–Geraghty–Taylor 2014 — [`appendix/04`](../../appendix/04_galois_and_padic_hodge_theorems/README.md) 연계): $p_0, p_1$ 위의 그린 커스피달 라벨 덕분에 부착된 차원 $r$의 기약 켤레 자기쌍대 표현이 존재하며, 리프트된 헤케 다항식에 의해 소멸하는 고유형식의 정규화 표현은 모든 $g \in G_E$에서
    $$
    \operatorname{tr}\big(\rho_{\mathrm{norm}}(g)\big) = \operatorname{tr}\big(\vartheta^{-1}(g)\,R(g)\big) + \sum_{e=0}^{t-1} \chi_{\mathrm{cyc},\ell}(g)^{-e}
    $$
    로 분해된다. (중요: 주 직합항 $R$ 자체는 비틀림 $\vartheta$에 전혀 의존하지 않는 고정된 유한 가족임)
- **이 절을 마치면 이해 가능한 `main_proof` 범위**:
  - [`main_proof` 제7장](../../main_proof/README.md) **7.3절 명제 7.3의 진술과 증명 전체를** 이해할 수 있다.

---

## 2. 아미츠르-피팅-리벳 분모 다리와 테일러-와일스 결합(정리 7.4)

- **도입 동기 및 직관**: 두 직교 부분공간 $Z$(참 리프트)와 $W^\perp$(약한 리프트 직교 여공간)의 합에 놓인 적분 벡터 $v = z + w$를 $Z$로 직교 사영했을 때 $z = \operatorname{pr}(v)$에 분모 $\ell^{-M}$이 생겼다면, 양변에 $\ell^M$을 곱해 $\ell^M z + \ell^M w = \ell^M v \equiv 0 \pmod{\ell^M}$, 즉 **서로 다른 두 세계($Z$와 $W^\perp$)의 고유형식 사이에 법 $\ell^M$ 합동이 발생했다는 뜻이다.** 케네스 리벳(1976, 에르브랑-리벳 정리)과 앤드루 와일스(1995, 페르마의 마지막 정리)가 개척한 길은 바로 이 합동으로부터 갈루아 코사이클(셀머 원소)을 뽑아내어, 거꾸로 셀머 군이 작으면 큰 합동(큰 분모)도 일어날 수 없음을 보이는 것이다.
- **설명할 핵심 개념**:
  - 아미츠르(Amitsur) 블록 행렬 특성다항식 공식과 케일리-해밀턴 정리, 가군의 **피팅 아이디얼(Fitting ideal)** 과 리벳 소멸 원소(Ribet element)
  - 테일러-와일스(Taylor–Wiles) 보조 소수 $w_j$에서의 결합 관계식 $\tau_j - 1 - X_j(\varphi_j - 1)H_j(\varphi_j)$
- **다룰 정리 및 보조정리**:
  - **사영 분모 제거 연산자 $\Lambda$ 존재 정리(정리 7.4)** (Ribet 1976, Taylor–Wiles 1995, Tadić 1986, Dasgupta–Kakde–Silliman–Wang 2023 — [`appendix/03`](../../appendix/03_automorphic_and_theta_theorems/README.md), [`appendix/04`](../../appendix/04_galois_and_padic_hodge_theorems/README.md) 연계):
    1. *대수적 리벳 다리*: 결합 관계식 아래 피팅 아이디얼 삼각 비용 계산을 통해 최고차 계수 $\prod_j X_j$의 부치가 주 직합항과 지표 사슬의 코사이클 길이 합으로 통제됨을 보인다.
    2. *체보타레프 보조 소수 선택과 타디치 인수분해*: 선험적으로 길이를 알 수 없는 원분 지표 사슬의 **짝수 코호몰로지류가** 경계에 끼어들지 못하도록, **체보타레프 밀도 정리(Chebotarev's density theorem)** 로 테일러-와일스 삼각 소수들을 순차 선택해 이전 단계의 짝수 류를 알려진 거듭제곱으로 소멸시킨다. 동시에 보형 쪽에서는 타디치의 구면 유니타리 쌍대 사슬 보조정리로 약한 리프트 헤케 다항식을 인수분해하여 분모를 제거하는 헤케 등변 연산자 $\Lambda$ ($|\iota(\det\Lambda)| \ge \exp(-d_T r \beta_{\mathrm{clr}}(\ell)\log\ell)$)를 완성한다.
- **이 절을 마치면 이해 가능한 `main_proof` 범위**:
  - [`main_proof` 제7장](../../main_proof/README.md) **7.3절 정리 7.4 전체를** 이해할 수 있다.
