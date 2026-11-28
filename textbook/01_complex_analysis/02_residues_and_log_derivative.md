# 02. 영점의 위수, 로그 도함수, 그리고 유수(Residue)

> **상태**: 초안 설계 (Draft Blueprint) — 추후 본문 집필 시 아래 절별 구성을 바탕으로 동기·직관적 비유·수식 전개를 완전히 서술한다.
> **상위 목차**: [`textbook/01_complex_analysis/`](./README.md) | **이전 단원**: [`01_holomorphic_and_meromorphic.md`](./01_holomorphic_and_meromorphic.md) | **다음 단원**: [`03_gamma_and_laplace_mellin.md`](./03_gamma_and_laplace_mellin.md)

## 단원 개요

복소평면의 넓은 바다에서 함수값이 조용히 $0$으로 가라앉는 점(영점)을 직접 찾는 일은 어렵다. 하지만 함수 $f(z)$에 **로그 미분** $\frac{d}{dz}\log f(z) = \frac{f'(z)}{f(z)}$를 씌우면 상황이 역전된다: 모든 영점이 하늘로 솟구치는 **단순극점으로** 변하고, 그 봉우리의 세기인 **유수(Residue)가** 정확히 영점의 중복 개수(위수)라는 자연수 꼬리표를 달고 나타나기 때문이다.

---

## 1. 영점의 위수($\operatorname{ord}_\rho f$)와 국소 인수분해

- **도입 동기 및 직관**: 다항식 $(z - 2)^3(z + 1)$에서 $z = 2$가 $3$중근이듯, 일반 정칙함수에서도 테일러 급수의 첫 번째 영 아닌 항의 차수가 그 영점의 '겹친 횟수'를 정해 준다는 다항식 비유로 시작한다.
- **설명할 핵심 개념**:
  - 항등적으로 $0$이 아닌 정칙함수 $f$의 점 $\rho \in \mathbb{C}$에서의 **영점 위수(Order of vanishing)** $\operatorname{ord}_\rho f \in \{0, 1, 2, \dots\}$
  - $\operatorname{ord}_\rho f = 0 \iff f(\rho) \neq 0$ (무영점 조건의 대수적 표현)
- **다룰 정리 및 보조정리**:
  - 정칙함수의 국소 인수분해 보조정리: $\operatorname{ord}_\rho f = m$이면 점 $\rho$의 열린 근방에서 $h(\rho) \neq 0$인 정칙함수 $h(z)$가 유일하게 존재하여
    $$
    f(z) = (z - \rho)^m h(z)
    $$
    로 인수분해된다 ([`01_holomorphic_and_meromorphic.md`](./01_holomorphic_and_meromorphic.md)의 테일러 급수에서 $(z - \rho)^m$을 묶어 내어 직접 유도)
  - 영점의 고립성: $f \not\equiv 0$이면 $h(\rho) \neq 0$의 연속성에 의해 $\rho$ 주변의 충분히 작은 원판 안에는 $\rho$ 외의 다른 영점이 없다
- **이 절을 마치면 이해 가능한 `main_proof` 범위**:
  - [`main_proof` 제2장](../../main_proof/README.md) 2.1절 정리 2.1 진술의 $\operatorname{ord}_\rho f$ 정의와, 2.2절 정리 2.3 증명에서 $n(\rho) := \sum_{\chi \bmod q_0} \operatorname{ord}_\rho E_\chi = 0$으로부터 모든 지표에 대해 음 아닌 정수 항 $\operatorname{ord}_\rho E_\psi = 0$, 즉 $E_\psi(\rho) \neq 0$을 얻는 논리를 이해할 수 있다.

---

## 2. 로그 도함수 $f'/f$의 마법과 유수(Residue) 계산

- **도입 동기 및 직관**: 로그함수가 곱셈을 덧셈으로 바꾸듯($\log(AB) = \log A + \log B$), 로그 도함수 $\frac{(fg)'}{fg} = \frac{f'}{f} + \frac{g'}{g}$는 복잡한 곱셈 인수들을 각각 독립된 항의 합으로 분해해 준다. 이 성질 덕분에 오일러 곱의 수많은 소수 인자들과 완비 함수의 영점들이 깔끔한 선형 합으로 펼쳐진다.
- **설명할 핵심 개념**:
  - **로그 도함수(Logarithmic derivative)** $\frac{f'(z)}{f(z)}$의 곱셈→덧셈 변환 법칙: $\frac{(f_1 f_2)'}{f_1 f_2} = \frac{f_1'}{f_1} + \frac{f_2'}{f_2}$ 및 $\frac{((z - \rho)^m)'}{(z - \rho)^m} = \frac{m}{z - \rho}$
  - 단순극점(또는 제거가능 특이점)에서의 **유수(Residue)** 정의(본 증명에서는 경로 적분 대신 극한으로 직접 정의하여 초등화함):
    $$
    r(\rho) := \lim_{\substack{z \to \rho \\ z \neq \rho}} (z - \rho)g(z)
    $$
- **다룰 정리 및 보조정리**:
  - 로그 도함수의 극점·유수 정리: 전해석함수 $E(z) \not\equiv 0$에 대하여 $\frac{E'(z)}{E(z)}$는 유리형 함수이며, 임의의 $\rho \in \mathbb{C}$에서
    $$
    \lim_{\substack{z \to \rho \\ z \neq \rho}} (z - \rho)\frac{E'(z)}{E(z)} = \operatorname{ord}_\rho E
    $$
    가 성립한다 ($E(z) = (z - \rho)^m h(z)$를 대입해 $\frac{E'}{E}(z) = \frac{m}{z - \rho} + \frac{h'}{h}(z)$에서 $h'/h$가 $\rho$에서 정칙임을 이용해 3줄 만에 직접 증명)
- **이 절을 마치면 이해 가능한 `main_proof` 범위**:
  - [`main_proof` 제2장](../../main_proof/README.md) **2.1절 정리 2.1(3)의 증명 전체** — $G_q(z)$의 유수 계산으로부터 $g(z) = \frac{G_q(z)/z - c_q}{z - 1}$의 $\rho \neq 1$에서의 유수가 정확히
    $$
    \frac{\sum_{\psi \bmod q}\big(\operatorname{ord}_\rho E_\psi - \operatorname{ord}_\rho E_{\psi\chi_K}\big)}{\varphi(q)\,\rho(1 - \rho)}
    $$
    으로 도출되는 모든 식 변형을 자력으로 따라갈 수 있다.
