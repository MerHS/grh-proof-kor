# 03. 고전적 무영점 영역과 정량적 타우버 정리

> **상태**: 초안 설계 (Draft Blueprint) — 추후 본문 집필 시 아래 절별 구성을 바탕으로 동기·직관적 비유·수식 전개를 완전히 서술한다.
> **상위 목차**: [`textbook/02_analytic_number_theory/`](./README.md) | **이전 단원**: [`02_von_mangoldt_and_abel_summation.md`](./02_von_mangoldt_and_abel_summation.md) | **다음 단원**: [`04_landau_lemma_and_quadratic_twists.md`](./04_landau_lemma_and_quadratic_twists.md)

## 단원 개요

리만 가설은 영점이 $\operatorname{Re}(s) = \frac{1}{2}$까지 전혀 없다고 주장하지만, 1896년 아다마르와 드 라 발레푸생은 적어도 오른쪽 경계선 $\operatorname{Re}(s) = 1$ 아주 살짝 안쪽의 좁은 띠 영역에는 영점이 없음을 이미 증명해 내어 **소수 정리(Prime Number Theorem)를** 해결했다. 본 증명에서는 이 고전적 결과를 정량적 타우버 정리와 결합해, 거대 보조 척도 $x_1$에서의 나머지항 $R_q(x_1)$이 임의의 로그 거듭제곱 $(\log x_1)^{-B}$보다 빠르게 $0$으로 죽어 없어짐(정리 2.5)을 확보한다.

---

## 1. 경계선 $\operatorname{Re}(s) \ge 1$ 무영점 정리와 고전적 무영점 영역

- **도입 동기 및 직관**: $\operatorname{Re}(s) > 1$에서는 오일러 곱이 수렴해 영점이 없지만, 경계선 $\operatorname{Re}(s) = 1 + it$ 위에서는 급수가 아슬아슬하게 진동한다. 드 라 발레푸생이 고안한 마법의 삼각 항등식 $3 + 4\cos\theta + \cos 2\theta = 2(1 + \cos\theta)^2 \ge 0$이 어떻게 $1 + it$의 가상 영점을 $1 + 2it$의 극점과 정면충돌시켜 모순을 이끌어내는지 직관적으로 맛본다.
- **설명할 핵심 개념**:
  - **경계 무영점성(Boundary non-vanishing)**: 모든 디리클레 지표 $\chi$에 대해 $\operatorname{Re}(s) \ge 1$에서 $E_\chi(s) \neq 0$ (특히 $\chi \neq 1$일 때 $L(1, \chi) \neq 0$, 디리클레 산술급수 정리의 핵심)
  - 높이 매개변수 $l$에 따른 **고전적 무영점 영역(Classical zero-free region)** $\{s \in \mathbb{C} : \operatorname{Re}(s) \ge 1 - l^{-25},\; |s| \le e^l\}$
- **다룰 정리 및 보조정리**:
  - **고전적 무영점 영역 및 로그 도함수 상계** (Hadamard 1896, de la Vallée Poussin 1896; 정량형은 Montgomery & Vaughan, *Multiplicative Number Theory I*, 2007 — 세부 유도는 [`appendix/01`](../../appendix/01_analytic_theorems/README.md) 연계): 유한 개의 완비 $L$-함수 족 $E_\psi, E_{\psi\chi_K}$ ($\psi \bmod q$)에 대하여 충분히 큰 실수 $l$에서 영역 $\operatorname{Re}(s) \ge 1 - l^{-25}, |s| \le e^l$ 안에 영점이 전혀 없으며, 각 함수의 로그 도함수는 $\left|\frac{E'(s)}{E(s)}\right| \le 2l^{25}$을 만족한다
  - 이로부터 $l \ge 8\varphi(q) + 2$일 때 $G_q(s)$의 정의식에 삼각부등식을 취해 $\left|\frac{G_q(s)}{s}\right| \le l^{26}$을 얻는 직접 계산
- **이 절을 마치면 이해 가능한 `main_proof` 범위**:
  - [`main_proof` 제2장](../../main_proof/README.md) **2.1절 정리 2.1(2) 전반부**($G_q(s)$가 $\operatorname{Re}(s) \ge 1$에서 정칙인 이유), **2.3절 명제 2.4(2) 증명 전체**, 그리고 [`main_proof` 제4장](../../main_proof/README.md) 4.3절 최종 증명에서 $\rho = 1, \chi \neq 1$인 경우를 $L(1, \chi) \neq 0$으로 즉시 처리하는 단계를 완전히 이해할 수 있다.

---

## 2. 복소 선적분 없는 정량적 타우버 정리(Quantitative Tauberian Theorem)

- **도입 동기 및 직관**: 함수 $R_q(e^v)$를 적분해 뭉개 놓은 라플라스 변환 $g(s)$가 $s = 1$ 왼쪽 살짝 너머까지 얌전하다는 사실로부터, 거꾸로 원래 함수 $R_q(e^v)$ 자체가 $v \to \infty$일 때 작아진다는 결론을 어떻게 끌어낼까? 만약 $R_q(e^v)$가 어느 큰 점 $v_0$에서 불쑥 솟아 있다면, 앞 단원 [`02_von_mangoldt_and_abel_summation.md`](./02_von_mangoldt_and_abel_summation.md)에서 확인한 **립시츠 완만 변화** 때문에 갑자기 꺼지지 못하고 주변 구간 전체에서 계속 높은 값을 유지해야 하며, 그것이 라플라스 변환의 고계 도함수(테일러 계수)에 적발된다는 직관을 설명한다.
- **설명할 핵심 개념**:
  - 아벨 정리(Abelian theorem)와 **타우버 정리(Tauberian theorem)** 의 방향 차이, 그리고 '완만 변화(Slow variation)' 타우버 조건이 왜 필수적인지 설명
  - 뉴먼-코레바르(Newman–Korevaar) 스타일의 해석적 연속 + 코시 테일러 계수 추정 기법(전통적인 페론 복소 선적분 대신 멱급수 계수 경계를 사용하여 형식 검증과 초등적 추적을 동시에 달성하는 원리)
- **다룰 정리 및 보조정리**:
  - **다중로그 감쇠에 대한 정량적 타우버 정리** ([`appendix/01`](../../appendix/01_analytic_theorems/README.md) 연계 및 스케치 제시): 실수 가측함수 $f(v) = R_q(e^v)$가 $|f(v)| \le C e^v$와 립시츠 완만 변화 $|f(v) - f(u)| \le 26(v - u)$ ($0 \le u \le v \le u+1$)를 만족하고, 그 이동 라플라스 변환 $\frac{F(s) - F(1)}{s - 1}$에 등장하는 $F(s)$가 $\operatorname{Re}(s) \ge 1 - l^{-26}, |s| \le e^l$에서 $|F(s)| \le l^{26}$으로 정칙이면, 임의의 자연수 $B \in \mathbb{N}$에 대하여 충분히 큰 모든 $v$에서 $|f(v)| \le v^{-B}$, 즉 $|R_q(y)| \le (\log y)^{-B}$가 성립한다
- **이 절을 마치면 이해 가능한 `main_proof` 범위**:
  - [`main_proof` 제2장](../../main_proof/README.md) **2.3절 정리 2.5(임의 다중로그 감쇠 $|R_q(y)| \le (\log y)^{-B}$)의 진술과 증명 전체**, 그리고 [`main_proof` 제4장](../../main_proof/README.md) **4.3절 정리 4.3 증명에서** $B \ge 24/\delta$로 타우버 정리를 호출해 중간 절단 척도 $x_1 \ge \exp(x^{\delta/12})$에서의 오차를 $|R_{q_0}(x_1)| \le x^{-2}$로 지워 버리는 결정적 트릭을 완벽히 이해할 수 있다.
