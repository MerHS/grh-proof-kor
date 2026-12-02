# 02. 폰 망골트 함수 $\Lambda(n)$, 메르텐스 추정, 아벨 부분합

> **상위 목차**: [`textbook/02_analytic_number_theory/`](./README.md) | **이전 단원**: [`01_zeta_and_dirichlet_l_functions.md`](./01_zeta_and_dirichlet_l_functions.md) | **다음 단원**: [`03_zero_free_region_and_tauberian.md`](./03_zero_free_region_and_tauberian.md)

## 단원 개요

소수의 분포를 처음 공부할 때 가장 먼저 떠올리는 함수는 "$x$ 이하에 소수가 몇 개 있는가"를 직접 세는 소수 계량함수 $\pi(x) = \sum_{p \le x} 1$이다. 하지만 해석적 정수론 논문들과 본 증명의 제2~5장 어디를 펼쳐 보아도 $\pi(x)$는 등장하지 않고, 언제나 소수 $p$와 그 거듭제곱 $p^k$에 가중치 $\log p$를 부여한 **폰 망골트 함수(von Mangoldt function)** $\Lambda(n)$이 그 자리를 대신한다.

왜 수학자들은 $1$씩 정직하게 세는 대신 굳이 $\log p$라는 가중치를 달고 소수의 거듭제곱($4, 8, 9, 16, \dots$)까지 끼워 넣는 것일까? 앞 단원 [`01`단원](./01_zeta_and_dirichlet_l_functions.md)의 오일러 곱에 [`01_complex_analysis/02`단원](../01_complex_analysis/02_residues_and_log_derivative.md)의 로그 도함수 $-\frac{L'}{L}$을 씌워 보면 그 이유가 단 세 줄의 계산으로 명쾌하게 밝혀진다. 나아가 본 단원에서는 불연속적인 계단 부분합을 미적분의 부분적분처럼 매끄러운 적분으로 바꾸어 주는 **아벨 부분합 공식(Abel summation by parts)을** 익혀, 주증명 제2.1절의 소수 나머지 함수 $R_q(y)$에 관한 모든 대수·미적분 항등식을 직접 증명한다.

---

## 1. 폰 망골트 함수 $\Lambda(n)$ 과 $-L'/L$ 의 디리클레 급수 전개

### 1.1 오일러 곱에 로그 미분을 취하면 탄생하는 가중치 $\Lambda(n)$

[`01`단원 2.2절](./01_zeta_and_dirichlet_l_functions.md)에서 디리클레 $L$-함수는 우반평면 $\mathrm{Re}(s) > 1$에서 오일러 곱

$$
L(s, \chi) = \prod_{p \text{ 소수}} \frac{1}{1 - \chi(p)p^{-s}}
$$

으로 인수분해됨을 보았다. [`01_complex_analysis/02`단원](../01_complex_analysis/02_residues_and_log_derivative.md)에서 확인했듯이 $L(s, \chi)$의 영점들을 단순극점의 유수로 읽어 내려면 로그 도함수 $-\frac{L'(s, \chi)}{L(s, \chi)}$를 조사해야 한다(부호 마이너스는 $\mathrm{Re}(s) > 1$에서 계수들을 양수로 맞추기 위해 붙인다).

오일러 곱을 이루는 단일 소수 인자 $f_p(s) := \big(1 - \chi(p)p^{-s}\big)^{-1}$ 하나를 떼어 내어 음의 로그 도함수 $-\frac{f_p'(s)}{f_p(s)}$를 계산해 보자. $\frac{d}{ds}(p^{-s}) = \frac{d}{ds}(e^{-s\log p}) = -(\log p)p^{-s}$이므로 연쇄법칙에 의해

$$
-\frac{f_p'(s)}{f_p(s)} = \frac{\frac{d}{ds}\big(1 - \chi(p)p^{-s}\big)}{1 - \chi(p)p^{-s}} = \frac{\chi(p)(\log p)p^{-s}}{1 - \chi(p)p^{-s}}
$$

이다. 여기서 $|\chi(p)p^{-s}| \le p^{-\mathrm{Re}(s)} < 1$이므로 분모 $\big(1 - \chi(p)p^{-s}\big)^{-1}$을 공비가 $\chi(p)p^{-s}$인 무한등비급수로 펼치고 완전 곱셈성 $\chi(p)^k = \chi(p^k)$를 쓰면 놀라운 식이 나타난다.

$$
-\frac{f_p'(s)}{f_p(s)} = (\log p)\chi(p)p^{-s}\sum_{j=0}^{\infty} \big(\chi(p)p^{-s}\big)^j = \sum_{k=1}^{\infty} (\log p)\chi(p^k)(p^k)^{-s}
$$

이 식을 모든 소수 $p = 2, 3, 5, \dots$에 대해 합산하여 일반항 $n^{-s}$ ($n = 1, 2, 3, \dots$) 순으로 다시 늘어놓아 보자.
- $n = 1$이거나, $n = 6 = 2 \cdot 3$, $n = 12 = 2^2 \cdot 3$처럼 **서로 다른 소인수가 두 개 이상 섞인 합성수는** 어떤 단일 소수의 거듭제곱 $p^k$도 아니므로 위 합에 아예 등장하지 않는다(계수 $0$).
- 오직 $n = 2, 3, 4(=2^2), 5, 7, 8(=2^3), 9(=3^2), \dots$처럼 **단 하나의 소수 $p$의 거듭제곱 $n = p^k$ ($k \ge 1$)일 때만** 정확히 $\log p$라는 계수를 달고 나타난다.

1894년 한스 폰 망골트(Hans von Mangoldt)의 이름을 딴 이 산술 가중치가 바로 **폰 망골트 함수(von Mangoldt function)** $\Lambda : \mathbb{N}_{\ge 1} \to [0, \infty)$이다.

$$
\Lambda(n) := \begin{cases}
\log p, & n = p^k \;\text{($p$는 소수, $k \ge 1$인 정수)}, \\
0, & \text{그 밖의 모든 자연수 ($n = 1$ 또는 서로 다른 두 소수로 나누어지는 수)}.
\end{cases}
$$

예를 들어 처음 열 개의 값을 직접 적어 보면 $\Lambda(1) = 0$, $\Lambda(2) = \log 2$, $\Lambda(3) = \log 3$, $\Lambda(4) = \log 2$ ($\log 4$가 아니라 밑인 소수 $2$의 로그인 $\log 2$임에 주의하자), $\Lambda(5) = \log 5$, $\Lambda(6) = 0$, $\Lambda(7) = \log 7$, $\Lambda(8) = \log 2$, $\Lambda(9) = \log 3$, $\Lambda(10) = 0$이다. 모든 $n \ge 1$에서 $n = p^k \implies p \le p^k = n$이므로 자명하게 $0 \le \Lambda(n) \le \log n$이다.

주증명 제2.1절에서는 홀수 소수 $d$에 대한 르장드르 기호 $\chi_K(n) = \left(\frac{n}{d}\right)$와 양의 정수 법 $q \ge 1$을 고정하고, 비분해 소수 거듭제곱 및 합동류 $n \equiv 1 \pmod q$를 골라내는 가중치들을 다음과 같이 정의한다.

$$
\Lambda_K(n) := \Lambda(n)\big(1 - \chi_K(n)\big), \qquad \lambda_{d,q}(n) := \Lambda_K(n)\mathbf{1}_{n \equiv 1 \pmod q} = \Lambda(n)\big(1 - \chi_K(n)\big)\mathbf{1}_{n \equiv 1 \pmod q}
$$

(`q = 1`일 때는 모든 $n$이 $n \equiv 1 \pmod 1$을 만족하므로 $\lambda_{d,1}(n) = \Lambda_K(n)$이다.) $\chi_K(n) \in \{-1, 0, 1\}$이므로 $0 \le 1 - \chi_K(n) \le 2$이고, 모든 $n \ge 1$에서 $\log n \le n - 1 < n$이므로 다음 초등 부등식이 항상 성립한다.

$$
0 \le \lambda_{d,q}(n) \le \Lambda_K(n) \le 2\Lambda(n) \le 2\log n \le 2n
$$

이제 방금 직관적으로 유도한 $-L'/L$ 급수 공식을 무한 곱의 미분 수렴성 걱정조차 필요 없는 깔끔한 대수적 방법(약수 합 항등식)으로 완벽히 증명하자.

**정리 2.1 (폰 망골트 약수·팩토리얼 항등식과 $-L'/L$ 의 디리클레 급수 전개)**
1. **약수 합 항등식**: 모든 자연수 $n \ge 1$에 대하여 $n$의 양의 약수 $d$들에 걸친 $\Lambda(d)$의 합은 정확히 $\log n$이다.
   $$
   \sum_{d \mid n} \Lambda(d) = \log n
   $$
2. **르장드르 팩토리얼 합 공식**: 모든 자연수 $N \ge 1$에 대하여 다음 항등식이 성립한다($\lfloor x \rfloor$는 $x$ 이하의 최대 정수).
   $$
   \sum_{n=1}^{N} \Lambda(n)\left\lfloor \frac{N}{n} \right\rfloor = \log(N!)
   $$
3. **로그 도함수의 디리클레 급수 공식**: $\mathrm{Re}(s) > 1$인 모든 복소수 $s \in \mathbb{C}$와 임의의 디리클레 지표 $\chi$에 대하여 다음 등식이 절대수렴하며 성립한다.
   $$
   -\frac{L'}{L}(s, \chi) = \sum_{n=1}^{\infty} \Lambda(n)\chi(n)n^{-s} = \frac{\mathbf{1}_{\chi = 1}}{s - 1} - \frac{E_\chi'}{E_\chi}(s)
   $$

**증명.**
(1) $n = 1$이면 양변 모두 $0$이다. $n \ge 2$의 소인수분해를 $n = \prod_{i=1}^r p_i^{a_i}$ ($a_i \ge 1$)라 하자. $n$의 약수 $d$ 중에서 $\Lambda(d) \neq 0$인 약수는 오직 각 소인수의 거듭제곱들인 $d = p_i^k$ ($1 \le i \le r$, $1 \le k \le a_i$)뿐이며, 각각 $\Lambda(p_i^k) = \log p_i$를 기여한다. 따라서
$$
\sum_{d \mid n} \Lambda(d) = \sum_{i=1}^{r} \sum_{k=1}^{a_i} \Lambda(p_i^k) = \sum_{i=1}^{r} a_i \log p_i = \log\left(\prod_{i=1}^{r} p_i^{a_i}\right) = \log n
$$
이다.
(2) $\log(N!) = \sum_{m=1}^N \log m$에 (1)의 $\log m = \sum_{n \mid m}\Lambda(n)$을 대입하고 유한 이중합의 덧셈 순서를 바꾼다. $1 \le m \le N$ 범위에서 고정된 자연수 $n$의 배수($n \mid m$, 즉 $m = jn$)가 몇 개인지 세어 보면 정확히 $j = 1, 2, \dots, \lfloor N/n \rfloor$의 $\lfloor N/n \rfloor$개이다. 그러므로
$$
\log(N!) = \sum_{m=1}^{N} \sum_{n \mid m} \Lambda(n) = \sum_{n=1}^{N} \Lambda(n) \cdot \#\big\{1 \le m \le N : n \mid m\big\} = \sum_{n=1}^{N} \Lambda(n)\left\lfloor \frac{N}{n} \right\rfloor
$$
를 얻는다.
(3) $\mathrm{Re}(s) > 1$에서 $|\Lambda(n)\chi(n)n^{-s}| \le (\log n)n^{-\mathrm{Re}(s)}$이므로, 급수 $L(s, \chi) = \sum_{m=1}^\infty \chi(m)m^{-s}$와 $D(s) := \sum_{d=1}^\infty \Lambda(d)\chi(d)d^{-s}$는 모두 절대수렴하며, $L(s, \chi)$를 항별로 미분하면 $-L'(s, \chi) = \sum_{n=1}^\infty (\log n)\chi(n)n^{-s}$이다. 절대수렴하는 두 급수를 곱해 $n = md$ 별로 묶으면 완전 곱셈성 $\chi(m)\chi(d) = \chi(md) = \chi(n)$과 (1)에 의해
$$
L(s, \chi) D(s) = \left(\sum_{m=1}^{\infty} \chi(m)m^{-s}\right)\left(\sum_{d=1}^{\infty} \Lambda(d)\chi(d)d^{-s}\right) = \sum_{n=1}^{\infty} \chi(n)\left(\sum_{d \mid n} \Lambda(d)\right)n^{-s} = \sum_{n=1}^{\infty} (\log n)\chi(n)n^{-s} = -L'(s, \chi)
$$
가 성립한다. [`01`단원](./01_zeta_and_dirichlet_l_functions.md)에서 $\mathrm{Re}(s) > 1$일 때 $L(s, \chi) \neq 0$임을 보였으므로 양변을 $L(s, \chi)$로 나누면 첫째 등식을 얻고, [`01_complex_analysis/02`단원 2.1절](../01_complex_analysis/02_residues_and_log_derivative.md)에서 이미 증명한 보정 함수 관계식 $-\frac{L'}{L}(s, \chi) = \frac{\mathbf{1}_{\chi=1}}{s - 1} - \frac{E_\chi'}{E_\chi}(s)$가 둘째 등식을 준다. $\square$

### 1.2 실전 대수 검산: 주증명 정리 2.1(1)의 첫 번째 등식 유도

방금 증명한 정리 2.1(3)과 앞 단원의 지표 직교성([`01`단원 정리 1.2](./01_zeta_and_dirichlet_l_functions.md)), 이차 비틀림 비주지표성([`01`단원 정리 1.3(2)](./01_zeta_and_dirichlet_l_functions.md)) 세 가지를 조립하여 주증명 정리 2.1(1)의 첫 번째 등식을 직접 유도해 보자.

홀수 소수 $d \neq 2$와 $\gcd(q, d) = 1$ ($q \ge 1$)에 대하여, 지표 직교성 $\mathbf{1}_{n \equiv 1 \pmod q} = \frac{1}{\varphi(q)}\sum_{\psi \bmod q}\psi(n)$을 $\lambda_{d,q}(n)$의 정의에 대입하면

$$
\lambda_{d,q}(n) = \Lambda(n)\big(1 - \chi_K(n)\big)\frac{1}{\varphi(q)}\sum_{\psi \bmod q} \psi(n) = \frac{1}{\varphi(q)}\sum_{\psi \bmod q}\big(\psi(n) - (\psi\chi_K)(n)\big)\Lambda(n)
$$

이다($\psi$는 법 $q$의 지표이고 $\psi\chi_K$는 법 $qd$의 지표이므로, $d \mid n$인 소수 거듭제곱 $n = d^k$에서도 $\chi_K(d^k) = 0$과 $(\psi\chi_K)(d^k) = 0$이 동시에 성립해 양변 모두 $\Lambda(d^k)\mathbf{1}_{d^k \equiv 1 \pmod q}$로 정확히 일치한다; 또한 주증명 정리 2.1은 제3장의 설정에 맞추어 $d \equiv 7 \pmod 8$로 적혀 있으나 실제 증명에는 홀수 소수 조건 $d \neq 2$와 $\gcd(q, d) = 1$만 쓰인다). 양변에 $n^{-s}$ ($\mathrm{Re}(s) > 1$)를 곱해 모든 $n \ge 1$에 대해 합산하고 정리 2.1(3)을 적용하자.
- 앞쪽의 $\sum_{n=1}^\infty \Lambda(n)\psi(n)n^{-s} = -\frac{L'}{L}(s, \psi) = \frac{\mathbf{1}_{\psi=1}}{s - 1} - \frac{E_\psi'}{E_\psi}(s)$에서는 법 $q$의 주지표 **$\psi = 1$일 때 단 한 번** 극점 항 $\frac{1}{s - 1}$이 나온다.
- 뒤쪽의 $-\sum_{n=1}^\infty \Lambda(n)(\psi\chi_K)(n)n^{-s} = \frac{L'}{L}(s, \psi\chi_K) = -\frac{\mathbf{1}_{\psi\chi_K = 1}}{s - 1} + \frac{E_{\psi\chi_K}'}{E_{\psi\chi_K}}(s)$에서는 [`01`단원 정리 1.3(2)](./01_zeta_and_dirichlet_l_functions.md)에 의해 **어떤 $\psi \bmod q$에 대해서도 $\psi\chi_K$가 법 $qd$의 주지표가 될 수 없으므로** 극점 항이 전부 $0$으로 사라진다.

따라서 모든 $\psi \bmod q$에 대해 합친 식에 상수 $+1 - 1 = 0$을 끼워 넣어 정리하면($\frac{1}{s - 1} + 1 = \frac{1 + (s - 1)}{s - 1} = \frac{s}{s - 1}$이므로):

$$
\begin{aligned}
\sum_{n=1}^{\infty} \lambda_{d,q}(n)n^{-s} &= \frac{1}{\varphi(q)}\left[\frac{1}{s - 1} + \sum_{\psi \bmod q}\left(\frac{E_{\psi\chi_K}'}{E_{\psi\chi_K}}(s) - \frac{E_\psi'}{E_\psi}(s)\right)\right] \\
&= \frac{1}{\varphi(q)}\left(\frac{1}{s - 1} + 1\right) + \underbrace{\frac{1}{\varphi(q)}\left[\sum_{\psi \bmod q}\left(\frac{E_{\psi\chi_K}'}{E_{\psi\chi_K}}(s) - \frac{E_\psi'}{E_\psi}(s)\right) - 1\right]}_{=\, G_q(s)} \\
&= \frac{s}{\varphi(q)(s - 1)} + G_q(s)
\end{aligned}
$$

가 한 치의 빈틈도 없이 도출된다. 왜 $G_q(s)$의 정의 대괄호 끝에 굳이 상수 $-1$이 빼져 있었는지도 이제 투명하게 보인다: 주항 분자를 $1$이 아니라 $s$로 맞추어, 뒤이어 나올 이동 라플라스 변환에서 $\left(\frac{1}{s-1} - \frac{1}{s}\right)\frac{s}{\varphi(q)(s-1)} = \frac{1}{\varphi(q)(s-1)^2}$이 로그 주항의 라플라스 변환과 깔끔히 지워지게 설계한 것이다([`01_complex_analysis/03`단원 2.1절](../01_complex_analysis/03_gamma_and_laplace_mellin.md) 검산 참고).

---

## 2. 초등적 메르텐스·체비쇼프 추정과 아벨 부분합 공식

### 2.1 가중 소수 나머지 함수 $R_q(y)$ 의 두 얼굴과 초등 크기 상계

주증명 제2.1절에서는 양의 실수 $y > 0$와 $r \in \{0, 1\}$에 대하여 부분합 $S_r(y)$와 **가중 소수 거듭제곱 나머지(Weighted prime-power remainder)** $R_q(y)$를 다음과 같이 정의한다($c_q := \mathrm{Re}\,G_q(1)$).

$$
S_r(y) := \frac{1}{y^r}\sum_{n=1}^{\lfloor y \rfloor} \frac{\lambda_{d,q}(n)}{n}\,n^r \quad (r \in \{0, 1\}), \qquad R_q(y) := S_0(y) - S_1(y) - \frac{\log y}{\varphi(q)} - c_q
$$

구체적으로 풀어서 적으면 $S_0(y) = \sum_{n=1}^{\lfloor y \rfloor} \frac{\lambda_{d,q}(n)}{n}$이고 $S_1(y) = \frac{1}{y}\sum_{n=1}^{\lfloor y \rfloor} \lambda_{d,q}(n)$이므로, 두 부분합의 차이는

$$
S_0(y) - S_1(y) = \sum_{n=1}^{\lfloor y \rfloor} \lambda_{d,q}(n)\left(\frac{1}{n} - \frac{1}{y}\right)
$$

이다. 여기서 실수 $u$의 양의 부분 기호 $(u)_+ := \max(u, 0)$을 도입하자. 자연수 $n$에 대해 $\frac{1}{n} - \frac{1}{z} > 0 \iff n < z$이고, $n \ge z$이면($n = z$인 정수점에서도 $\frac{1}{z} - \frac{1}{z} = 0$이므로) 항상 $\left(\frac{1}{n} - \frac{1}{z}\right)_+ = 0$이다. 따라서 합산 상한을 $\lfloor z \rfloor$ 대신 그보다 크거나 같은 **임의의 정수 $A \ge \lfloor z \rfloor$로** 늘려 잡아도 $n > \lfloor z \rfloor$인 항들은 전부 $0$이 되어 똑같은 값을 준다.

$$
R_q(z) = \sum_{n=1}^{A} \lambda_{d,q}(n)\left(\frac{1}{n} - \frac{1}{z}\right)_+ - \frac{\log z}{\varphi(q)} - c_q \qquad (\forall z > 0,\; \forall A \ge \lfloor z \rfloor)
$$

이 양의 부분 표현은 제4장 명제 4.1(2)에서 제5장의 테일러 미분 가분성 합 $s_{\mathrm{fin}}(a, \tau)$를 $R_{q_0}(x)$, $R_{q_0}(x_1)$, $R_1(x_1)$로 정확히 번역하는 열쇠가 된다. 이제 복소해석학 없이 순수 고등학교 부등식만으로 성립하는 세 가지 기본 크기 상계를 정리하자.

**정리 2.2 (초등적 메르텐스 상계, 체비쇼프 상계, $R_q(e^v)$ 지수 성장 상계)**
1. **초등적 메르텐스 상계(Mertens-type bound)**: 모든 자연수 $N \ge 1$에 대하여 다음 부등식이 성립한다.
   $$
   \sum_{n=1}^{N} \frac{\Lambda(n)}{n} \le 2\log N
   $$
2. **체비쇼프 소수 합 상계와 오차 계수 상계** *(P. L. Chebyshev, 1852 — 증명은 [`appendix/01` 무영점 영역 및 체비쇼프 문서](../../appendix/01_analytic_theorems/classical_zero_free_region.md) 참고)*: 모든 실수 $t \ge 0$에 대하여 $\sum_{n \le t} \Lambda(n) \le (\log 4 + 4)t \le 6t$이다. 따라서 계수 오차 함수 $\mathcal{E}_q(t) := \sum_{n=1}^{\lfloor t \rfloor}\lambda_{d,q}(n) - \frac{t}{\varphi(q)}$는 모든 $t \ge 0$에서
   $$
   \big|\mathcal{E}_q(t)\big| \le 13t
   $$
   를 만족한다.
3. **$S_r(e^v)$ 및 $R_q(e^v)$ 의 지수 성장 상계**: 모든 실수 $v \ge 0$와 $r \in \{0, 1\}$에 대하여 $|S_r(e^v)| \le 2e^v$이며,
   $$
   \big|R_q(e^v)\big| \le \big(|c_q| + 5\big)e^v
   $$
   이다.

**증명.**
(1) $1 \le n \le N$인 각 자연수 $n$에 대하여 정수 $k := \left\lfloor \frac{N}{n} \right\rfloor$를 생각하자. $n \le N$이므로 $\frac{N}{n} \ge 1$, 즉 $k \ge 1$이다. 가우스 기호의 정의에 의해 $\frac{N}{n} < k + 1$이고 $k \ge 1$에서 $k + 1 \le 2k$이므로
$$
\frac{N}{n} \le 2\left\lfloor \frac{N}{n} \right\rfloor \qquad (1 \le n \le N)
$$
가 성립한다. 양변에 $\frac{\Lambda(n)}{N} \ge 0$을 곱해 $n = 1$부터 $N$까지 더하고 정리 2.1(2)의 팩토리얼 항등식과 자명한 상계 $N! = 1 \cdot 2 \cdots N \le N^N$ ($\log(N!) \le N\log N$)을 대입하면 단 두 줄 만에 증명이 끝난다.
$$
\sum_{n=1}^{N} \frac{\Lambda(n)}{n} \le \frac{2}{N}\sum_{n=1}^{N} \Lambda(n)\left\lfloor \frac{N}{n} \right\rfloor = \frac{2}{N}\log(N!) \le \frac{2}{N}(N\log N) = 2\log N
$$
(2) 체비쇼프 상계 $\sum_{n \le t}\Lambda(n) \le 6t$와 $0 \le \lambda_{d,q}(n) \le 2\Lambda(n)$에 의해 $0 \le \sum_{n=1}^{\lfloor t \rfloor}\lambda_{d,q}(n) \le 2(6t) = 12t$이다. 또한 $\varphi(q) \ge 1$이므로 $0 \le \frac{t}{\varphi(q)} \le t$이다. 삼각부등식을 취하면 $|\mathcal{E}_q(t)| \le 12t + t = 13t$이다.
(3) $v \ge 0$이고 $1 \le n \le \lfloor e^v \rfloor \le e^v$일 때, 1.1절의 초등 부등식 $\lambda_{d,q}(n) \le 2n$을 쓰면 $\frac{\lambda_{d,q}(n)}{n}\,n^r \le 2 n^r \le 2 e^{vr}$이다. 항의 개수가 $\lfloor e^v \rfloor \le e^v$개이므로
$$
0 \le S_r(e^v) = \frac{1}{e^{vr}}\sum_{n=1}^{\lfloor e^v \rfloor} \frac{\lambda_{d,q}(n)}{n}\,n^r \le \frac{1}{e^{vr}}\cdot \lfloor e^v \rfloor \cdot 2e^{vr} = 2\lfloor e^v \rfloor \le 2e^v
$$
이다. 또한 $v \ge 0$에서 지수함수 접선 부등식 $e^v \ge 1 + v$에 의해 $0 \le \frac{v}{\varphi(q)} \le v \le e^v - 1 < e^v$이고 $|c_q| \le |c_q|e^v$ ($e^v \ge 1$)이므로, 삼각부등식을 적용하면
$$
\big|R_q(e^v)\big| \le |S_0(e^v)| + |S_1(e^v)| + \frac{v}{\varphi(q)} + |c_q| \le 2e^v + 2e^v + e^v + |c_q|e^v = \big(|c_q| + 5\big)e^v
$$
를 얻는다. $\square$

### 2.2 이산 합과 연속 적분의 다리: 아벨 부분합 공식(Abel Summation by Parts)

미적분학의 부분적분법 $\int u\,dv = uv - \int v\,du$는 미분하기 까다로운 함수를 적분하고 미분하기 쉬운 함수로 넘겨 주는 만능 도구이다. 수열의 부분합 $A(t) := \sum_{1 \le k \le t} a_k$에 매끄러운 가중치 $\phi(n)$을 곱해 더한 합 $\sum_{1 \le n \le y} a_n \phi(n)$을 연속 정적분으로 똑같이 넘겨 주는 정리가 바로 1826년 닐스 헨리크 아벨(Niels Henrik Abel)이 도입한 **아벨 부분합 공식(Abel summation by parts)이다.**

**정리 2.3 (유한 및 무한 아벨 부분합 공식)**
복소수 수열 $(a_n)_{n \ge 1}$에 대하여 누적 계단함수 $A(t) := \sum_{1 \le k \le t} a_k$ ($t < 1$이면 $A(t) = 0$)를 정의하자.
1. **유한 구간 아벨 부분합**: 임의의 실수 $y \ge 1$과 닫힌구간 $[1, y]$ 위에서 연속인 도함수 $\phi'$를 갖는 함수 $\phi : [1, y] \to \mathbb{C}$에 대하여 다음 등식이 성립한다.
   $$
   \sum_{1 \le n \le y} a_n \phi(n) = A(y)\phi(y) - \int_1^y A(t)\phi'(t)\,dt
   $$
2. **디리클레 급수의 적분 표현**: 만약 어떤 상수 $C > 0$와 $\alpha \ge 0$에 대하여 모든 $t \ge 1$에서 $|A(t)| \le C t^\alpha$이면, $\mathrm{Re}(w) > \alpha$를 만족하는 모든 복소수 $w \in \mathbb{C}$에서 다음 등식이 성립한다.
   $$
   \sum_{n=1}^{\infty} a_n n^{-w} = w \int_1^{\infty} A(t) t^{-w - 1}\,dt
   $$

**증명.**
(1) $N := \lfloor y \rfloor \ge 1$이라 놓자. 누적합 $A(t)$는 열린 단위 구간 $t \in [k, k + 1)$ 위에서 점프 없이 상수값 $A(k)$를 그대로 유지하고, 마지막 꼬리 구간 $t \in [N, y]$에서도 상수값 $A(N) = A(y)$를 유지한다. 따라서 정적분 $\int_1^y A(t)\phi'(t)\,dt$를 구간별로 쪼개어 계산하면:
$$
\begin{aligned}
\int_1^y A(t)\phi'(t)\,dt &= \sum_{k=1}^{N-1} \int_k^{k+1} A(k)\phi'(t)\,dt + \int_N^y A(N)\phi'(t)\,dt \\
&= \sum_{k=1}^{N-1} A(k)\big(\phi(k + 1) - \phi(k)\big) + A(N)\big(\phi(y) - \phi(N)\big)
\end{aligned}
$$
이다. 이제 우변을 $\phi(n)$ 기준으로 다시 묶어 보자($A(0) := 0$, $a_n = A(n) - A(n - 1)$ 사용). $\phi(1)$ 앞에는 $-A(1) = -(A(1) - A(0)) = -a_1$이 붙고, $2 \le n \le N$인 각 $\phi(n)$ 앞에는 앞 항에서 온 $+A(n - 1)$과 뒤 항에서 온 $-A(n)$이 만나 $A(n - 1) - A(n) = -a_n$이 붙으며, 맨 끝에 $+A(N)\phi(y) = A(y)\phi(y)$만 남는다.
$$
\int_1^y A(t)\phi'(t)\,dt = A(y)\phi(y) - \sum_{n=1}^{N} a_n \phi(n)
$$
이항하면 정확히 (1)의 등식을 얻는다.
(2) $\phi(t) = t^{-w}$ ($\phi'(t) = -w t^{-w-1}$)를 (1)에 대입하면 $\sum_{1 \le n \le y} a_n n^{-w} = A(y)y^{-w} + w\int_1^y A(t)t^{-w-1}\,dt$이다. $\mathrm{Re}(w) > \alpha$이므로 $|A(y)y^{-w}| \le C y^{\alpha - \mathrm{Re}(w)} \to 0$ ($y \to \infty$)이고, 적분 역시 $|A(t)t^{-w-1}| \le C t^{\alpha - \mathrm{Re}(w) - 1}$ ($\alpha - \mathrm{Re}(w) - 1 < -1$)로 절대수렴하므로 $y \to \infty$ 극한을 취하면 즉시 등식이 도출된다. $\square$

### 2.3 아벨 부분합으로 푸는 제2장의 두 핵심 식

정리 2.3의 유한·무한 아벨 부분합 공식에 적절한 수열과 가중치만 대입하면 주증명 제2.1절과 제2.3절의 두 핵심 계산이 저절로 풀린다.

1. **[주증명 정리 2.1(1)](../../main_proof/02_analytic_reduction.md)의 두 번째 등식 (이동 멜린 표현 유도)**:
   $r \in \{0, 1\}$과 $\mathrm{Re}(s) > 2$를 고정하자. 수열을 $a_k := \lambda_{d,q}(k)k^{r-1}$로 놓자. $S_r(t) = t^{-r}\sum_{k=1}^{\lfloor t \rfloor}\lambda_{d,q}(k)k^{r-1}$의 정의에서 앞의 나눗셈 인자가 가우스 기호 $\lfloor t \rfloor^r$이 아니라 연속 실수 변수 $t^r$으로 정의되어 있으므로, 양변에 $t^r$을 곱하면 **모든 실수 $t \ge 1$에서 누적합이 정확히 $A_r(t) = \sum_{k=1}^{\lfloor t \rfloor}\lambda_{d,q}(k)k^{r-1} = t^r S_r(t)$가 된다.** 정리 2.2(3)($t = e^v$)에 의해 $0 \le A_r(t) \le 2 t^{1+r}$이므로 지수 $\alpha = 1 + r$이다. 한편 $\mathrm{Re}(s) > 2$이므로 $w := s + r - 1$로 놓으면 $\mathrm{Re}(w) > 2 + r - 1 = 1 + r = \alpha$가 만족된다. 정리 2.3(2)를 적용하고 $t = e^v$ ($dt = e^v\,dv$)로 로그 치환하면:
   $$
   \begin{aligned}
   \sum_{n=1}^{\infty} \lambda_{d,q}(n)n^{-s} &= \sum_{n=1}^{\infty} \big(\lambda_{d,q}(n)n^{r-1}\big)n^{-(s + r - 1)} \\
   &= (s + r - 1)\int_1^{\infty} \big(t^r S_r(t)\big) t^{-(s + r)}\,dt \\
   &= (s + r - 1)\int_0^{\infty} e^{rv} S_r(e^v) e^{-(s + r)v} e^v\,dv = (s + r - 1)\int_0^{\infty} S_r(e^v)e^{(1-s)v}\,dv
   \end{aligned}
   $$
   이다. $r = 0$일 때 양변을 $s - 1$로 나누면 $\int_0^\infty S_0(e^v)e^{(1-s)v}\,dv = \frac{1}{s - 1}\sum \lambda_{d,q}(n)n^{-s}$이고, $r = 1$일 때 $s$로 나누면 $\int_0^\infty S_1(e^v)e^{(1-s)v}\,dv = \frac{1}{s}\sum \lambda_{d,q}(n)n^{-s}$이다. 두 식을 빼고 [`01_complex_analysis/03`단원 정리 3.2](../01_complex_analysis/03_gamma_and_laplace_mellin.md)와 합치면 주증명 정리 2.1(1) 전체가 완결된다.

2. **주증명 명제 2.4(1) (립시츠 완만 변화 부등식 증명 완료)**:
   이번에는 정리 2.3(1)에 $a_n = \lambda_{d,q}(n)$ ($A(t) = \sum_{n=1}^{\lfloor t \rfloor}\lambda_{d,q}(n)$)과 $\phi(t) = \frac{1}{t}$ ($\phi'(t) = -\frac{1}{t^2}$)를 대입하자.
   $$
   S_0(y) = \sum_{1 \le n \le y} \frac{\lambda_{d,q}(n)}{n} = \frac{A(y)}{y} - \int_1^y A(t)\left(-\frac{1}{t^2}\right)dt = S_1(y) + \int_1^y \frac{A(t)}{t^2}\,dt
   $$
   여기서 주항 로그를 $\frac{\log y}{\varphi(q)} = \int_1^y \frac{dt}{\varphi(q)t} = \int_1^y \frac{t/\varphi(q)}{t^2}\,dt$로 고쳐 쓰면, $R_q(y)$가 계수 오차 $\mathcal{E}_q(t) = A(t) - \frac{t}{\varphi(q)}$의 정적분으로 깔끔하게 표현된다.
   $$
   R_q(y) = S_0(y) - S_1(y) - \frac{\log y}{\varphi(q)} - c_q = \int_1^y \frac{\mathcal{E}_q(t)}{t^2}\,dt - c_q
   $$
   따라서 $1 \le y \le z$인 두 실수에 대하여 상수 $c_q$가 소거되고, 정리 2.2(2)의 $|\mathcal{E}_q(t)| \le 13t$와 구간 내 최소 분모 $t \ge y$를 쓰면
   $$
   \big|R_q(z) - R_q(y)\big| = \left|\int_y^z \frac{\mathcal{E}_q(t)}{t^2}\,dt\right| \le \int_y^z \frac{13t}{t^2}\,dt = \int_y^z \frac{13}{t}\,dt \le \frac{13}{y}(z - y)
   $$
   를 얻는다. 마지막으로 로그 척도에서 $0 \le u \le v \le u + 1$일 때 $y = e^u, z = e^v$를 대입하자. $w := v - u \in [0, 1]$이라 놓으면 지수함수의 맥로린 급수에서($0 \le w \le 1 \implies w^k \le w$이므로)
   $$
   e^w - 1 = w + \sum_{k=2}^{\infty} \frac{w^k}{k!} \le w + w\sum_{k=2}^{\infty} \frac{1}{k!} = w\big(1 + (e - 2)\big) = (e - 1)w < 2w
   $$
   가 성립한다($e \approx 2.718 < 3$). 그러므로
   $$
   \big|R_q(e^v) - R_q(e^u)\big| \le \frac{13}{e^u}(e^v - e^u) = 13\big(e^{v-u} - 1\big) \le 13 \cdot 2(v - u) = 26(v - u)
   $$
   가 되어, $R_q(e^v)$가 단위 길이 이하 구간에서 기울기 상계 $26$을 넘지 못하는 **립시츠 완만 변화(Lipschitz slow variation)** 함수임이 완전히 증명된다.

![폰 망골트 계단합과 실제 가중 소수 나머지 함수의 진동](../../img/02_analytic_number_theory/02_abel_summation_and_remainder.png)

> **그림 2.1**: (a) 폰 망골트 누적합 $\psi(t) = \sum_{n \le t}\Lambda(n)$은 소수 $p$와 소수 거듭제곱 $p^k$에서 $\log p$만큼 불연속적으로 뛰어오르지만, 아벨 부분합 변환 $\int_1^y \frac{A(t)}{t^2}\,dt$를 거치면 미분가능하진 않아도 기울기가 제한된 연속 함수로 매끄럽게 다듬어진다. (b) 홀수 소수 $d = 7$에 대해 실제로 수치 계산한 가중 소수 나머지 함수 $R_1(y)$의 진동 모습. 제2장의 단측 무영점 판정법은 아래쪽 골짜기 진동을 전혀 구속하지 않고 오직 위쪽 붉은 천장 $y^{\beta - 1}$만을 억제하여 리만 가설을 증명한다.

---

## 3. 이 단원을 마치면 바로 읽을 수 있는 주증명(`main_proof/`) 대목

1. **[제2장 2.1절 도입부 전체 및 정리 2.1(1) 증명 완료](../../main_proof/02_analytic_reduction.md)**:
   - $R_q(z)$의 양의 부분 동치식, 초등적 메르텐스 상계 $\sum_{n=1}^N \frac{\Lambda(n)}{n} \le 2\log N$, 지수 성장 상계 $|R_q(e^v)| \le (|c_q| + 5)e^v$, 그리고 정리 2.1(1)의 디리클레 급수 및 이동 멜린(라플라스) 등식 두 개가 모두 완성되었다([`01_complex_analysis/`](../01_complex_analysis/README.md)와 합치면 정리 2.1(3)까지 이미 해결되었다).
2. **[제2장 2.3절 명제 2.4(1) 증명 전체](../../main_proof/02_analytic_reduction.md) 및 제4장 4.3절 정리 4.3 마지막 단락**:
   - 2.3절에서 증명한 $|R_q(z) - R_q(y)| \le \frac{13}{y}(z - y)$와 $|R_q(e^v) - R_q(e^u)| \le 26(v - u)$가 명제 2.4(1)의 증명 전문이며, 제4.3절 정리 4.3 말미에서 정수점 상계 $R_{q_0}(\lfloor y \rfloor) \le C\lfloor y \rfloor^{t_0}$를 연속 실수 변수 $y$로 건너뛰게 해 주는 다리 $R_{q_0}(y) \le R_{q_0}(\lfloor y \rfloor) + \frac{13}{\lfloor y \rfloor}(y - \lfloor y \rfloor)$ 역시 바로 이 식이다.
3. **제4장 4.1절 명제 4.1(1)~(2)의 유한 소수 합 상계와 총 나머지 $\mathrm{rem}$ 분해**:
   - 정리 2.2(1)의 메르텐스 상계를 $\lfloor x_1 \rfloor$에 적용해 $0 \le s_{\mathrm{fin}}(y, \sigma) \le 4y\log x_1 \le y\log b$를 얻고, 2.1절의 양의 부분 표현으로 $\mathrm{rem} = a\big(|\Phi_b|(R_{q_0}(x) - R_{q_0}(x_1)) + |\Phi_a|R_1(x_1)\big)$을 도출하는 계산을 그대로 따라갈 수 있다.

다음 단원인 [`03_zero_free_region_and_tauberian.md`](./03_zero_free_region_and_tauberian.md)에서는 아다마르와 드 라 발레푸생의 **고전적 무영점 영역을** 도입하여 정리 2.1(2)와 명제 2.4(2)를 마무리하고, 방금 증명한 립시츠 완만 변화를 **정량적 타우버 정리에** 결합해 임의 다중로그 감쇠 $|R_q(y)| \le (\log y)^{-B}$(정리 2.5)를 확립한다.
