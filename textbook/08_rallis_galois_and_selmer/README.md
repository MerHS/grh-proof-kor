# 08. 지겔-바일·랄리스 공식, 갈루아 합동, 셀머 군과 키신 가군 (`textbook/08_rallis_galois_and_selmer/`)

## 왜 이 파트를 배우는가?

이 파트는 **제7장(정리 C의 증명)이라는** 마지막 세 번째 기둥이자, 현대 대수적 정수론(랭글랜즈 프로그램, 와일스의 페르마 마지막 정리 증명 기법, 이와사와 이론, $p$-진 호지 이론)의 정수가 총집결하는 파트이다.

정리 C는 목표 공간 $V_Y$의 거의 전 차원을 차지하는 적분 기저 $y_1, \dots, y_n$이 주어졌을 때, 그 공부피와 지표의 합 $c + 2\delta$가 **반드시 거대 주 높이항** $d_T(\mathcal{M} - 3\mathcal{L})$ **이상이어야 한다는** 하계를 세운다. 이를 위해 제3.3절의 비틀린 격자 곱 공식(정리 3.4)을 가동하려면 세 가지 난관을 넘어야 한다:
1. $m$단계 사슬 전체의 비틀린 부피 비 $Z_{\mathrm{ch}}(1)/Z_{\mathrm{ch}}(\vartheta)$를 1단계 리프트 부피 비 $Z_j(1)/Z_j(\vartheta)$들의 곱으로 쪼개고(**지겔-바일·랄리스 공식**),
2. 1단계 리프트 공간에 섞여 있는 '가짜 리프트(False lifts)'를 걸러내어 높이 $-\mathrm{dir}$을 주입할 때 생기는 직교 사영(Orthogonal projection)의 $\ell$-진 분모를 정밀하게 통제해야 하며(**갈루아 표현과 리벳·테일러-와일스 합동 이론**),
3. 모든 소수 자리 $\iota \mid \ell$마다 분모 손실(셀머 군의 길이와 큰 가중치 결정 결함)이 예산 $\mathcal{B}_{\mathrm{den}}$ 안에 들어오는 좋은 반원분 비틀림 $\theta\iota$가 실제로 존재함을 보여야 한다(**셀머 강하, 카츠 슈티켈베르거 체계, 브뢰유-키신 가군**).

---

## 연결 관계

- **선수 지식**: [`03_algebraic_number_theory/`](../03_algebraic_number_theory/README.md) ~ [`06_cm_theta_and_seesaw/`](../06_cm_theta_and_seesaw/README.md)
- **직결되는 주증명**: [`main_proof` 제7장 (정리 C의 증명)](../../main_proof/README.md)
- **연계 부록**: [`appendix/03_automorphic_and_theta_theorems/`](../../appendix/03_automorphic_and_theta_theorems/README.md), [`appendix/04_galois_and_padic_hodge_theorems/`](../../appendix/04_galois_and_padic_hodge_theorems/README.md)

---

## 세부 단원 목록 (초안 작성 완료 · 본문 집필 예정)

- [ ] [`01_siegel_weil_and_rallis_formula.md`](./01_siegel_weil_and_rallis_formula.md) — **지겔-바일 교환 공식, 랄리스 내적 공식, 가짜 리프트와 비교 연산자**
  - 세타 적분과 아이젠슈타인 급수를 연결하는 지겔-바일 공식(Siegel–Weil formula)과 세타 리프트된 형식의 내적을 헤케 $L$-함수 특수값으로 나타내는 **랄리스 내적 공식(Rallis inner-product formula)** ([`appendix/03`](../../appendix/03_automorphic_and_theta_theorems/README.md) 연계)을 소개한다. 삼각 배열 교환으로 사슬 행렬식을 인수분해하는 정리 7.1과, 비교 연산자 $U_\vartheta$로 가짜 리프트(False lifts)를 직교 소거하고 1차원 세타 리프트의 4인자 분해를 통해 주 높이항 $-\mathrm{dir}$을 정확히 꽂아 넣는 정리 7.2의 원리를 다룬다.

- [ ] [`02_galois_representations_and_congruences.md`](./02_galois_representations_and_congruences.md) — **켤레 자기쌍대 갈루아 표현과 리벳·테일러-와일스 분모 다리**
  - 유니타리 군의 좋은 보형 형식에 $\ell$-진 갈루아 표현(Galois representation)을 대응시키는 랭글랜즈 대응(Harris–Taylor, Clozel–Harris–Taylor 등, [`appendix/04`](../../appendix/04_galois_and_padic_hodge_theorems/README.md) 연계)과 주 직합항(Main summand) 대각합 분해(명제 7.3)를 설명한다. 만약 직교 사영에 큰 $\ell$-진 분모가 생기면 참 리프트와 약한 리프트 여공간 사이에 합동(Congruence)이 발생한다는 관찰로부터, 아미츠르 행렬식 항등식·피팅 아이디얼(Fitting ideal)·리벳(Ribet) 원소와 테일러-와일스(Taylor–Wiles) 보조 소수(체보타레프 밀도 정리 활용)를 결합해 분모 제거 연산자 $\Lambda$를 만드는 정리 7.4를 해설한다.

- [ ] [`03_selmer_groups_and_stickelberger.md`](./03_selmer_groups_and_stickelberger.md) — **갈루아 코호몰로지, 셀머 군의 반원분 강하, 카츠 슈티켈베르거 체계**
  - 갈루아 표현의 비자명 확장을 재는 갈루아 코호몰로지와 국소 조건을 부과한 **셀머 군(Selmer group)의** 개념을 직관적으로 풀어낸다. 그린버그-와일스(Greenberg–Wiles) 쌍대 공식으로 보조 소수를 붙여 나가며 셀머 군 길이를 줄이는 기울기 강하(Tilting descent)와, 카츠의 $p$-진 슈티켈베르거(Stickelberger) 측도 및 마주르-와일스·그라이터 한계([`appendix/04`](../../appendix/04_galois_and_padic_hodge_theorems/README.md) 연계)로 홀수 코호몰로지류와 분기 $L$-값 비율을 동시에 제어하는 정리 7.5 전반부를 다룬다.

- [ ] [`04_padic_hodge_and_kisin_modules.md`](./04_padic_hodge_and_kisin_modules.md) — **$p$-진 호지 이론 입문과 브뢰유-키신 가군의 큰 가중치 결함 제어**
  - 소수 $\ell$이 가중치 $b$보다 훨씬 작을 때($\ell \ll b$, 소위 비-퐁텐-라파유 영역) 발생하는 국소 크리스탈린 결함(Crystalline defect) 문제를 이해하기 위해, 크리스탈린 표현과 호지-테이트 가중치(Hodge–Tate weights), 그리고 이를 멱급수 환 위의 선형대수로 번역하는 **브뢰유-키신 가군(Breuil–Kisin module)** (Kisin 2006, [`appendix/04`](../../appendix/04_galois_and_padic_hodge_theorems/README.md) 연계)의 핵심 아이디어를 소개한다. 제3.2절에서 미리 심어 둔 $\Phi_b$의 **베렌트 희소성이** 프로베니우스 궤도를 따라 극점 차수가 누적되는 것을 극적으로 끊어내어 전체 예산 $\mathcal{B}_{\mathrm{den}}$을 지켜내는 마지막 퍼즐 조각(정리 7.5 후반부)을 확인한다.
