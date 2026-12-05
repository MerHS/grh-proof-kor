# 주증명 해설 (`main_proof/`)

이 디렉토리는 원문 논문 [`GRH_Proof_EN.tex`](../GRH_Proof_EN.tex)의 제1장부터 제7장까지를 한국어 교양서 문체로 풀어쓴 주증명 문서를 담는다. 원문의 논리적 엄밀함과 정량적 부등식을 빠짐없이 보존하면서도, 각 정의와 수식이 **왜 도입되었는지(동기)와** **기하학적·산술적으로 무엇을 뜻하는지(직관)를** 먼저 설명한 뒤 수식의 각 항을 단계별로 해설한다.

---

## 서술 원칙

1. **문체와 해설 밀도**: 정갈한 평어체(`~이다`, `~한다`)를 기본으로 하되, 매 절의 시작마다 핵심 아이디어의 비유와 동기를 먼저 제시하고 생략된 중간 수식 변형을 친절하게 메운다.
2. **용어 표기**: 전문 수학 용어가 처음 등장할 때 `한국어 용어(English Term)` 형식으로 일관되게 병기한다.
3. **고전 정리의 분리**: 기존에 알려진 정리는 본문에서 **누가 언제 증명했는지와 어떤 역할을 하는지만** 명확히 짚어 논리의 흐름을 끊지 않고 진행하며, 구체적인 출처와 증명 해설은 [`appendix/`](../appendix/README.md)의 개별 문서로 연결한다.
4. **KaTeX 수식 호환성**: 모든 인라인 수식(`$...$`)과 블록 수식(`$$...$$`)은 웹 환경의 KaTeX에서 오류 없이 렌더링되도록 작성한다.

---

## 장별 구성 및 집필 체크리스트

각 장은 원문 `GRH_Proof_EN.tex`의 각 Section과 1:1로 대응한다. 아직 본문이 완성되지 않은 파일은 점진적 학습·집필 과정에 따라 순차적으로 추가된다.

### 1부: 해석적 환원 (영점 문제를 소수 나머지 단측 상계로 바꾸기)

- [x] [`01_introduction_and_main_results.md`](./01_introduction_and_main_results.md) — **제1장: 서론 및 주정리**
  - **원문 대응**: Section 1 (Theorem 1.1, Theorem 1.2, Proposition 1.3)
  - **핵심 내용**: 디리클레 $L$-함수(Dirichlet $L$-function) $L(s, \chi)$에 대한 일반화 리만 가설(GRH)과 리만 제타 함수 $\zeta(s)$에 대한 리만 가설(RH)의 정확한 진술. 완비 $L$-함수의 함수방정식(Functional equation) 대칭성을 이용해 "임계선 $\mathrm{Re}(s) = \frac{1}{2}$ 위에만 영점이 있다"는 주장을 **"우반평면 $\mathrm{Re}(s) > \frac{1}{2}$에서 영점이 없다"로** 환원한다.
  - **선수 교재**: [`textbook/00_bridge/`](../textbook/00_bridge/README.md), [`textbook/01_complex_analysis/`](../textbook/01_complex_analysis/README.md), [`textbook/02_analytic_number_theory/01`단원](../textbook/02_analytic_number_theory/01_zeta_and_dirichlet_l_functions.md)

- [x] [`02_analytic_reduction.md`](./02_analytic_reduction.md) — **제2장: 해석적 환원과 단측 무영점 판정법**
  - **원문 대응**: Section 2 (Theorem 2.1, Lemma 2.2, Theorem 2.3, Proposition 2.4, Theorem 2.5)
  - **핵심 내용**: 가중 소수 거듭제곱 나머지항 $R_q(y)$의 이동 라플라스 변환(Shifted Laplace transform)과 유수(Residue) 분석, 이차 비틀림 극점 분리(Quadratic-twist pole separation)와 단측 란다우 보조정리(One-sided Landau's lemma)를 결합한 **단측 무영점 판정법(정리 2.3)**: 절댓값 상계가 아닌 위쪽 상계 $R_{q_0}(y) \le y^{\beta - 1}$만으로 $\mathrm{Re}(\rho) > \beta$의 무영점성이 도출됨을 증명한다. 아울러 고전적 무영점 영역과 정량적 타우버 정리(Tauberian theorem)로 임의 다중로그 감쇠 $|R_q(y)| \le (\log y)^{-B}$를 확립한다.
  - **선수 교재**: [`textbook/01_complex_analysis/`](../textbook/01_complex_analysis/README.md), [`textbook/02_analytic_number_theory/`](../textbook/02_analytic_number_theory/README.md) 전체

### 2부: 비틀린 격자 높이 이론과 주 부등식의 상쇄 완결

- [x] [`03_admissible_data_and_lattice_heights.md`](./03_admissible_data_and_lattice_heights.md) — **제3장: 허용 데이터, 원분 CM 체, 비틀린 격자 높이 이론**
  - **원문 대응**: Section 3 (Theorem 3.1, Proposition 3.2, Proposition 3.3, Theorem 3.4)
  - **핵심 내용**: 원분 CM 체(Cyclotomic CM field) $E = K(\zeta_{q_1})$ 위의 매개변수 체계와 3단계 절단 척도 $(x, x_1, b, a = xb)$, 구면 베렌트(Behrend) 희소 집합 $\Phi_b$와 지겔-발피시(Siegel–Walfisz) 정리를 통한 허용 데이터(Admissible data)의 존재성 증명. 이어서 가군의 공길이(Colength) 미적분, 아델 높이(Adelic height), 유리수 곱 공식($\log|q| + \sum_p \log|q|_p = 0$)을 결합해 증명의 대수적 심장인 **비틀린 격자 곱 공식(Twisted-lattice product formula, 정리 3.4)을** 증명한다.
  - **선수 교재**: [`textbook/03_algebraic_number_theory/`](../textbook/03_algebraic_number_theory/README.md), [`textbook/04_padic_and_adelic_heights/`](../textbook/04_padic_and_adelic_heights/README.md), [`textbook/05_unitary_modular_forms_overview/`](../textbook/05_unitary_modular_forms_overview/README.md) (`01`~`02`단원)

- [x] [`04_core_theorems_and_closure.md`](./04_core_theorems_and_closure.md) — **제4장: 세 가지 핵심 산술 정리(A·B·C)와 주증명의 완결**
  - **원문 대응**: Section 4 (Proposition 4.1, Theorems A/B/C 진술, Theorem 4.2, Theorem 4.3, Final Closure Proof)
  - **핵심 내용**: 총 나머지항 $\mathrm{rem}$을 $R_{q_0}(x)$, $R_{q_0}(x_1)$, $R_1(x_1)$로 분해하고, 핵심 산술 정리 A(짧은 적분 형식 상계)·정리 B(차원 덮개)·정리 C(긴 적분 기저 하계)를 결합한다. 양변에서 거대한 주 높이항 $d_T \mathcal{M}$이 **정확히 상쇄(Cancellation)되어** 주 부등식 $m \cdot \mathrm{rem} \le f a \log^5 b$가 도출되고, 이로부터 $R_{q_0}(y) \le y^{-1/2 + \varepsilon}$과 GRH·RH가 최종 완결되는 클라이맥스를 다룬다.
  - **선수 교재**: [`textbook/05_unitary_modular_forms_overview/`](../textbook/05_unitary_modular_forms_overview/README.md) 전체

### 3부: 세 핵심 산술 정리(정리 A, B, C)의 내부 증명

- [ ] `05_proof_of_theorem_A.md` — **제5장: 정리 A의 증명 (미분 가분성, 반복 시소 항등식, 초등인자, 아르키메데스 크기)**
  - **원문 대응**: Section 5 (Proposition 5.1, Proposition 5.2, Theorem 5.3, Theorem 5.4, Theorem 5.5, Proposition 5.6)
  - **핵심 내용**: CM 타원곡선 형식군(Formal group)의 프로베니우스 합동과 테일러 제트 $p$-진 가분성, 차울라-셀베르그 주기 $\Omega$와 12-복사본 정밀 평가, 부정부호 리프트와 정부호 사슬 리프트를 잇는 **반복 시소 항등식(Iterated seesaw identity)**, 예외적 소수에서 스테파노프-슈어-피에리 구조로 증명하는 척도화된 헤케 연산자 초등인자 정리, 그리고 $N \ge N_-$ 조건을 통한 아르키메데스 주 높이 상쇄를 완성한다.
  - **선수 교재**: [`textbook/06_cm_theta_and_seesaw/`](../textbook/06_cm_theta_and_seesaw/README.md)

- [ ] `06_proof_of_theorem_B.md` — **제6장: 정리 B의 증명 (스펙트럼 이차 모멘트와 대역 큰 체)**
  - **원문 대응**: Section 6 (Proposition 6.1, Proposition 6.2, Theorem 6.3, Proposition 6.4, Theorem 6.5, Proposition 6.6)
  - **핵심 내용**: 단순 아서-셀베르그 대각합 공식(Arthur–Selberg trace formula)을 통한 목표 차원 $d_T$ 상계, 큰 스펙트럼 간극 이산 계열(Discrete series)의 라플라스 주기 하계와 절단 베셀 커널, 페테르손 전개와 지겔 보조정리를 통한 비-열린 세포 억제, 클루스터만 합과 푸아송 합을 결합한 **대역 큰 체(Global large sieve)** 이차 모멘트 상계, 마지막으로 코시-슈바르츠 분산 부등식과 볼시(Wolsey)의 열모듈러 탐욕 덮개로 작은 평행이동 집합 $S \subset \mathfrak{G}$를 구성한다.
  - **선수 교재**: [`textbook/07_spectral_and_large_sieve/`](../textbook/07_spectral_and_large_sieve/README.md)

- [ ] `07_proof_of_theorem_C.md` — **제7장: 정리 C의 증명 (사슬 행렬식, 비교 연산자, 갈루아 합동과 셀머 군 강하)**
  - **원문 대응**: Section 7 (Theorem 7.1, Theorem 7.2, Proposition 7.3, Theorem 7.4, Theorem 7.5, Closure of Theorem C)
  - **핵심 내용**: 지겔-바일 교환 항등식을 통한 사슬 행렬식 $Z_{\mathrm{ch}}(\vartheta)$의 단일 단계 인수분해와 보조 완비 기저 구성, **비교 연산자 $U_\vartheta$를 통한 가짜 리프트(False lifts) 직교 소거와** 랄리스 내적 공식을 통한 $-\mathrm{dir}$ 높이 주입, 켤레 자기쌍대 갈루아 표현과 아미츠르-피팅-리벳-테일러-와일스 분모 제거 연산자 $\Lambda$, 카츠 슈티켈베르거 체계·그린버그-와일스 셀머 강하·브뢰유-키신 가군($p$-진 호지 이론)을 통한 정칙 비틀림 족 $\theta$의 존재성 증명 및 정리 C의 완결을 다룬다.
  - **선수 교재**: [`textbook/08_rallis_galois_and_selmer/`](../textbook/08_rallis_galois_and_selmer/README.md)

---

> 전체 입문 안내와 추천 독서 순서는 루트 [`README.md`](../README.md)에서 확인할 수 있다.
