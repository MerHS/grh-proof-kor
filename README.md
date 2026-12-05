# 일반화 리만 가설, 한국어로 바닥부터 이해하기

## 1. 머리말: 소수의 불규칙한 맥박에서 복소평면의 화음으로

소수(Prime number) $2, 3, 5, 7, 11, 13, \dots$은 $1$과 자기 자신으로만 나누어떨어지는 자연수의 기본 원자이다. 모든 자연수는 소수들의 곱으로 유일하게 분해되지만, 정작 소수들이 수직선 위에 나타나는 간격은 주사위를 던진 것처럼 불규칙해 보인다.

1859년 베른하르트 리만(Bernhard Riemann)은 이 불규칙한 소수들의 분포를 **파동과 주파수의 언어로** 번역하는 혁명적인 다리를 놓았다. 복소수 변수 $s = \sigma + it$ (단, $\sigma, t \in \mathbb{R}$, $i = \sqrt{-1}$)에 대하여 정의되는 **리만 제타 함수(Riemann zeta function)**

$$
\zeta(s) = \sum_{n=1}^{\infty} \frac{1}{n^s} = \prod_{p} \frac{1}{1 - p^{-s}} \qquad (\mathrm{Re}(s) > 1)
$$

는 왼쪽의 모든 자연수 합과 오른쪽의 모든 소수 $p$에 대한 곱(**오일러 곱, Euler product**)을 하나로 묶는다. 나아가 정수들을 특정 수 $N$으로 나눈 나머지(등차수열) 별로 세밀하게 쪼개어 관찰하기 위해 주기적인 가중치인 **디리클레 지표(Dirichlet character)** $\chi$를 곱해 주면 **디리클레 $L$-함수(Dirichlet $L$-function)**

$$
L(s, \chi) = \sum_{n=1}^{\infty} \frac{\chi(n)}{n^s} = \prod_{p} \frac{1}{1 - \chi(p)p^{-s}} \qquad (\mathrm{Re}(s) > 1)
$$

를 얻는다($N = 1$, $\chi = 1$일 때가 바로 $\zeta(s)$이다).

이 함수들을 복소평면 전체로 자연스럽게 확장(**해석적 연속, Analytic continuation**)하면 함수값이 $0$이 되는 점들, 즉 **영점(Zero)들이** 나타난다. 리만이 발견한 놀라운 사실은 소수의 개수를 세는 공식의 오차가 바로 이 **영점들의 실수부** $\mathrm{Re}(s)$에 의해 결정된다는 점이었다. 영점 하나하나가 소수의 밀도를 진동시키는 고유 진동수(화음) 역할을 하며, 실수부 $\mathrm{Re}(s)$는 그 진동의 증폭 크기를 결정한다.

- **리만 가설(Riemann Hypothesis, RH)**: 음의 짝수 정수($-2, -4, -6, \dots$)에 위치한 자명한 영점을 제외하면, $\zeta(s) = 0$을 만족하는 모든 영점은 복소평면 한가운데를 가로지르는 단 하나의 수직선, 즉 **임계선(Critical line)** $\mathrm{Re}(s) = \frac{1}{2}$ 위에 놓여 있다.
- **일반화 리만 가설(Generalized Riemann Hypothesis, GRH)**: 임의의 양의 정수 $N \ge 1$과 법 $N$에 대한 모든 디리클레 지표 $\chi$에 대하여, 임계띠 $0 < \mathrm{Re}(s) < 1$ 안에 있는 $L(s, \chi) = 0$의 모든 영점은 $\mathrm{Re}(s) = \frac{1}{2}$을 만족한다.

이 직선 $\mathrm{Re}(s) = \frac{1}{2}$에서 영점이 단 하나라도 벗어난다면 소수의 분포에는 거대한 치우침이 발생하고, 모든 영점이 이 직선 위에 정렬되어 있다면 소수는 수학적으로 허용된 가장 고르고 조화로운 방식으로 분포하게 된다.

### 이 프로젝트의 목적과 원문 배경

본 프로젝트는 Levent Alpöge와 Claude의 Lean 4 형식 검증 증명(`lsernau/grh-lean`)을 바탕으로 Ye Yu가 순수 수학 자연어 논문으로 집필한 [`GRH_Proof_EN.tex`](./GRH_Proof_EN.tex)(총 7장 구성)를 **대한민국 이과 고등학교 과정을 졸업한 수준의 독자라면** 누구나 바닥부터 끝까지 따라갈 수 있도록 한국어 교양서 형태로 풀어쓰는 프로젝트이다.

현대 정수론의 최전선 기법들이 총동원되는 증명이지만, 그 기저의 원리는 결코 외계어가 아니다. 필요한 기초 이론을 [`textbook/`](./textbook/README.md)에서 계단식으로 쌓아 올리고, 기존에 확립된 고전 정리는 [`appendix/`](./appendix/README.md)로 역할을 분리하여, 독자가 거대한 논리의 숲과 수식 한 줄 한 줄의 나무를 동시에 볼 수 있도록 안내한다.

---

## 2. 이 증명은 어떻게 리만 가설을 증명하는가? — 4단계 핵심 조감도

제1장부터 제7장까지 이어지는 긴 여정에 발을 들이기 전에, 이 증명이 어떤 독창적인 전략으로 160년 난제의 벽을 넘어서는지 네 단계의 핵심 아이디어로 먼저 살펴보자.

### 1단계: 대칭 거울을 이용해 '오른쪽 절반'의 무영점 문제로 줄이기 (제1장)

임계띠 $0 < \mathrm{Re}(s) < 1$ 안에서 모든 영점이 정확히 가운데 직선 $\mathrm{Re}(s) = \frac{1}{2}$ 위에만 있음을 보이려면 어떻게 해야 할까? 완비된 $L$-함수는 $s$와 $1 - s$를 서로 맞바꾸어도 본질적인 모양이 보존되는 **함수방정식(Functional equation)이라는** 거울 대칭성을 갖는다.

만약 직선 $\mathrm{Re}(s) = \frac{1}{2}$의 왼쪽(예: $\mathrm{Re}(s) = 0.3$)에 영점 $s$가 있다면, 거울에 비친 반대편 점 $1 - s$는 오른쪽($\mathrm{Re}(1 - s) = 0.7 > \frac{1}{2}$)에 위치하며 역시 영점이 된다. 따라서 가운데 직선의 오른쪽인 **우반평면(Right half-plane)** $\mathrm{Re}(s) > \frac{1}{2}$에서 **영점이 단 하나도 없음**($L(s, \chi) \neq 0$)만 증명하면, 거울 대칭에 의해 왼쪽에도 영점이 있을 수 없어 모든 영점은 필연적으로 $\mathrm{Re}(s) = \frac{1}{2}$ 위에 갇히게 된다(명제 1.3).

### 2단계: '양쪽 벽' 대신 '한쪽 천장'만 누르는 단측 무영점 판정법 (제2장)

이제 목표는 $\mathrm{Re}(s) > \frac{1}{2}$에서 $L(s, \chi) \neq 0$을 보이는 것이다. 고전 해석적 정수론에서 이는 소수 거듭제곱에 가중치를 준 합과 기댓값의 차이(나머지항 $R_q(y)$)가 절댓값 기준으로 $|R_q(y)| \le y^{-1/2 + \varepsilon}$만큼 작음을 보이는 것과 동치이다. 하지만 위와 아래 양쪽 진동을 동시에 억제하는 일은 극도로 어렵다.

제2장의 결정적 돌파구는 **절댓값 기호를 벗겨 내고 오직 위쪽 천장만 누르는 단측 상계(One-sided upper bound)로** 문제를 바꾼 것이다.

1. 홀수 소수 $d$에 대한 르장드르 기호 $\chi_K(n) = \left(\frac{n}{d}\right)$를 이용해 비분해 소수 거듭제곱($\chi_K(n) = -1$)만 골라 담는 가중치 $\lambda_{d,q}(n) = \Lambda(n)(1 - \chi_K(n))\mathbf{1}_{n \equiv 1 \pmod q}$와 나머지 함수 $R_q(y)$를 정의한다.
2. $R_q(e^v)$에 이동 라플라스 변환(Shifted Laplace transform)을 취하면, 변환된 복소함수 $g(s)$의 극점 유수(Residue) 분자에 원래 $L$-함수의 영점 개수 $\mathrm{ord}_\rho E_\psi$와 이차 비틀림 $L$-함수의 영점 개수 $-\mathrm{ord}_\rho E_{\psi\chi_K}$가 서로 반대 부호로 등장한다(정리 2.1).
3. 큰 체 영점 밀도 추정을 쓰면, 우리가 확인하고 싶은 유한 높이 영역 안에서는 방해꾼인 $\mathrm{ord}_\rho E_{\psi\chi_K}$가 전부 $0$이 되도록 보조 소수 $d$를 고를 수 있다(보조정리 2.2(1)). 그러면 실수축 위에서 유수의 부호가 음수가 되지 않게 고정된다.
4. 여기에 적분 대상 함수의 부호가 한쪽으로 고정되면 수렴 경계선 위에 반드시 특이점이 막혀 있어야 한다는 **단측 란다우 보조정리(One-sided Landau's lemma, 보조정리 2.2(2))를** 결합하면, 아래로 얼마나 내려가는지는 신경 쓸 필요 없이 모든 적합한 소수 $d$에 대해 **위쪽 상계**
   $$
   R_{q_0}(y) \le y^{-1/2 + \varepsilon}
   $$
   만 성립하면 우반평면에 영점이 절대 존재할 수 없음(정리 2.3)이 증명된다.

### 3단계: 유리수 곱 공식과 비틀린 격자의 디오판토스 장벽 (제3장)

왜 절댓값 부등식은 못 만들던 대수적 도구가 **단측 부등식은** 만들어 낼 수 있을까? 그 해답은 유리수 $\mathbb{Q}^\times$가 복소수 크기 $|\cdot|$와 모든 소수 $p$에서의 $p$-진 절댓값 $|\cdot|_p$ 사이에서 만족하는 근본 항등식인 **곱 공식(Product formula)에** 있다:

$$
\log |q| + \sum_{p} \log |q|_p = 0 \qquad (q \in \mathbb{Q}^\times)
$$

이 공식이 말하는 직관은 명쾌하다. **$0$이 아닌 수는 모든 소수 $p$들로 거듭 나누어떨어지면서($|q|_p$가 매우 작음) 동시에 보통의 복소수 크기($|q|$)까지 작을 수는 없다.** 한쪽이 줄어들면 다른 쪽이 커져서 합이 반드시 $0$ 이상을 유지해야 하는 시소 법칙이다.

제3장은 허수 이차체 $K = \mathbb{Q}(\sqrt{-d})$에 단위근 $\zeta_{q_1}$을 얹은 **원분 CM 체(Cyclotomic CM field)** $E = K(\zeta_{q_1})$를 세우고, 3단계 척도 $x \ll x_1 \ll b$ ($a = xb$)와 3항 등차수열을 피하는 구면 베렌트(Behrend) 희소 집합 $\Phi_b$를 조립한다(정리 3.1). 그리고 복소 내적공간 $V$ 위에 소수 $\ell$마다 허용 가능한 비틀림 사상 $\Theta_\xi$를 갈아끼우는 **비틀린 격자($T$-twisted lattice)를** 정의하여, 유리수 곱 공식을 고차원 그람 행렬식(Gram determinant)에 대한 **비틀린 격자 곱 공식(정리 3.4)**

$$
0 \le c + 2\delta + n'(b_{\mathrm{short}} + b_{\mathrm{denom}}) + b_{\mathrm{vol}}
$$

으로 확장한다. 여기서 $c$는 벡터들의 복소수 부피(공부피 상계), $\delta$는 격자에 들어가기 위한 $\ell$-진 지표 손실, $b_{\mathrm{vol}}$은 비틀림 전후의 격자 부피 비 높이이다.

### 4단계: 세 기둥(정리 A·B·C)의 결합과 거대 주항 $\mathcal{M}$의 극적인 상쇄 (제4장 ~ 제7장)

제4장에서는 부정부호 유니타리 군 $U(Y_0)$ 위의 좋은 보형 형식 공간 $V_Y$(차원 $d_T = \dim_{\mathbb{C}} V_Y$)에 $m$단계 반복 세타 리프트 사슬 $\Theta_\vartheta$로 비틀린 격자를 부여하고, 세 개의 거대한 산술 정리(정리 A, B, C)를 맞물린다.

- **기둥 A — 짧고 적분적인 원천 벡터들의 상계 (제5장 증명)**: 완전 정부호 군 $U(X_0)$ 위의 분기 형식들을 푸앵카레 사상 $\mathcal{P}_s$로 $V_Y$에 보내고 반복 시소 항등식(Iterated seesaw identity)으로 추적한다. CM 타원곡선 형식군의 프로베니우스 합동 $\theta(\pi_p z) \equiv \theta(z)^{q_p} \pmod{\pi_p}$ 덕분에 비분해 소수 $p < x_1$마다 테일러 미분 계수에 거대한 $p$-진 가분성 이득 $\gamma_p$가 쌓인다. 역이득 인자 $c_B$를 곱해 이 $p$-진 여유분을 복소수 크기 감소로 환전하고 레벨 소수 $N \ge N_-$으로 주항을 맞추면, 상(Image) 벡터들의 복소 노름 제곱이
  $$
  \|\Theta_1(\mathcal{P}_s \varphi)\|_\sigma^2 \le \exp(\mathcal{M} - m \cdot \mathrm{rem} + \mathcal{L})
  $$
  이하로 눌리고 지표 손실 $\mathrm{ind}(y)$도 작은 오차 $\mathcal{E}$ 수준에 머문다. 여기서 $\mathcal{M}$은 거대한 주 높이항이고, $\mathrm{rem}$은 소수 나머지항 $R_{q_0}(x) - R_{q_0}(x_1)$을 품은 총 나머지이다. **나머지항 $\mathrm{rem}$ 앞에 마이너스($-$) 부호가 붙어 있음에 주목하라.** 만약 $R_{q_0}(x)$가 양수로 크게 솟구치면 $\mathrm{rem}$이 커져서 벡터들이 비정상적으로 짧아진다.
- **기둥 B — 소수의 평행이동에 의한 차원 덮개 (제6장 증명)**: 아서-셀베르그 대각합 공식과 클루스터만-푸아송 대역 큰 체(Global large sieve), 열모듈러 탐욕 알고리즘을 결합하면, 유한 몫군 $\mathfrak{G}$에서 적은 수의 원소 $S \subset \mathfrak{G}$만 골라도 $\mathcal{P}_s$의 치역들이 목표 공간 $V_Y$ 전체 차원 $d_T$의 $\left(1 - \frac{4}{b^2}\right)$ 이상을 덮는다. 즉, 기둥 A가 만든 짧은 벡터들만으로 거의 전체 공간의 선형독립 기저 $y_1, \dots, y_n$ ($n \approx d_T$)을 뽑아낼 수 있어 공부피 상계 $c = n(\mathcal{M} - m\cdot\mathrm{rem} + \mathcal{L})$을 얻는다.
- **기둥 C — 긴 적분 기저에 대한 공부피 하계 (제7장 증명)**: 지겔-바일·랄리스 공식으로 사슬 부피를 1단계씩 쪼개고, 비교 연산자로 가짜 리프트(False lifts)를 직교 소거하며, 켤레 자기쌍대 갈루아 표현·리벳/테일러-와일스 합동·셀머 군 강하·브뢰유-키신 가군으로 정칙 반원분 비틀림 족 $\theta$를 구성하여 비틀린 격자 곱 공식(정리 3.4)에 대입한다. 그러면 차원의 $\left(1 - \frac{4}{b^2}\right)$ 이상을 채운 임의의 적분 기저 $y$는 반드시 아래쪽 장벽
  $$
  d_T(\mathcal{M} - 3\mathcal{L}) \le c + 2\delta
  $$
  를 만족해야 한다.

이제 제4.3절에서 기둥 A·B의 상계($c, \delta$)를 기둥 C의 하계에 그대로 집어넣는다:

$$
d_T(\mathcal{M} - 3\mathcal{L}) \le d_T(\mathcal{M} + \mathcal{L}) - n(m \cdot \mathrm{rem}) + 2 d_T I_0
$$

양변에 똑같이 버티고 있던 어마어마한 크기의 주 높이항 $d_T \mathcal{M}$이 **한 치의 오차도 없이 정확히 상쇄(Cancellation)되어** 사라진다! 살아남은 항들을 정리하면 **주 부등식(Master inequality)**

$$
m \cdot \mathrm{rem} \le f a \log^5 b
$$

을 얻는다(정리 4.2). 중간 척도 $x_1$에서의 나머지 $R_{q_0}(x_1)$, $R_1(x_1)$은 이미 제2장의 타우버 정리(정리 2.5) 덕분에 $(\log x_1)^{-B} \le x^{-2}$ 이하로 죽어 있으므로, 사슬 길이 $m \approx \sqrt{x}$로 나누는 순간 마침내

$$
R_{q_0}(y) \le y^{-1/2 + \varepsilon}
$$

이 도출되고(정리 4.3), 2단계와 1단계를 거꾸로 타고 올라가 일반화 리만 가설과 리만 가설의 증명이 완결된다.

---

## 3. 주증명(`main_proof/`)의 전체 논리 구조도

아래 다이어그램은 [`main_proof/`](./main_proof/README.md)의 제1장부터 제7장까지가 어떻게 조립되어 최종 정리(GRH 및 RH)로 수렴하는지 보여준다.

```mermaid
flowchart TD
    subgraph Part1["1부: 해석적 환원 (복소해석 · 해석적 정수론)"]
        Ch1["제1장: 서론 및 함수방정식 환원 (명제 1.3: 우반평면 무영점성으로 축소)"]
        Ch2["제2장: 가중 소수 나머지 R_q(y) 분석 (정리 2.3: 단측 무영점 판정법 / 정리 2.5: 다중로그 감쇠)"]
    end

    subgraph Part2["2부: 대수적 무대와 높이 엔진"]
        Ch3_1["제3.1~3.2절: 원분 CM 체 E = K(ζ) 및 허용 데이터 존재성 (정리 3.1: 베렌트 희소 집합 Φ_b)"]
        Ch3_3["제3.3절: 공길이 미적분 · 아델 높이 · 비틀린 격자 곱 공식 (정리 3.4)"]
    end

    subgraph Part3["3부: 세 가지 핵심 산술 기둥 (병렬 구조)"]
        Ch5["제5장 → 정리 A: CM 형식군 가분성 · 반복 시소 항등식 · 헤케 초등인자 (짧은 적분 형식 상계)"]
        Ch6["제6장 → 정리 B: 아서-셀베르그 대각합 · 대역 큰 체 · 열모듈러 덮개 (소수 평행이동 차원 덮개)"]
        Ch7["제7장 → 정리 C: 사슬 행렬식 · 가짜 리프트 소거 · 갈루아/셀머/키신 합동 (긴 적분 기저 하계)"]
    end

    subgraph Closure["4부: 주항 상쇄와 증명의 완결 (제4장)"]
        Star["제4.1~4.3절 (정리 4.2): 주 높이항 d_T · M 완전 상쇄 → 주 부등식 m · rem ≤ f a log⁵ b"]
        Thm43["정리 4.3: 단측 소수 나머지 상계 확립 R_q0(y) ≤ y^(-1/2 + ε)"]
        Final["정리 1.1 & 1.2 완결: 디리클레 L-함수 GRH 및 리만 제타 함수 RH 증명 완료"]
    end

    Ch3_1 --> Ch3_3
    Ch3_3 --> Ch5
    Ch3_3 --> Ch6
    Ch3_3 --> Ch7

    Ch5 --> Star
    Ch6 --> Star
    Ch7 --> Star

    Ch2 --> Thm43
    Star --> Thm43
    Ch1 --> Final
    Thm43 --> Final
```

---

## 4. 수학적 배경지식(`textbook/`)의 흐름도

이 증명을 바닥부터 이해하기 위해 [`textbook/`](./textbook/README.md)은 고등학교 이과 수학에서 출발하여 총 9개 분야(`00`~`08`)로 순차 구조화되어 있다. 아래 구조도는 각 수학 분야가 어떤 순서로 이어지며 주증명의 어느 장을 뒷받침하는지 나타낸다.

```mermaid
flowchart TD
    HS["대한민국 이과 고등학교 수학 (미적분 · 벡터 · 복소수 사칙연산 · 소인수분해)"]

    TB00["textbook/00_bridge: 고교 수학 → 대학 수학 다리 놓기 (복소평면 · 합동식/르장드르 기호 · 군/환/체 · 에르미트 공간/행렬식)"]

    subgraph Stage1["1단계 기초: 해석적 환원 트랙"]
        TB01["textbook/01_complex_analysis: 복소해석학 입문 (정칙/유리형 함수 · 로그 도함수와 유수 · 감마/라플라스 변환)"]
        TB02["textbook/02_analytic_number_theory: 해석적 정수론 (디리클레 L-함수 · 폰 망골트 함수 · 단측 란다우 보조정리 · 타우버 정리)"]
    end

    MP12["🎯 중간 기착지 1: main_proof 제1장 · 제2장 완독"]

    subgraph Stage2["2단계 기초: 수체 · 아델 높이 · 보형 격자 트랙"]
        TB03["textbook/03_algebraic_number_theory: 대수적 정수론과 CM 체 (원분 CM 체 · 소수 분해와 유군 · 베렌트 희소 집합)"]
        TB04["textbook/04_padic_and_adelic_heights: p-진수와 비틀린 격자 높이 (p-진 절댓값 · 유리수 곱 공식 · 스미스 표준형 · 아델 높이)"]
        TB05["textbook/05_unitary_modular_forms_overview: 유니타리 보형 형식과 세타 리프트 개관 (공간 사슬 · 푸앵카레 급수 · M 상쇄 구조)"]
    end

    MP34["🏆 중간 기착지 2 (1차 완주): main_proof 제3장 · 제4장 완독 (전체 증명 논리 완성)"]

    subgraph Stage3["3단계 심화: 세 핵심 기둥 내부 엔진 (원하는 순서로 학습 가능)"]
        TB06["textbook/06_cm_theta_and_seesaw: CM 타원곡선 · 형식군 합동 · 쿠들라 시소 · 스테파노프/슈어 초등인자"]
        TB07["textbook/07_spectral_and_large_sieve: 아서-셀베르그 대각합 · 이산 계열 베셀 커널 · 클루스터만 큰 체 · 탐욕 덮개"]
        TB08["textbook/08_rallis_galois_and_selmer: 지겔-바일/랄리스 공식 · 갈루아 합동 · 셀머 강하 · 브뢰유-키신 가군"]
    end

    MP5["main_proof 제5장 (정리 A 증명) 완독"]
    MP6["main_proof 제6장 (정리 B 증명) 완독"]
    MP7["main_proof 제7장 (정리 C 증명) 완독"]

    HS --> TB00
    TB00 --> TB01
    TB01 --> TB02
    TB02 --> MP12

    MP12 --> TB03
    TB00 --> TB03
    TB00 --> TB04
    TB03 --> TB04
    TB04 --> TB05
    TB05 --> MP34

    MP34 --> TB06
    MP34 --> TB07
    MP34 --> TB08

    TB06 --> MP5
    TB07 --> MP6
    TB08 --> MP7
```

---

## 5. 어디서부터 어떻게 읽어야 하는가? — 독서 안내

### 핵심 추천 전략: '2단계 나선형 독서법 (Two-Pass Reading)'

이 증명을 1장부터 7장까지 배경지식을 전부 쌓은 뒤에 한꺼번에 읽으려 하면, 후반부(5~7장)의 방대한 현대 정수론 도구들을 배우는 도중에 "내가 지금 리만 가설의 어디쯤을 지나고 있는지" 전체 방향 감각을 잃기 쉽다.

다행히 본 증명의 아키텍처는 **제4장에서 정리 A, B, C의 진술만 조합하여 전체 증명을 먼저 완결짓고, 제5·6·7장에서 세 정리를 각각 독립적으로 증명하는 모듈형 구조로** 설계되어 있다. 따라서 모든 독자에게 다음의 **2단계 등반 코스를** 강력히 권한다.

1. **1차 등반 — 주 줄기 완주 코스 (`textbook/00~05` + `main_proof` 1~4장)**
   - 먼저 [`textbook/00_bridge/`](./textbook/00_bridge/README.md) ~ [`textbook/02_analytic_number_theory/`](./textbook/02_analytic_number_theory/README.md)를 읽고 **주증명 [제1장](./main_proof/01_introduction_and_main_results.md)과 [제2장](./main_proof/02_analytic_reduction.md)을** 직접 읽는다. 여기까지 오면 복소평면의 영점 문제가 왜 $R_{q_0}(y) \le y^{-1/2+\varepsilon}$이라는 초등적인 소수 합 상계 문제로 바뀌는지 완전히 자기 것이 된다.
   - 이어서 [`textbook/03_algebraic_number_theory/`](./textbook/03_algebraic_number_theory/README.md) ~ [`textbook/05_unitary_modular_forms_overview/`](./textbook/05_unitary_modular_forms_overview/README.md)를 읽고 **주증명 [제3장](./main_proof/03_admissible_data_and_lattice_heights.md)과 [제4장](./main_proof/04_core_theorems_and_closure.md)을** 읽는다. 정리 A, B, C는 '무엇을 입력받아 어떤 부등식을 출력하는 상자인지' 그 의미만 정확히 이해한 채 받아들이면, 제4장에서 거대 주항 $d_T\mathcal{M}$이 소거되며 일반화 리만 가설이 증명되는 **정상 조망을 먼저 완주할** 수 있다.
2. **2차 등반 — 세 기둥 격파 코스 (`textbook/06~08` + `main_proof` 5~7장)**
   - 전체 퍼즐이 어떻게 맞춰지는지 완벽히 파악한 뒤에는 세 기둥이 왜 참인지 하나씩 뚜껑을 열어 확인할 차례이다.
   - 세 기둥은 서로 논리적으로 독립이므로 순서에 구애받지 않는다:
     - *"소수 거듭제곱 가중치가 대체 어디서 튀어나와 노름을 깎아 주는가?"* 가 가장 궁금하다면 → [`06_cm_theta_and_seesaw/`](./textbook/06_cm_theta_and_seesaw/README.md) 후 **제5장(정리 A)**
     - *"푸앵카레 급수들이 왜 공간 한구석에 몰리지 않고 전체 차원을 덮는가?"* 가 궁금하다면 → [`07_spectral_and_large_sieve/`](./textbook/07_spectral_and_large_sieve/README.md) 후 **제6장(정리 B)**
     - *"와일스의 페르마 정리 기법(갈루아 합동·셀머 군)이 리만 가설 하계에 어떻게 쓰이는가?"* 가 궁금하다면 → [`08_rallis_galois_and_selmer/`](./textbook/08_rallis_galois_and_selmer/README.md) 후 **제7장(정리 C)**

### 독자의 사전지식별 첫 출발점

자신의 현재 수학적 배경에 맞추어 아래 세 출발점 중 하나에서 첫 페이지를 열면 된다.

| 독자 유형 | 추천 첫 출발점 | 초기 학습 요령 |
| :--- | :--- | :--- |
| **고등학교 이과 수학 졸업 독자**<br>(미적분·벡터 기초는 기억나나 대학 수학은 처음인 경우) | [`textbook/00_bridge/`](./textbook/00_bridge/README.md) `01`단원부터 순차 진행 | 복소지수함수 $n^{-s}$의 회전 감각, 합동식, 군·환·체 용어, 에르미트 내적공간을 차근차근 다진 뒤 `01_complex_analysis`로 넘어간다. |
| **이공계 대학 기초 수학 경험 독자**<br>(대학 미적분학·선형대수학은 접했으나 순수수학·정수론은 처음인 경우) | [`textbook/00_bridge/`](./textbook/00_bridge/README.md) 발췌 점검 후 [`textbook/01_complex_analysis/`](./textbook/01_complex_analysis/README.md) 진입 | `00_bridge`에서는 합동식·르장드르 기호(`02`단원)와 에르미트 형식·아다마르/피셔 행렬식 부등식(`04`단원 후반부)만 가볍게 확인하고 곧바로 복소해석학 입문으로 들어간다. |
| **수학과 학부 전공 기초 보유 독자**<br>(복소해석학·현대대수학 학부 과정에 익숙한 경우) | [`textbook/02_analytic_number_theory/`](./textbook/02_analytic_number_theory/README.md) 및 [`main_proof/`](./main_proof/README.md) 제1~2장 병행 | 제1~2장을 바로 따라가면서 단측 란다우 보조정리와 이차 비틀림 분리 논리를 익히고, 이어서 `textbook/03~05`를 통해 원분 CM 체와 비틀린 격자 높이 이론으로 진입한다. |

---

## 6. 프로젝트 디렉토리 구성 및 활용법

```text
grh-proof-kor/
├── README.md                               # 본 입문 안내서 (전체 조감도 및 독서 가이드)
├── AGENTS.md                               # 프로젝트 집필 규칙 및 구조 명세
├── GRH_Proof_EN.tex                        # 영문 자연어 증명 원문 (LaTeX, 총 7장)
├── main_proof/                             # 원문 1장~7장의 한국어 교양 해설 및 증명
│   └── README.md                           # 장별 요약 및 선수 교재 연결표
├── textbook/                               # 증명을 순서대로 따라가기 위한 분야별 기초 이론서
│   ├── README.md                           # 전체 교과서 커리큘럼 안내
│   ├── 00_bridge/                          # 고교 수학 → 대학 수학 다리 놓기 (4개 단원)
│   ├── 01_complex_analysis/                # 복소해석학 입문 (3개 단원, 1~2장 대비)
│   ├── 02_analytic_number_theory/          # 해석적 정수론 (4개 단원, 1~2장 대비)
│   ├── 03_algebraic_number_theory/         # 대수적 정수론과 원분 CM 체 (3개 단원, 3장 대비)
│   ├── 04_padic_and_adelic_heights/        # p-진수, 아델 높이, 비틀린 격자 곱 공식 (3개 단원, 3~4장 대비)
│   ├── 05_unitary_modular_forms_overview/  # 유니타리 보형 형식과 세타 리프트 개관 (3개 단원, 3~4장 대비)
│   ├── 06_cm_theta_and_seesaw/             # CM 형식군, 시소 쌍대성, 헤케 초등인자 (3개 단원, 5장 대비)
│   ├── 07_spectral_and_large_sieve/        # 이산 계열 표현, 대각합 공식, 대역 큰 체 (4개 단원, 6장 대비)
│   └── 08_rallis_galois_and_selmer/        # 지겔-바일/랄리스, 갈루아 합동, 셀머/키신 가군 (4개 단원, 7장 대비)
└── appendix/                               # 본문에서 인용된 기존 고전 정리의 출처 및 증명 해설
    ├── README.md                           # 부록 활용 안내
    ├── 01_analytic_theorems/               # 해석학 · 해석적 정수론 고전 정리
    ├── 02_algebra_and_geometry_theorems/   # 대수학 · 선형대수 · 수의 기하학 · 조합론 정리
    ├── 03_automorphic_and_theta_theorems/  # CM 이론 · 세타 대응 · 보형 표현 · 대각합 공식
    ├── 04_galois_and_padic_hodge_theorems/ # 갈루아 표현 · 셀머 군 · 브뢰유-키신 가군
    └── 05_glossary_and_symbols/            # 전역 기호 사전 및 한-영 수학 용어 대조표
```

### 본문과 부록(`appendix/`), 그리고 AI를 활용한 학습 팁

- **논리 흐름 중심의 역할 분리**: 모든 고전 정리(예: 아다마르 무영점 정리, 지겔-발피시 정리, 아서-셀베르그 대각합 공식 등)를 본문에서 바닥부터 재증명하면 정작 리만 가설 증명의 핵심 논리가 거대한 곁가지에 파묻힌다. 따라서 [`textbook/`](./textbook/README.md)과 [`main_proof/`](./main_proof/README.md)에서는 해당 정리가 **언제, 누구에 의해 증명되었고, 어떤 입력을 받아 어떤 결론을 내놓는지에** 집중하여 논리의 바통을 매끄럽게 이어 주며, 그 정리 자체의 출처와 증명 스케치는 [`appendix/`](./appendix/README.md) 링크로 분리한다.
- **일관된 한-영 용어 병기와 AI 확장성**: 모든 문서는 전문 용어가 등장할 때 `한국어 용어(English Term)`를 병기하고 단계별 전개를 명확히 서술한다. 읽는 도중 특정 수식 변형이나 [`appendix/`](./appendix/README.md)의 요약된 줄이 단번에 와닿지 않는다면, 해당 문단과 수식을 그대로 복사해 AI에게 *"이 식에서 다음 줄로 넘어가는 중간 대수 계산을 고등학교 미적분/선형대수 수준으로 풀어서 보여줘"* 라고 질문함으로써 설명을 원하는 깊이만큼 즉시 확장할 수 있다.
- **점진적 집필**: 본 프로젝트는 한 번에 모든 본문을 기계적으로 찍어내지 않고, [`textbook/`](./textbook/README.md)의 각 단원 초안 설계도를 바탕으로 AI와의 문답과 검증을 거치며 한 걸음씩 채워 나가는 살아있는 공부 기록장이다. 준비가 되었다면 [`textbook/00_bridge/`](./textbook/00_bridge/README.md) 또는 [`textbook/01_complex_analysis/`](./textbook/01_complex_analysis/README.md)를 열고 첫발을 내디뎌 보자.
