# 고전적 무영점 영역, 로그 도함수 상계, 정량적 타우버 정리

> **상위 목차**: [`appendix/01_analytic_theorems/`](./README.md) | **연계 교과서**: [`textbook/02_analytic_number_theory/02`단원](../../textbook/02_analytic_number_theory/02_von_mangoldt_and_abel_summation.md), [`03`단원](../../textbook/02_analytic_number_theory/03_zero_free_region_and_tauberian.md)

## 출처 문헌 (References)

- **체비쇼프 소수 합 선형 상계**: Pafnuty L. Chebyshev, *Mémoire sur les nombres premiers*, J. Math. Pures Appl. **17** (1852), 366–390.
- **경계 무영점 정리 및 고전적 무영점 영역**: Jacques Hadamard, *Sur la distribution des zéros de la fonction $\zeta(s)$ et ses conséquences arithmétiques*, Bull. Soc. Math. France **24** (1896), 199–220; Charles-Jean de la Vallée Poussin, *Recherches analytiques sur la théorie des nombres premiers*, Ann. Soc. Sci. Bruxelles **20** (1896), 183–256.
- **무영점 영역 내부의 로그 도함수 상계**: Hugh L. Montgomery & Robert C. Vaughan, *Multiplicative Number Theory I: Classical Theory*, Cambridge Univ. Press (2007), Chapter 6 (Theorem 6.7) & Chapter 11 (Theorem 11.3–11.4).
- **멱급수·해석적 커널에 기반한 정량적 타우버 정리**: Donald J. Newman, *Simple analytic proof of the prime number theorem*, Amer. Math. Monthly **87** (1980), 693–696; Jacob Korevaar, *Tauberian Theory: A Century of Developments*, Springer (2004), Chapter III.

---

## 1. 정리의 정확한 진술

**정리 A (체비쇼프 소수 합 상계, Chebyshev's Bound)**
폰 망골트 함수 $\Lambda(n)$에 대하여 모든 실수 $t \ge 0$에서 다음 선형 상계가 성립한다.

$$
\psi(t) := \sum_{1 \le n \le t} \Lambda(n) \le (\log 4 + 4)t \le 6t
$$

**정리 B (고전적 무영점 영역과 로그 도함수 다항 상계)**
1. **경계선 $\mathrm{Re}(s) \ge 1$ 무영점성**: 임의의 양의 정수 $N \ge 1$과 법 $N$의 모든 디리클레 지표 $\chi$에 대하여, 전해석 보정 함수 $E_\chi(s)$($\chi = 1$일 때 $(s - 1)L(s, 1)$, $\chi \neq 1$일 때 $L(s, \chi)$)는 닫힌 반평면 $\mathrm{Re}(s) \ge 1$ 위의 모든 점에서 $E_\chi(s) \neq 0$이다. 특히 비주지표 $\chi \neq 1$에 대하여 항상 $L(1, \chi) \neq 0$이다.
2. **고정된 지표 족의 무영점 영역 및 로그 도함수 경계**: 고정된 유한 개의 디리클레 지표들로 이루어진 전해석 보정 함수 족 $\mathcal{F}$(주증명에서는 고정된 $q, d$에 대한 $2\varphi(q)$개의 함수 $E_\psi, E_{\psi\chi_K}$)가 주어졌다고 하자. 그러면 충분히 큰 모든 실수 $l$에 대하여 영역
   $$
   \Omega_{25}(l) := \big\{s \in \mathbb{C} : \mathrm{Re}(s) \ge 1 - l^{-25},\; |s| \le e^l\big\}
   $$
   위에서 모든 $E \in \mathcal{F}$는 영점을 갖지 않으며($E(s) \neq 0$), 각 함수의 로그 도함수는 다음 상계를 만족한다.
   $$
   \left|\frac{E'(s)}{E(s)}\right| \le 2 l^{25} \qquad (\forall s \in \Omega_{25}(l),\; \forall E \in \mathcal{F})
   $$

**정리 C (테일러 계수 추정에 기반한 다중로그 정량적 타우버 정리)**
실수 가측함수 $f : [0, \infty) \to \mathbb{R}$와 복소함수 $F(s)$가 다음 세 조건을 만족한다고 가정하자.
1. **지수 성장 상계와 이동 라플라스 표현**: 어떤 상수 $C > 0$에 대하여 모든 $v \ge 0$에서 $|f(v)| \le C e^v$이고, $\mathrm{Re}(s) > 2$인 모든 $s$에서 $\int_0^\infty f(v)e^{(1-s)v}\,dv = \frac{F(s) - F(1)}{s - 1}$이다.
2. **립시츠 완만 변화(Lipschitz slow variation)**: 어떤 상수 $M_0 > 0$(주증명에서는 $M_0 = 26$)에 대하여 $0 \le u \le v \le u + 1$일 때마다 $|f(v) - f(u)| \le M_0(v - u)$이다.
3. **좁은 무영점 영역에서의 정칙성과 다항 성장**: 충분히 큰 모든 실수 $l$에 대하여 $F(s)$는 영역 $\{s \in \mathbb{C} : \mathrm{Re}(s) \ge 1 - l^{-26},\; |s| \le e^l\}$ 위에서 정칙이며 $|F(s)| \le l^{26}$을 만족한다.

그러면 임의의 자연수 $B \in \mathbb{N}$에 대하여, $v \to +\infty$일 때 충분히 큰 모든 $v$에서 다음 감쇠 부등식이 성립한다.

$$
|f(v)| \le \frac{1}{v^B}
$$

---

## 2. 핵심 증명 스케치 1: 이항계수 소인수분해를 통한 체비쇼프 상계 유도

1. 자연수 $m \ge 1$에 대하여 중심 이항계수 $\binom{2m}{m} = \frac{(2m)!}{(m!)^2}$은 이항전개 $(1 + 1)^{2m} = \sum_{k=0}^{2m} \binom{2m}{k}$의 한 항이므로 $\binom{2m}{m} \le 2^{2m} = 4^m$을 만족한다. 양변에 자연로그를 취하고 르장드르 공식 $\log(N!) = \sum_{n \le N} \Lambda(n)\lfloor N/n \rfloor$을 대입하면
   $$
   \sum_{n \le 2m} \Lambda(n)\Big(\lfloor 2m/n \rfloor - 2\lfloor m/n \rfloor\Big) = \log\binom{2m}{m} \le m\log 4
   $$
   이다.
2. 모든 실수 $u \ge 0$에서 $\lfloor 2u \rfloor - 2\lfloor u \rfloor \in \{0, 1\} \ge 0$이므로 좌변의 모든 항이 음이 아니다. 특히 $m < n \le 2m$ 구간에서는 $\lfloor 2m/n \rfloor = 1$, $\lfloor m/n \rfloor = 0$이어서 계수가 정확히 $1$이 된다. 따라서 구간 $(m, 2m]$만 남기면 $\psi(2m) - \psi(m) \le m\log 4$를 얻는다.
3. 일반 실수 $t \ge 1$에 대하여 절반씩 줄어드는 구간들의 망원합 $\psi(t) = \sum_{j=0}^K \big(\psi(t/2^j) - \psi(t/2^{j+1})\big)$에 위 차분 상계(실수 절단 오차 $\log t$ 보정 포함)를 적용해 등비급수 $1 + \frac{1}{2} + \frac{1}{4} + \cdots = 2$로 합산하면 모든 $t \ge 0$에서 여유 있게 $\psi(t) \le (\log 4 + 4)t \le (1.3863 + 4)t < 6t$가 도출된다.

---

## 3. 핵심 증명 스케치 2: 드 라 발레푸생의 삼각 부등식과 무영점 영역

### Step 1: $3 + 4\cos\theta + \cos 2\theta \ge 0$ 트릭과 경계 무영점성

모든 실수 각도 $\theta \in \mathbb{R}$에 대하여 배각 공식 $\cos 2\theta = 2\cos^2\theta - 1$을 쓰면 다음 항등식이 성립한다.

$$
3 + 4\cos\theta + \cos 2\theta = 3 + 4\cos\theta + (2\cos^2\theta - 1) = 2(1 + \cos\theta)^2 \ge 0
$$

이제 $\sigma > 1$과 $t \in \mathbb{R}$ ($t \neq 0$ 또는 $\chi^2 \neq 1$)를 고정하자. 디리클레 지표 $\chi(n) = e^{i\alpha_n}$ ($\gcd(n, N) = 1$)에 대하여 $\theta_n := \alpha_n - t\log n$이라 놓으면 $\mathrm{Re}\big(\chi(n)n^{-(\sigma + it)}\big) = n^{-\sigma}\cos\theta_n$이고 $\mathrm{Re}\big(\chi^2(n)n^{-(\sigma + 2it)}\big) = n^{-\sigma}\cos 2\theta_n$이다. 위 삼각 부등식에 $\Lambda(n)n^{-\sigma} \ge 0$을 곱해 모든 $n \ge 1$에 대해 더하면

$$
3\left(-\frac{L'}{L}(\sigma, \chi_0)\right) + 4\left(-\mathrm{Re}\frac{L'}{L}(\sigma + it, \chi)\right) + \left(-\mathrm{Re}\frac{L'}{L}(\sigma + 2it, \chi^2)\right) \ge 0
$$

을 얻는다($\chi_0$는 법 $N$의 주지표).
- 만약 $s_0 = 1 + it$가 $L(s, \chi)$의 위수 $m \ge 1$인 영점이라면, $\sigma \to 1^+$일 때 첫째항은 주지표의 단순극점 때문에 $\frac{3}{\sigma - 1} + O(1)$로 양의 무한대로 가지만, 둘째항은 영점의 양수 유수 앞에 마이너스($-4$)가 붙어 **$-\frac{4m}{\sigma - 1} + O(1) \le -\frac{4}{\sigma - 1} + O(1)$로** 더 가파르게 음의 무한대로 떨어진다. 셋째항은 $\chi^2$이 비주지표이거나 $2t \neq 0$이면 $1 + 2it$에서 극점이 없으므로(오직 영점만 가능해 $-\mathrm{Re}\frac{L'}{L} \le O(1)$) 위로 치솟지 못한다. 합치면 좌변이 $\frac{3 - 4m}{\sigma - 1} + O(1) \to -\infty$가 되어 $\ge 0$이라는 사실에 모순된다.
- 마지막 남은 예외인 실수이면서 이차 지표($t = 0$, $\chi^2 = \chi_0$, $\chi \neq \chi_0$)에서의 $L(1, \chi) \neq 0$은 디리클레 유수 공식(Class number formula) 또는 란다우의 비음수 합성곱 급수 $A(n) = \sum_{d \mid n}\chi(d) \ge 0$($n = m^2$일 때 $\ge 1$)에 단측 란다우 원리를 적용해 초등적으로 완결된다.

### Step 2: 정량적 무영점 폭과 로그 도함수 경계

위 부등식을 아다마르 곱 전개의 영점 합 $\mathrm{Re}\frac{E'}{E}(s) = B + \sum_\rho \mathrm{Re}\frac{1}{s - \rho}$과 결합해 정량화하면, 고정된 법 $q, d$에 대하여 $1$에서의 유한 개 가능한 실수 영점 거리까지 포함한 양수 상수 $c_0 > 0$가 존재하여 $\mathrm{Re}(s) \ge 1 - \frac{c_0}{\log(|t| + 4)}$에 영점이 없다. $|s| \le e^l$이면 $\log(|t| + 4) \le l + 2$이므로, 충분히 큰 $l$에서는 고전적인 로그 역수 폭 $\frac{c_0}{l + 2}$이 다항 역수 폭 $l^{-25}$보다 훨씬 넓다($l^{-25} \ll \frac{c_0}{l + 2}$). 나아가 무영점 원판 내부에서 $\mathrm{Re}\log E(w)$의 상계에 보렐-카라테오도리 보조정리(Borel–Carathéodory lemma: 정칙함수의 실수부 상계로부터 도함수 절댓값 상계를 반지름 역수 배로 뽑아내는 코시 적분 부등식)를 반지름 $r \asymp l^{-25}$ 원판에 적용하면 $\left|\frac{E'}{E}(s)\right| \ll l \cdot l^{25}$ 대신 더 넓은 무영점 반지름 $\frac{c_0}{2l}$ 원판 위에서 $\left|\frac{E'}{E}(s)\right| \ll l^2 \le 2l^{25}$이 넉넉한 여유를 두고 성립한다.

---

## 4. 핵심 증명 스케치 3: 멱급수 계수 추정에 기반한 정량적 타우버 정리

전통적인 해석적 정수론에서는 페론 공식(Perron's formula)으로 세로 직선을 따라 복소 선적분 경로를 왼쪽 무영점 영역으로 밀어 넣는다. 반면 본 증명(및 Lean 4 형식화)은 복소 경로 적분 이론 없이 **정칙함수의 테일러 급수 계수 부등식만으로** 동일한 다중로그 감쇠를 얻는다.

1. **유한 절단 라플라스 변환과의 차이 함수**: 큰 절단 시간 $V > 0$에 대하여 전해석함수 $g_V(s) := \int_0^V f(v)e^{(1-s)v}\,dv$를 빼면, $\mathrm{Re}(s) > 2$에서 꼬리 적분은 $\int_V^\infty f(v)e^{(1-s)v}\,dv = g(s) - g_V(s)$이다(여기서 $g(s) = \frac{F(s) - F(1)}{s - 1}$은 $s = 1$의 제거가능 특이점을 메우면 $\{s : \mathrm{Re}(s) \ge 1 - l^{-26}, |s| \le e^l\}$ 전체에서 정칙이다).
2. **코시 테일러 계수 추정과 다항식 커널 근사**: 뉴먼의 다항식 가중치(또는 중심 $s_0 > 1$에서의 테일러 급수 계수 $a_n = \frac{1}{n!}(g - g_V)^{(n)}(s_0)$)를 생각하자. $g(s)$가 $\mathrm{Re}(s) = 1$ 왼쪽으로 $\delta_l = l^{-26}$만큼 더 들어간 영역까지 정칙이고 $|g(s)| \le \mathrm{poly}(l)$로 제어되므로, [`cauchy_analyticity_and_gamma_function.md`](./cauchy_analyticity_and_gamma_function.md)의 코시 계수 부등식을 $\mathrm{Re}(s) = 1$을 살짝 넘어가는 원판 사슬(또는 뉴먼 가중치 $e^{R(s-1)}\big(1 + \frac{(s-1)^2}{R^2}\big)^K$의 멱급수 계수 비교)에 적용하면 가중 꼬리 적분과 짧은 창 평균 $\int_V^{V+h} f(v)\,dv$가 임의의 고정된 $B$에 대해 $O(V^{-B-1})$ 수준으로 작아짐을 얻는다(무영점 폭 $l^{-26}$과 높이 $e^l$의 균형 $\exp(-c V^{\frac{1}{27}}) \ll V^{-2B-2}$ 덕분이다).
3. **립시츠 완만 변화에 의한 점별 감쇠 확정**: 만약 어떤 큰 점 $v_0$에서 $|f(v_0)| > v_0^{-B}$라면(예: $f(v_0) > \delta := v_0^{-B}$), 조건 2의 립시츠 부등식 $|f(v) - f(v_0)| \le M_0|v - v_0|$ 때문에 길이 $h := \frac{\delta}{2M_0}$인 구간 $[v_0, v_0 + h]$ 전체에서 $f(v) \ge \frac{\delta}{2}$로 버텨야 한다. 그러면 구간 적분 크기가 $\int_{v_0}^{v_0+h} f(v)\,dv \ge \frac{\delta^2}{4M_0} = \frac{v_0^{-2B}}{4M_0}$ 이상이 되어, Step 2에서 얻은 더 빠른 평균 감쇠 상계 $o(v_0^{-2B})$와 정면으로 충돌한다. 따라서 충분히 큰 모든 $v$에서 $|f(v)| \le v^{-B}$이다.

---

## 5. 주증명(`main_proof/`)에서의 활용 위치

1. **[제2장 2.1절 정리 2.1(2)](../../main_proof/02_analytic_reduction.md) 및 [제4장 4.3절 완결 증명](../../main_proof/04_core_theorems_and_closure.md)**: 정리 B(1)의 경계 무영점성으로부터 $G_q(s)$가 $\mathrm{Re}(s) \ge 1$에서 정칙임을 얻고, 제4.3절에서 $\rho = 1, \chi \neq 1$인 경우를 $L(1, \chi) \neq 0$으로 즉시 처리한다.
2. **[제2장 2.3절 명제 2.4(1)~(2)](../../main_proof/02_analytic_reduction.md)**: 정리 A의 체비쇼프 상계 $\psi(t) \le 6t$로부터 $|\mathcal{E}_q(t)| \le 13t$와 립시츠 조건 $|R_q(e^v) - R_q(e^u)| \le 26(v - u)$를 유도하고, 정리 B(2)로부터 $\left|\frac{G_q(s)}{s}\right| \le l^{26}$을 도출한다.
3. **[제2장 2.3절 정리 2.5](../../main_proof/02_analytic_reduction.md) 및 [제4장 4.3절 정리 4.3 증명](../../main_proof/04_core_theorems_and_closure.md)**: 정리 C를 $f(v) = R_q(e^v)$, $F(s) = G_q(s)/s$에 적용하여 $|R_q(y)| \le (\log y)^{-B}$를 확립하고, 제4.3절에서 $B \ge 24/\delta$를 대입해 중간 척도 $x_1$의 오차항 $|R_{q_0}(x_1)|, |R_1(x_1)| \le x^{-2}$을 소거한다.
