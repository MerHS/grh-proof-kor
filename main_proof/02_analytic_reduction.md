# 제2장. 해석적 환원: 가중 소수 거듭제곱 나머지와 단측 무영점 판정법

> **상위 목차**: [`main_proof/`](./README.md) | **원문 대응**: [`GRH_Proof_EN.tex`](../GRH_Proof_EN.tex) Section 2 | **이전 장**: [제1장: 서론 및 주정리](./01_introduction_and_main_results.md) | **선수 교재**: [`01_complex_analysis/`](../textbook/01_complex_analysis/README.md), [`02_analytic_number_theory/`](../textbook/02_analytic_number_theory/README.md) | **다음 장**: [제3장: 허용 데이터, 원분 CM 체, 비틀린 격자 높이 이론](./03_admissible_data_and_lattice_heights.md)

---

## 장 개요: '양쪽 진동 억제'에서 '위쪽 천장 하나만 누르기'로의 전환

[제1장](./01_introduction_and_main_results.md)의 명제 1.3을 통해 일반화 리만 가설과 리만 가설은 모두 **"우반평면 $\mathrm{Re}(s) > \frac{1}{2}$에서 모든 디리클레 $L$-함수 $L(s, \chi)$가 영점을 갖지 않는다($\chi = 1, s = 1$ 제외)"** 는 단 하나의 목표로 압축되었다. 그렇다면 제3장~제7장의 대수적·산술적 도구들이 이 복소해석학의 영점 문제를 해결하려면 어떤 모양의 다리가 놓여야 할까?

고전 해석적 정수론에서 우반평면 $\mathrm{Re}(s) > \beta$ ($\beta > \frac{1}{2}$)에 영점이 없다는 사실은 소수 거듭제곱 합의 나머지 오차 $R_q(y)$가 위아래 양쪽으로 모두 작다는 **양측 절댓값 상계** $|R_q(y)| \le y^{\beta - 1}$과 동치이다. 그러나 유리수 곱 공식($\log|q| + \sum_p \log|q|_p = 0$)과 행렬식 높이 부등식 같은 대수적 장벽은 본질적으로 한 방향의 부등식($0 \le \cdots$)만을 생산할 뿐, 오차가 음수 방향으로 내려가는 골짜기까지 동시에 막아 주지는 못한다.

제2장의 핵심 돌파구는 바로 **절댓값 기호를 과감히 벗겨 내고 오직 위쪽 천장만 누르는 단측 상계(One-sided upper bound)**
$$
R_{q_0}(y) \le y^{\beta - 1}
$$
만으로 복소 우반평면 $\mathrm{Re}(\rho) > \beta$ 전체의 무영점성이 도출된다는 **단측 무영점 판정법(정리 2.3)을** 확립하는 데 있다. 이를 위해 제2장은 세 단계의 정밀한 해석적 장치를 차례로 조립한다.

1. **2.1절 (정리 2.1 — 이동 멜린·라플라스 변환과 유수 공식)**: 홀수 소수 $d$에 대한 르장드르 기호 $\chi_K(n) = \left(\frac{n}{d}\right)$를 결합한 가중치 $\lambda_{d,q}(n)$과 나머지 함수 $R_q(y)$를 정의하고, 로그 치환 $y = e^v$ 위에서 이동 라플라스 변환 $g(s) = \int_0^\infty R_q(e^v)e^{(1-s)v}\,dv$를 계산한다. 그 결과 $s = 1$의 극점은 제거가능 특이점으로 깨끗이 지워지고, 임의의 점 $\rho \neq 1$ ($\mathrm{Re}(\rho) > 0$)에서의 유수 분자에 원래 $L$-함수의 영점 위수 $\mathrm{ord}_\rho E_\psi$와 이차 비틀림 $L$-함수의 영점 위수 $-\mathrm{ord}_\rho E_{\psi\chi_K}$가 반대 부호로 나타난다.
2. **2.2절 (보조정리 2.2 & 정리 2.3 — 이차 비틀림 분리와 단측 란다우 잠금)**: 큰 체 영점 밀도 추정을 이용해 검사하고 싶은 유한 높이 직사각형 안에서는 방해꾼 $\mathrm{ord}_s E_{\chi\chi_K}$가 전부 $0$이 되도록 깨끗한 보조 소수 $d \equiv d_0 \pmod{q_0}$를 고른다(보조정리 2.2(1)). 그러면 실수축 위의 유수가 $r(x) \ge 0$으로 고정되며, 여기에 단측 상계를 비음수 적분 대상 $h(v) = e^{(\beta-1)v} - f(v) \ge 0$으로 뒤집는 **단측 란다우 보조정리(보조정리 2.2(2))를** 결합해 $\mathrm{Re}(\rho) > \beta$ 전체에서 극점(즉 $L(\rho, \psi)$의 영점)이 존재할 수 없음을 증명한다.
3. **2.3절 (명제 2.4 & 정리 2.5 — 립시츠 완만 변화와 임의 다중로그 감쇠)**: 체비쇼프 상계로 $R_q(e^v)$의 기울기가 $26$ 이하임을 보이고, 고전적 무영점 영역에서의 로그 도함수 상계와 복소 선적분 없는 정량적 타우버 정리를 결합하여 모든 자연수 $B \in \mathbb{N}$에 대해 $|R_q(y)| \le (\log y)^{-B}$가 성립함을 증명한다. 이 결과는 훗날 제4.3절에서 초지수적 보조 척도 $x_1$에 매달린 잔여 오차 $|R_{q_0}(x_1)|, |R_1(x_1)|$을 $x^{-2}$ 이하로 지워 버리는 핵심 도구로 쓰인다.

---

## 2.1 가중 소수 거듭제곱 나머지와 멜린 표현 (Weighted Prime-Power Remainders and the Mellin Representation)

### 기본 가중치, 평균 로그 도함수 $G_q(s)$, 나머지 함수 $R_q(x)$ 의 정의

홀수 소수 $d$와 양의 정수 법 $q \ge 1$을 고정하자. [`02_analytic_number_theory/02`단원 1.1절](../textbook/02_analytic_number_theory/02_von_mangoldt_and_abel_summation.md)과 [`00_bridge/02`단원 3.1절](../textbook/00_bridge/02_modular_arithmetic_and_primes.md)에서 다룬 바와 같이 $\Lambda(n)$을 **폰 망골트 함수(von Mangoldt function)** (소수 거듭제곱 $n = p^k$일 때 $\log p$, 그 외에는 $0$), $\chi_K(n) := \left(\frac{n}{d}\right)$를 법 $d$에 대한 **르장드르 기호(Legendre symbol)** 라 하고, 합동류 가중치와 부분합을 다음과 같이 정의한다.
$$
\lambda_{d,q}(n) := \Lambda(n)\big(1 - \chi_K(n)\big)\mathbf{1}_{n \equiv 1 \pmod q}, \qquad S_r(y) := \frac{1}{y^r}\sum_{n=1}^{\lfloor y \rfloor} \frac{\lambda_{d,q}(n)}{n}\,n^r \quad (r \in \{0, 1\},\; y > 0)
$$
특히 $q = 1$일 때는 모든 자연수 $n$이 $n \equiv 1 \pmod 1$을 만족하므로 $\Lambda_K(n) := \lambda_{d,1}(n) = \Lambda(n)\big(1 - \chi_K(n)\big)$으로 표기한다.

> **동기 및 산술적 직관**: 왜 단순한 $\Lambda(n)$ 대신 인자 $\big(1 - \chi_K(n)\big)\mathbf{1}_{n \equiv 1 \pmod q}$를 곱했을까? 제3장 이후 등장할 허수 이차체 $K = \mathbb{Q}(\sqrt{-d})$에서 $\chi_K(p) = +1$인 분해 소수에서는 $1 - \chi_K(p) = 0$이 되어 항이 사라지고, **$\chi_K(p) = -1$인 비분해 관성 소수에서만** $1 - \chi_K(p) = 2$로 살아남는다. 바로 이 비분해 소수들이 제5장의 CM 타원곡선 형식군 테일러 미분 계수에서 거대한 $p$-진 가분성 이득을 만들어 내는 주인공들이며, 합동 조건 $n \equiv 1 \pmod q$는 법 $q$의 디리클레 지표들을 분리해 내는 산술 필터이다.

다음으로 법 $q$ (또는 법 $qd$)의 디리클레 지표 $\psi$에 대하여, $s = 1$ 극점을 곱셈으로 제거한 **전해석 보정 $L$-함수(Entire completed/corrected $L$-function)** $E_\psi(s)$를
$$
E_\psi(s) := \begin{cases}
(s - 1)L(s, \psi), & \psi = 1 \text{ (주지표)}, \\
L(s, \psi), & \psi \neq 1 \text{ (비주지표)}
\end{cases}
$$
로 정의한다([`02_analytic_number_theory/01`단원 2.2절](../textbook/02_analytic_number_theory/01_zeta_and_dirichlet_l_functions.md)). 이를 바탕으로 **평균 로그 도함수(Averaged logarithmic derivative)** $G_q(s)$와 **가중 소수 거듭제곱 나머지(Weighted prime-power remainder)** $R_q(x)$를 다음과 같이 정의한다:
$$
G_q(s) := \frac{1}{\varphi(q)}\left[\sum_{\psi \bmod q}\left(\frac{E_{\psi\chi_K}'}{E_{\psi\chi_K}}(s) - \frac{E_\psi'}{E_\psi}(s)\right) - 1\right], \qquad R_q(x) := S_0(x) - S_1(x) - \frac{\log x}{\varphi(q)} - c_q
$$
여기서 상수항은 $c_q := \mathrm{Re}\,G_q(1)$로 둔다.

### 양의 부분 동치 표현과 초등적 크기 추정 검산

본격적인 정리에 앞서 원문 2.1절 도입부가 제시하는 네 가지 기초 관계식을 하나씩 직접 확인하자([`02_analytic_number_theory/02`단원 2.1절](../textbook/02_analytic_number_theory/02_von_mangoldt_and_abel_summation.md) 상세 참조).

1. **양의 부분 $(\cdot)_+$ 동치 표현**:
   실수 $u$에 대해 $(u)_+ := \max(u, 0)$이라 쓰자. 임의의 양수 $z > 0$와 정수 $A \ge \lfloor z \rfloor$를 잡으면, 자연수 $n$에 대해 $\frac{1}{n} - \frac{1}{z} > 0 \iff 1 \le n < z$이고 $n \ge z$일 때는(정수점 $n = z$에서도 $\frac{1}{z} - \frac{1}{z} = 0$이므로) 항상 $\left(\frac{1}{n} - \frac{1}{z}\right)_+ = 0$이다. 한편 정의로부터 $S_0(z) - S_1(z) = \sum_{n=1}^{\lfloor z \rfloor}\lambda_{d,q}(n)\left(\frac{1}{n} - \frac{1}{z}\right)$이므로, 합산 상한을 임의의 $A \ge \lfloor z \rfloor$까지 늘려도 같은 식을 얻는다:
   $$
   R_q(z) = \sum_{n=1}^{A} \lambda_{d,q}(n)\left(\frac{1}{n} - \frac{1}{z}\right)_+ - \frac{\log z}{\varphi(q)} - c_q
   $$
   이 식은 제4장 명제 4.1(2)에서 고정된 큰 상한 $A = a$ 아래의 유한 소수 가분성 합을 $R_{q_0}(x)$, $R_{q_0}(x_1)$, $R_1(x_1)$로 번역할 때 그대로 대입된다.

2. **메르텐스형 상계 (Mertens-type bound)**:
   $|\chi_K(n)| \le 1$이므로 모든 $n \ge 1$에서 $0 \le \lambda_{d,q}(n) \le 2\Lambda(n) \le 2\log n \le 2n$이다. 또한 자연수 $N \ge 1$에 대하여 르장드르 팩토리얼 합 항등식([`02_analytic_number_theory/02`단원 정리 2.1(2)](../textbook/02_analytic_number_theory/02_von_mangoldt_and_abel_summation.md))에 의해 $\sum_{n=1}^N \Lambda(n)\lfloor N/n \rfloor = \log(N!) \le N\log N$이고, $1 \le n \le N$일 때 $k := \lfloor N/n \rfloor \ge 1$은 $\frac{N}{n} < k + 1 \le 2k = 2\lfloor N/n \rfloor$을 만족하므로 양변에 $\frac{\Lambda(n)}{N}$을 곱해 더하면 다음 상계를 얻는다:
   $$
   \sum_{n=1}^{N} \frac{\Lambda(n)}{n} \le \frac{2}{N}\sum_{n=1}^{N} \Lambda(n)\left\lfloor \frac{N}{n} \right\rfloor = \frac{2}{N}\log(N!) \le 2\log N
   $$

3. **$R_q(e^v)$ 의 지수 성장 상계**:
   $r \in \{0, 1\}$과 $v \ge 0$에 대하여 $1 \le n \le \lfloor e^v \rfloor$이면 $\frac{\lambda_{d,q}(n)}{n}\,n^r \le 2 n^r \le 2 e^{vr}$이다. 항이 $\lfloor e^v \rfloor \le e^v$개이므로
   $$
   \big|S_r(e^v)\big| \le \frac{\lfloor e^v \rfloor \cdot 2 e^{vr}}{e^{vr}} = 2\lfloor e^v \rfloor \le 2 e^v
   $$
   이다. 또한 $\varphi(q) \ge 1$과 접선 부등식 $1 + v \le e^v$로부터 $0 \le \frac{v}{\varphi(q)} \le v \le e^v - 1 < e^v$이고 $|c_q| \le |c_q|e^v$이므로, 삼각부등식에 의해 모든 $v \ge 0$에서 다음 지수 상계가 성립한다:
   $$
   \big|R_q(e^v)\big| \le |S_0(e^v)| + |S_1(e^v)| + \frac{v}{\varphi(q)} + |c_q| \le \big(|c_q| + 5\big)e^v
   $$

4. **$q = 1$일 때 상수 $c_1$과 오일러-마스케로니 상수 $\gamma$**:
   $q = 1$이면 $\varphi(1) = 1$이고 유일한 지표는 주지표 $\psi = 1$($E_1(s) = (s - 1)\zeta(s)$)이며, 비틀림 지표 $\chi_K = (\cdot/d)$는 법 $d$ ($d$는 홀수 소수)에서 비주지표이므로 $E_{\chi_K}(s) = L(s, \chi_K)$이다. [`02_analytic_number_theory/01`단원 1.2절](../textbook/02_analytic_number_theory/01_zeta_and_dirichlet_l_functions.md)에서 증명했듯이 $E_1(1) = 1$, $E_1'(1) = \gamma$(오일러-마스케로니 상수 $\gamma \approx 0.57721566\dots$)여서 $\frac{E_1'}{E_1}(1) = \gamma$이므로, $G_1(1) = \frac{L'}{L}(1, \chi_K) - \gamma - 1$의 실수부를 취하면 다음 공식을 얻는다:
   $$
   c_1 = -1 - \left(\gamma - \mathrm{Re}\frac{L'}{L}(1, \chi_K)\right)
   $$

---

### 정리 2.1 ($G_q(s)$의 멜린 표현과 극점 구조)

소수 $d$가 $d \equiv 7 \pmod 8$을 만족하고 양의 정수 $q \ge 1$이 $\gcd(q, d) = 1$을 만족한다고 하자. 항등적으로 $0$이 아닌 해석함수 $f$가 점 $\rho$에서 갖는 영점의 위수(Order of vanishing)를 $\mathrm{ord}_\rho f$로 표기한다. 그러면 다음이 성립한다.

1. $\mathrm{Re}(s) > 1$인 모든 복소수 $s$에 대하여
   $$
   \sum_{n=1}^{\infty} \lambda_{d,q}(n)n^{-s} = \frac{s}{\varphi(q)(s - 1)} + G_q(s)
   $$
   이고, $\mathrm{Re}(s) > 2$인 모든 복소수 $s$에 대하여 이동 멜린(라플라스) 표현
   $$
   \int_0^{\infty} R_q(e^v)e^{(1-s)v}\,dv = \frac{G_q(s)/s - c_q}{s - 1}
   $$
   이 성립한다.
2. 함수 $G_q(s)$는 닫힌 반평면 $\mathrm{Re}(s) \ge 1$ 위에서 정칙이며 $G_q(1) \in \mathbb{R}$을 만족한다. 따라서 $G_q(1) = c_q$이다.
3. $g(s) := \frac{G_q(s)/s - c_q}{s - 1}$이라 놓자. 함수 $v \mapsto R_q(e^v)$는 가측함수로서 모든 $v \ge 0$에서 $|R_q(e^v)| \le (|c_q| + 5)e^v$를 만족하며, $g$는 복소평면 $\mathbb{C}$ 전체 위의 유리형 함수로 확장된다. 반평면 $\mathrm{Re}(\rho) > 0$에서 $g$는 기껏해야 단순극점만을 가지며, $\rho = 1$에서의 특이점은 제거가능 특이점(유수 $0$)이고 $\rho \neq 1$에서의 유수는 다음과 같다:
   $$
   \lim_{\substack{z \to \rho \\ z \neq \rho}} (z - \rho)g(z) = \frac{\sum_{\psi \bmod q}\big(\mathrm{ord}_\rho E_\psi - \mathrm{ord}_\rho E_{\psi\chi_K}\big)}{\varphi(q)\,\rho(1 - \rho)}
   $$

> **가정에 관한 해설 노트**: 원문 정리 2.1은 제2.2절·제3.1절의 매개변수 체계에 맞추어 $d \equiv 7 \pmod 8$로 진술하고 있으나, 아래 증명에서 실제로 쓰이는 $d$의 성질은 오직 **$d \neq 2$(홀수 소수)와 $\gcd(q, d) = 1$** 뿐이다. 이 때문에 뒤이어 나오는 정리 2.5에서는 임의의 홀수 소수 $d \neq 2$ ($\gcd(q, d) = 1$)에 대하여 정리 2.1(1)~(2)를 그대로 호출할 수 있다.

---

### 정리 2.1의 증명 및 단계별 해설

#### (1) 디리클레 급수 분해와 이동 멜린(라플라스) 적분 등식

1. **아벨 부분합을 통한 $S_r(e^v)$ 적분 연결**:
   $r \in \{0, 1\}$과 $\mathrm{Re}(s) > 2$를 고정하자. 임의의 실수 $t \ge 1$에 대하여 누적합 $\sum_{k=1}^{\lfloor t \rfloor} \lambda_{d,q}(k)k^{r-1}$은 $S_r(t)$의 정의에 의해 정확히 $t^r S_r(t)$와 같고, 자연수 $n$에서는 $\sum_{k=1}^n \lambda_{d,q}(k)k^{r-1} = n^r S_r(n) \le 2 n^{1+r}$이다. $\mathrm{Re}(s) > 2$이면 $\mathrm{Re}(s + r - 1) > 1 + r$이므로 아벨 부분합 공식([`02_analytic_number_theory/02`단원 정리 2.3(2)](../textbook/02_analytic_number_theory/02_von_mangoldt_and_abel_summation.md))을 적용하고 $t = e^v$ ($dt = e^v\,dv$)로 치환하면 다음 식을 얻는다:
   $$
   \begin{aligned}
   \sum_{n=1}^{\infty} \lambda_{d,q}(n)n^{-s}
   &= (s + r - 1)\int_1^{\infty} \left(\sum_{k=1}^{\lfloor t \rfloor} \lambda_{d,q}(k)k^{r-1}\right) t^{-(s + r)}\,dt \\
   &= (s + r - 1)\int_0^{\infty} \big(e^{rv} S_r(e^v)\big) e^{-(s+r)v} e^v\,dv = (s + r - 1)\int_0^{\infty} S_r(e^v)e^{(1-s)v}\,dv
   \end{aligned}
   $$
2. **디리클레 지표 직교성과 이차 비틀림 비주지표성 적용**:
   한편 $\mathrm{Re}(s) > 1$에서 법 $q$에 대한 디리클레 지표들의 직교성 $\mathbf{1}_{n \equiv 1 \pmod q} = \frac{1}{\varphi(q)}\sum_{\psi \bmod q}\psi(n)$ ([`02_analytic_number_theory/01`단원 정리 1.2](../textbook/02_analytic_number_theory/01_zeta_and_dirichlet_l_functions.md))을 $\lambda_{d,q}(n)$에 대입하면 모든 $n \ge 1$에서
   $$
   \lambda_{d,q}(n) = \frac{1}{\varphi(q)}\sum_{\psi \bmod q}\big(\psi(n) - (\psi\chi_K)(n)\big)\Lambda(n)
   $$
   이다($\gcd(q, d) = 1$이므로 $d \mid n$인 소수 거듭제곱에서도 $\chi_K(n) = 0$, $(\psi\chi_K)(n) = 0$이 되어 양변 모두 $\Lambda(n)\mathbf{1}_{n \equiv 1 \pmod q}$로 정확히 일치한다).
   이제 로그 도함수의 디리클레 급수 공식 $-\frac{L'}{L}(s, \chi) = \sum_{n=1}^\infty \Lambda(n)\chi(n)n^{-s} = \frac{\mathbf{1}_{\chi=1}}{s - 1} - \frac{E_\chi'}{E_\chi}(s)$ ([`02_analytic_number_theory/02`단원 정리 2.1(3)](../textbook/02_analytic_number_theory/02_von_mangoldt_and_abel_summation.md))를 대입한다. 여기서 $d \neq 2$인 홀수 소수에 법 $d$의 이차비잉여가 존재하고 $\gcd(q, d) = 1$이므로, 어떤 $\psi \bmod q$에 대해서도 법 $qd$의 비틀림 지표 $\psi\chi_K$는 절대 주지표가 될 수 없다([`02_analytic_number_theory/01`단원 정리 1.3(2)](../textbook/02_analytic_number_theory/01_zeta_and_dirichlet_l_functions.md)). 따라서 극점 항 $\frac{1}{s - 1}$은 오직 앞쪽 합의 주지표 $\psi = 1$에서 단 한 번만 기여한다. 대괄호 안에 $+1 - 1 = 0$을 보태어 정리하면:
   $$
   \begin{aligned}
   \sum_{n=1}^{\infty} \lambda_{d,q}(n)n^{-s}
   &= \frac{1}{\varphi(q)}\left[\frac{1}{s - 1} + 1 + \sum_{\psi \bmod q}\left(\frac{E_{\psi\chi_K}'}{E_{\psi\chi_K}}(s) - \frac{E_\psi'}{E_\psi}(s)\right) - 1\right] \\
   &= \frac{s}{\varphi(q)(s - 1)} + G_q(s)
   \end{aligned}
   $$
3. **$R_q(e^v)$ 의 이동 라플라스 변환 조립 및 주항 상쇄**:
   $\mathrm{Re}(s) > 2$에서 $R_q(e^v) = S_0(e^v) - S_1(e^v) - \frac{v}{\varphi(q)} - c_q$의 양변에 $e^{(1-s)v}$를 곱해 $[0, \infty)$ 위에서 적분하자. 1단계의 공식에서 $r = 0$일 때 양변을 $s - 1$로 나누고, $r = 1$일 때 양변을 $s$로 나누며, 기본 라플라스 적분 $\int_0^\infty v^k e^{(1-s)v}\,dv = \frac{k!}{(s - 1)^{k+1}}$ ($k = 0, 1$; [`01_complex_analysis/03`단원 정리 3.2](../textbook/01_complex_analysis/03_gamma_and_laplace_mellin.md))을 대입하면($\frac{1}{s - 1} - \frac{1}{s} = \frac{1}{s(s - 1)}$이므로):
   $$
   \begin{aligned}
   \int_0^{\infty} R_q(e^v)e^{(1-s)v}\,dv
   &= \left(\frac{1}{s - 1} - \frac{1}{s}\right)\left(\frac{s}{\varphi(q)(s - 1)} + G_q(s)\right) - \frac{1}{\varphi(q)(s - 1)^2} - \frac{c_q}{s - 1} \\
   &= \frac{1}{\varphi(q)(s - 1)^2} + \frac{G_q(s)}{s(s - 1)} - \frac{1}{\varphi(q)(s - 1)^2} - \frac{c_q}{s - 1} \\
   &= \frac{G_q(s)/s - c_q}{s - 1}
   \end{aligned}
   $$
   두 개의 $\frac{1}{\varphi(q)(s - 1)^2}$ 주항이 한 치의 오차도 없이 상쇄되어 (1)의 두 등식이 모두 증명되었다.

#### (2) $\mathrm{Re}(s) \ge 1$ 정칙성과 실해석 항등 정리에 의한 $G_q(1) = c_q$ 도출

아다마르와 드 라 발레푸생(1896)의 고전적 경계 무영점 정리([`02_analytic_number_theory/03`단원 정리 3.1(1)](../textbook/02_analytic_number_theory/03_zero_free_region_and_tauberian.md), [`appendix/01` 고전적 무영점 영역 문서](../appendix/01_analytic_theorems/classical_zero_free_region.md))에 의해 모든 $E_\psi$와 $E_{\psi\chi_K}$는 닫힌 반평면 $\mathrm{Re}(s) \ge 1$ 위에서 영점을 갖지 않는다. 따라서 몫으로 이루어진 $G_q(s)$는 $\mathrm{Re}(s) \ge 1$에서 정칙이다.

이제 $F(s) := \frac{G_q(s)}{s} - c_q$라 놓자. $F(s)$ 역시 $\mathrm{Re}(s) \ge 1$에서 정칙이므로 실수 반직선 $[1, \infty)$로 제한한 허수부 함수 $\mathrm{Im}\,F : [1, \infty) \to \mathbb{R}$는 연결 구간 $[1, \infty)$ 위의 실해석함수(Real-analytic function)이다. 그런데 $x > 2$인 모든 실수에서 (1)의 적분 공식에 의해 피적분함수가 순수한 실수이므로
$$
F(x) = (x - 1)\int_0^{\infty} R_q(e^v)e^{(1-x)v}\,dv \in \mathbb{R} \qquad (\forall x > 2)
$$
이다. 즉 열린 부분구간 $(2, \infty)$ 위에서 $\mathrm{Im}\,F(x) = 0$으로 항등적으로 사라진다. 따라서 실해석함수의 항등 정리([`01_complex_analysis/01`단원 정리 1.2(2)](../textbook/01_complex_analysis/01_holomorphic_and_meromorphic.md))에 의해 연결 구간 $[1, \infty)$ 전체에서 $\mathrm{Im}\,F(x) = 0$이다. 끝점 $x = 1$을 대입하면($c_q = \mathrm{Re}\,G_q(1) \in \mathbb{R}$이므로) $\mathrm{Im}\,G_q(1) = \mathrm{Im}\,F(1) = 0$이 되어 $G_q(1) \in \mathbb{R}$이고 $G_q(1) = c_q$임이 확립된다.

#### (3) 유리형 확장, $s = 1$ 제거가능 특이점, 그리고 단순극점 유수 공식

조각별 연속인 함수 $v \mapsto R_q(e^v)$는 가측함수이고 앞서 확인했듯 $|R_q(e^v)| \le (|c_q| + 5)e^v$ ($v \ge 0$)를 만족한다. 또한 각 $E_\chi$는 항등적으로 $0$이 아닌 전해석함수이므로 $G_q(s)$와 $g(s) = \frac{G_q(s)/s - c_q}{s - 1}$은 모두 $\mathbb{C}$ 전체 위의 유리형 함수이다.

임의의 복소수 $\rho \in \mathbb{C}$에서 로그 도함수의 유수 극한 공식 $(z - \rho)\frac{E_\chi'}{E_\chi}(z) \to \mathrm{ord}_\rho E_\chi$ ([`01_complex_analysis/02`단원 정리 2.2](../textbook/01_complex_analysis/02_residues_and_log_derivative.md))를 $G_q(z)$에 적용하면
$$
\lim_{\substack{z \to \rho \\ z \neq \rho}} (z - \rho)G_q(z) = \frac{1}{\varphi(q)}\sum_{\psi \bmod q}\big(\mathrm{ord}_\rho E_{\psi\chi_K} - \mathrm{ord}_\rho E_\psi\big)
$$
이다. 이제 $\mathrm{Re}(\rho) > 0$인 점들을 두 경우로 나누어 확인한다.
- **$\rho = 1$인 경우**: (2)에 의해 $F(z) = \frac{G_q(z)}{z} - c_q$는 $z = 1$에서 정칙이고 $F(1) = G_q(1) - c_q = 0$이다. 따라서
  $$
  \lim_{\substack{z \to 1 \\ z \neq 1}} (z - 1)g(z) = \lim_{z \to 1} F(z) = F(1) = 0
  $$
  이므로 [`01_complex_analysis/01`단원 정리 1.3(1)](../textbook/01_complex_analysis/01_holomorphic_and_meromorphic.md)에 의해 $\rho = 1$은 **제거가능 특이점** (유수 $0$)이다.
- **$\rho \neq 1$ ($\mathrm{Re}(\rho) > 0$)인 경우**: $\rho \neq 0$이고 $\rho - 1 \neq 0$이므로 $\rho(\rho - 1) \neq 0$이다. 극한을 취하고 분모의 $\rho - 1 = -(1 - \rho)$에서 마이너스 부호를 분자로 올려 두 영점 위수의 순서를 뒤집으면:
  $$
  \lim_{\substack{z \to \rho \\ z \neq \rho}} (z - \rho)g(z) = \lim_{\substack{z \to \rho \\ z \neq \rho}} \frac{(z - \rho)G_q(z)/z - (z - \rho)c_q}{z - 1} = \frac{\sum_{\psi \bmod q}\big(\mathrm{ord}_\rho E_\psi - \mathrm{ord}_\rho E_{\psi\chi_K}\big)}{\varphi(q)\,\rho(1 - \rho)}
  $$
  이 극한값이 유한한 복소수로 존재한다는 사실로부터 $g$가 점 $\rho$에서 **기껏해야 단순극점만을** 가짐([`01_complex_analysis/01`단원 정리 1.3](../textbook/01_complex_analysis/01_holomorphic_and_meromorphic.md))까지 동시에 증명된다. $\square$

---

## 2.2 이차 비틀림 극점 분리와 단측 무영점 판정법 (Quadratic-Twist Pole Separation and the One-Sided Zero-Free Criterion)

### 핵심 아이디어: 왜 단측 부등식 하나가 복소 반평면 전체의 극점을 지우는가?

정리 2.1(3)의 유수 공식을 들여다보자. 실수 구간 $x \in (\beta, 1)$ ($\beta > \frac{1}{2}$) 위에서 분모 $\varphi(q)\,x(1 - x) > 0$은 양수이다. 만약 분자에 방해꾼 항 $-\mathrm{ord}_\rho E_{\psi\chi_K}$만 없다면, 유수 분자는 음이 아닌 정수들의 합 $\sum_\psi \mathrm{ord}_x E_\psi \ge 0$이 되어 실수축 위에서 항상 유수가 $r(x) \ge 0$을 만족하게 된다.

바로 여기서 제2장의 2단 잠금장치([`02_analytic_number_theory/04`단원](../textbook/02_analytic_number_theory/04_landau_lemma_and_quadratic_twists.md))가 작동한다(그림 2.1 참조).
1. **이차 비틀림 극점 분리 (보조정리 2.2(1))**: 검사할 목표 복소수 $\rho$ ($\mathrm{Re}(\rho) > \beta$)가 주어질 때마다, 높이 $T = |\mathrm{Im}(\rho)|$까지의 유한 띠 영역 안에서 모든 방해꾼 $E_{\chi\chi_K}$가 영점을 하나도 갖지 않도록 깨끗한 보조 소수 $d \equiv d_0 \pmod{q_0}$를 선택한다.
2. **단측 란다우 보조정리 (보조정리 2.2(2))**: 단측 상계 $f(v) \le e^{(\beta - 1)v}$를 비음수 함수 $h(v) := e^{(\beta - 1)v} - f(v) \ge 0$으로 뒤집는다. 만약 수렴횡좌표 $\sigma_c > \beta$라면 토넬리 정리에 의해 실수축 점 $s = \sigma_c$에 반드시 $g$의 극점이 막혀 있어야 하는데, $h(v) \ge 0$에서 오는 우극한 부호 **$r(\sigma_c) \le 0$** 과 위에서 확보한 **$r(\sigma_c) \ge 0$** 이 정면으로 충돌하여 $r(\sigma_c) = 0$(극점 소멸) 모순을 일으킨다. 따라서 $\sigma_c \le \beta$가 강제되어 허수 높이에 관계없이 반평면 $\mathrm{Re}(s) > \beta$ 전체에서 모든 극점이 사라진다.

![단측 여유분 함수와 이차 비틀림 극점 분리 및 단측 란다우 잠금](../img/main_proof/02_remainder_and_pole_cancellation.png)

> **그림 2.1**: (a) 실제 홀수 소수 $d = 23 \equiv 7 \pmod 8$에 대한 가중 나머지 $f(v) = R_1(e^v)$와 단측 상계 천장 $e^{(\beta - 1)v}$. $f(v)$가 음수 골짜기로 내려갈수록 비음수 여유분 $h(v) = e^{(\beta - 1)v} - f(v) \ge 0$은 오히려 더 넉넉한 양수가 되므로 아래쪽 하한 추정이 전혀 필요 없다. (b) 검사 목표점 $\rho$에 맞추어 $T = |\mathrm{Im}(\rho)|$ 높이의 청정 영역을 갖는 보조 소수 $d \equiv d_0 \pmod{q_0}$를 고르면, 실수축 전체가 청정 영역 한가운데에 포함되어 가상 수렴횡좌표 $\sigma_c > \beta$에서 $r(\sigma_c) \le 0$과 $r(\sigma_c) \ge 0$의 2중 부호 잠금이 작동한다.

---

### 보조정리 2.2 (이차 비틀림 극점 분리와 단측 란다우 보조정리)

1. **이차 비틀림 극점 분리 (Quadratic-Twist Pole Separation)**: 양의 정수 $q_0$가 $8 \mid q_0$를 만족하고, 정수 $d_0 \equiv 7 \pmod 8$가 $\gcd(d_0, q_0) = 1$을 만족하며, $\beta > \frac{1}{2}$이고 $T \ge 0$라 하자. 그러면 합동 조건 $d \equiv d_0 \pmod{q_0}$를 만족하는 어떤 소수 $d$가 존재하여, 법 $q_0$에 대한 모든 디리클레 지표 $\chi$와 $\mathrm{Re}(s) \ge \beta$, $|\mathrm{Im}(s)| \le T$를 만족하는 모든 복소수 $s \in \mathbb{C}$에 대하여 ($\chi_K = (\cdot/d)$일 때)
   $$
   E_{\chi\chi_K}(s) \neq 0
   $$
   이 성립한다.
2. **단측 란다우 보조정리 (One-Sided Landau Lemma)**: 실수 $\beta > 0$라 하고, 가측함수 $f : [0, \infty) \to \mathbb{R}$가 모든 $v \ge 0$에서 $|f(v)| \le C e^v$를 만족하며 어떤 $v_0 \ge 0$ 이상의 모든 $v \ge v_0$에서 $f(v) \le e^{(\beta - 1)v}$를 만족한다고 하자. 그 이동 라플라스 변환 $g(s) := \int_0^\infty f(v)e^{(1-s)v}\,dv$ ($\mathrm{Re}(s) > 2$)가 $\mathrm{Re}(s) > 0$ 위의 유리형 함수로 확장되고, $\mathrm{Re}(s) > \beta$에서 기껏해야 단순극점만을 가지며, 모든 실수 $x > \beta$에서 점 $x$의 유수 $r(x) := \lim_{z \to x,\, z \neq x}(z - x)g(z)$가 $\mathrm{Re}\,r(x) \ge 0$을 만족한다고 가정하자. 그러면 $g$는 **반평면 $\mathrm{Re}(s) > \beta$ 전체에서 정칙이다** (특히 $\mathrm{Re}(\rho) > \beta$인 모든 $\rho$에 대하여 $r(\rho) = 0$이다).

---

### 보조정리 2.2의 증명 및 단계별 해설

#### (1) 큰 체 영점 밀도 추정과 비둘기집 원리에 의한 깨끗한 소수 $d$ 선택

상한 $D$ 이하에서 합동 조건 $d \equiv d_0 \pmod{q_0}$를 만족하는 소수 $d$들을 생각하자. $\gcd(d_0, q_0) = 1$이므로 등차수열의 소수 정리에 의해 이러한 후보 소수들의 개수는 $\gg \frac{D}{\log D}$로 증가한다.

반면 $\beta > \frac{1}{2}$인 유한 직사각형 $[\beta, 1] \times [-T, T]$ 내부에서는 이차 비틀림 족에 대한 **큰 체 영점 밀도 추정(Large-sieve zero-density estimate)** (Matti Jutila, 1981; D. R. Heath-Brown, 1995 — 정확한 진술과 증명 스케치는 [`appendix/01` 이차 비틀림 영점 밀도 문서](../appendix/01_analytic_theorems/quadratic_twist_zero_density.md) 참고)에 의해, 모든 $\chi \bmod q_0$와 $d \le D$에 걸친 $E_{\chi\chi_K}$의 영점 총개수가 어떤 양수 상수 $\delta > 0$에 대하여 기껏해야 $O(D^{1 - \delta})$ 이하이다.

충분히 큰 $D$를 택하면 거듭제곱 절약 덕분에
$$
O(D^{1 - \delta}) < \#\big\{d \le D \text{ 소수} : d \equiv d_0 \pmod{q_0}\big\}
$$
가 성립하므로, 비둘기집 원리([`00_bridge/03`단원 3.1절](../textbook/00_bridge/03_sets_groups_rings_fields.md))에 의해 유한 개의 비틀림 함수 $E_{\chi\chi_K}$ ($\chi \bmod q_0$) 모두가 직사각형 $[\beta, 1] \times [-T, T]$ 안에 단 하나의 영점도 갖지 않는 소수 $d \equiv d_0 \pmod{q_0}$가 적어도 하나 존재한다. 여기에 $\mathrm{Re}(s) \ge 1$에서의 고전적 무영점성을 합치면 전체 반무한 영역 $\{\mathrm{Re}(s) \ge \beta,\; |\mathrm{Im}(s)| \le T\}$ 위에서 $E_{\chi\chi_K}(s) \neq 0$이다.

#### (2) 비음수 여유분 함수 $h(v)$ 와 수렴횡좌표 부호 충돌 논증

1. **비음수 함수 $h(v)$ 와 수렴횡좌표 $\sigma_c$ 설정**:
   $h(v) := e^{(\beta - 1)v} - f(v)$로 놓으면 모든 $v \ge v_0$에서 **$h(v) \ge 0$이다.** 수렴횡좌표를
   $$
   \sigma_c := \inf\left\{\sigma \in \mathbb{R} : \int_{v_0}^{\infty} h(v)e^{(1-\sigma)v}\,dv < \infty\right\} \le \max(2, \beta)
   $$
   로 정의한다([`01_complex_analysis/03`단원 2.3절](../textbook/01_complex_analysis/03_gamma_and_laplace_mellin.md)). $\mathrm{Re}(s) > \max(2, \beta)$에서 $H(s) := \int_{v_0}^\infty h(v)e^{(1-s)v}\,dv$를 전개하면 $\int_{v_0}^\infty e^{(\beta-s)v}\,dv = \frac{e^{(\beta-s)v_0}}{s - \beta}$와 $\int_{v_0}^\infty f = g(s) - \int_0^{v_0} f$에 의해
   $$
   H(s) = \int_{v_0}^{\infty} h(v)e^{(1-s)v}\,dv = \frac{e^{(\beta - s)v_0}}{s - \beta} - g(s) + \int_0^{v_0} f(v)e^{(1-s)v}\,dv
   $$
   가 성립하며, 항등 정리에 의해 이 식은 $\mathrm{Re}(s) > \sigma_c$ 위에서 정칙함수들의 항등식으로 유지된다.

2. **$\sigma_c > \beta$ 가정 시 $s = \sigma_c$ 에서의 특이점 필연성 (토넬리 정리)**:
   귀류법으로 **$\sigma_c > \beta$라고 가정하자.** 먼저 $H$가 실수 점 $s = \sigma_c$에서 반드시 특이점을 가져야 함을 보인다. 만약 $H$(위 우변 유리형 함수)가 $s = \sigma_c$ 근방에서 정칙이라면, $\sigma_c$에 충분히 가까운 오른쪽 실수 $\sigma_1 > \sigma_c$를 택했을 때 $\sigma_1$ 중심의 $H$의 테일러 급수가 어떤 왼쪽 실수 $\sigma_2 \in (\beta, \sigma_c)$까지 수렴원판을 넓혀 유한값 $H(\sigma_2) < \infty$로 수렴한다([`01_complex_analysis/01`단원 정리 1.1(2)](../textbook/01_complex_analysis/01_holomorphic_and_meromorphic.md)).
   이때 고계 도함수 공식 $H^{(n)}(\sigma_1) = \int_{v_0}^\infty (-v)^n h(v)e^{(1-\sigma_1)v}\,dv$ ([`01_complex_analysis/03`단원 정리 3.3(1)](../textbook/01_complex_analysis/03_gamma_and_laplace_mellin.md))를 테일러 급수 $H(\sigma_2) = \sum_{n=0}^\infty \frac{H^{(n)}(\sigma_1)}{n!}(\sigma_2 - \sigma_1)^n$에 대입하면, $(-v)^n(\sigma_2 - \sigma_1)^n = \big((\sigma_1 - \sigma_2)v\big)^n \ge 0$과 $h(v) \ge 0$ 덕분에 모든 $n \ge 0$에서 피적분함수가 음이 아닌 부호로 통일된다. 따라서 레오니다 토넬리(1909)의 적분-급수 교환 정리([`01_complex_analysis/03`단원 정리 3.4](../textbook/01_complex_analysis/03_gamma_and_laplace_mellin.md), [`appendix/01` 토넬리 정리 문서](../appendix/01_analytic_theorems/tonelli_and_stirling_bounds.md))에 의해 무한합과 적분의 순서를 맞바꿀 수 있다:
   $$
   \int_{v_0}^{\infty} h(v)e^{(1-\sigma_2)v}\,dv = \int_{v_0}^{\infty} \left(\sum_{n=0}^{\infty} \frac{\big((\sigma_1 - \sigma_2)v\big)^n}{n!}\right)h(v)e^{(1-\sigma_1)v}\,dv = H(\sigma_2) < \infty
   $$
   이는 $\sigma_2 < \sigma_c$에서 적분이 수렴함을 뜻하므로 $\sigma_c$의 하한 정의에 모순된다. 따라서 $H$는 반드시 $s = \sigma_c$에서 특이점을 가져야 한다.

3. **단순극점 유수 부호 충돌과 결론 도출**:
   점 $s = \sigma_c > \beta$에서 분해식의 첫째항 $\frac{e^{(\beta - s)v_0}}{s - \beta}$와 유한 구간 적분인 셋째항 $\int_0^{v_0} f(v)e^{(1-s)v}\,dv$([`01_complex_analysis/03`단원 정리 3.3(2)](../textbook/01_complex_analysis/03_gamma_and_laplace_mellin.md))는 모두 정칙이다. 그러므로 $g(s)$가 $s = \sigma_c$에서 극점을 가져야 하며, 가정에 의해 이는 기껏해야 단순극점이다.
   한편 실수 $s > \sigma_c$에서는 비음수성 $h(v) \ge 0$에 의해 $H(s) \ge 0$이고 $(s - \sigma_c)H(s) \ge 0$이다. 우극한 $s \to \sigma_c^+$를 취하면 정칙인 두 항은 $(s - \sigma_c)$가 곱해져 $0$으로 사라지므로
   $$
   -r(\sigma_c) = \lim_{s \to \sigma_c^+} (s - \sigma_c)H(s) \ge 0 \implies r(\sigma_c) \le 0
   $$
   을 얻는다. 이를 보조정리의 가정 $\mathrm{Re}\,r(\sigma_c) \ge 0$과 결합하면 **$r(\sigma_c) = 0$이** 강제된다. 그러면 [`01_complex_analysis/01`단원 정리 1.3(1)](../textbook/01_complex_analysis/01_holomorphic_and_meromorphic.md)에 의해 $\sigma_c$에서 $g$의 특이점은 제거가능 특이점이 되어 특이점이 존재해야 한다는 사실과 모순된다.
   결국 **$\sigma_c \le \beta$일** 수밖에 없으며, 따라서 $H$와 $g$ 모두 열린 반평면 $\mathrm{Re}(s) > \beta$ 전체에서 정칙이고 모든 $\mathrm{Re}(\rho) > \beta$에서 $r(\rho) = 0$이다. $\square$

---

### 정리 2.3 (단측 무영점 판정법, One-Sided Zero-Free Criterion)

양의 정수 $q_0 \ge 1$이 $8 \mid q_0$를 만족하고, 정수 $d_0 \equiv 7 \pmod 8$가 $\gcd(d_0, q_0) = 1$을 만족하며, $\beta > \frac{1}{2}$이 실수라 하자. 만약 합동 조건을 만족하는 **모든** 소수 $d \equiv d_0 \pmod{q_0}$에 대하여 $y \to +\infty$일 때 충분히 큰 모든 $y$에서 단측 상계
$$
R_{q_0}(y) \le y^{\beta - 1}
$$
이 성립한다면, 법 $q_0$에 대한 모든 디리클레 지표 $\psi$와 $\rho \neq 1$, $\mathrm{Re}(\rho) > \beta$를 만족하는 모든 복소수 $\rho \in \mathbb{C}$에 대하여
$$
L(\rho, \psi) \neq 0
$$
이다.

---

### 정리 2.3의 증명

법 $q_0$의 지표 $\psi$와 $\rho \neq 1$, $\mathrm{Re}(\rho) > \beta$인 복소수 $\rho$를 고정하자.
1. 보조정리 2.2(1)을 $T = |\mathrm{Im}(\rho)| \ge 0$에 적용하면, 합동 조건 $d \equiv d_0 \pmod{q_0}$(따라서 $8 \mid q_0$에 의해 $d \equiv 7 \pmod 8$이고 $\gcd(q_0, d) = \gcd(q_0, d_0) = 1$)를 만족하면서 영역 $\{\mathrm{Re}(s) \ge \beta,\; |\mathrm{Im}(s)| \le |\mathrm{Im}(\rho)|\}$ 위에서 모든 $\chi \bmod q_0$에 대해 $E_{\chi\chi_K}(s) \neq 0$(즉, $\mathrm{ord}_s E_{\chi\chi_K} = 0$)인 소수 $d$를 하나 얻는다.
2. $n(s) := \sum_{\chi \bmod q_0} \mathrm{ord}_s E_\chi \in \mathbb{N}$이라 놓자. 정리 2.1(3)에 의해 $v \mapsto R_{q_0}(e^v)$의 이동 라플라스 변환 $g(s)$는 $\mathrm{Re}(s) > 0$에서 기껏해야 단순극점만 가지며, 영역 $\{\mathrm{Re}(s) > \beta,\; |\mathrm{Im}(s)| \le |\mathrm{Im}(\rho)|\}$ 안의 $s \neq 1$에서 그 유수는 방해꾼 항이 사라져 다음과 같이 단순화된다:
   $$
   r(s) = \frac{n(s)}{\varphi(q_0)\,s(1 - s)}
   $$
3. 이제 $\beta$보다 큰 모든 실수 $x > \beta$ (허수부가 $0 \le |\mathrm{Im}(\rho)|$이므로 위 영역에 속함)에서 유수 부호를 확인하자.
   - $\beta < x < 1$이면 $x(1 - x) > 0$이고 $n(x) \ge 0$이므로 $r(x) \ge 0$이다.
   - $x \ge 1$이면 $\mathrm{Re}(s) \ge 1$에서의 무영점성 $E_\chi(x) \neq 0$에 의해 $n(x) = 0$이므로 $r(x) = 0$이다(특히 $x = 1$에서의 특이점은 정리 2.1(3)에 의해 제거가능하며 유수가 $0$이다).
4. 또한 선택한 소수가 $d \equiv d_0 \pmod{q_0}$를 만족하므로, 가정에 의해 충분히 큰 모든 $v$에서 $R_{q_0}(e^v) \le (e^v)^{\beta - 1} = e^{(\beta - 1)v}$이다. 보조정리 2.2(2)($\beta > \frac{1}{2} > 0$)의 모든 가정이 충족되었으므로 목표점 $\rho$에서
   $$
   r(\rho) = 0
   $$
   을 얻는다. $0$이 아닌 분모 $\varphi(q_0)\,\rho(1 - \rho) \neq 0$을 약분해 지우면 $n(\rho) = 0$이고, 음이 아닌 정수들의 합이 $0$이므로([`01_complex_analysis/02`단원 1.1절](../textbook/01_complex_analysis/02_residues_and_log_derivative.md)) $\mathrm{ord}_\rho E_\psi = 0$, 즉 $E_\psi(\rho) \neq 0$이다. $\psi \neq 1$일 때($L(\rho, \psi) = E_\psi(\rho)$)나 $\psi = 1$일 때($\rho \neq 1$이고 $E_1(\rho) = (\rho - 1)L(\rho, 1)$) 모두 $L(\rho, \psi) \neq 0$이 따라 나온다. $\square$

---

## 2.3 나머지의 완만 변화와 임의 다중로그 감쇠 (Slow Variation and Arbitrary Polylogarithmic Decay of the Remainder)

### 왜 고전적인 다중로그 감쇠 정리까지 함께 준비하는가?

정리 2.3으로 최종 판정 기준은 완성되었지만, 제4장(명제 4.1 및 정리 4.3)에서 이 기준에 실제로 대입할 상계를 만들 때 두 가지 보조 다리가 더 필요하다.
1. 제4장의 주 부등식 $(*)$은 목표 척도 $x$에서의 $R_{q_0}(x)$만 단독으로 주지 않고, 초지수적으로 거대한 중간 척도 $x_1$에서의 나머지 $R_{q_0}(x_1)$ 및 $R_1(x_1)$과의 선형결합 상계를 준다. 이 잔여 항들을 깔끔히 소거하려면 무조건적으로 성립하는 감쇠 추정 $|R_q(y)| \le (\log y)^{-B}$(정리 2.5)가 필요하다.
2. 또한 제4장의 대수적 격자 논리는 자연수 격자점 $x \in \mathbb{N}$에서의 상계를 먼저 도출하므로, 이를 임의의 연속 실수 변수 $y \in \mathbb{R}$로 오차 손실 없이 건너뛰게 해 줄 **립시츠 완만 변화 부등식(명제 2.4(1))이** 필요하다(그림 2.2 참조).

---

### 명제 2.4 (립시츠 완만 변화와 무영점 영역 로그 도함수 상계)

$d$가 소수이고 $q \ge 1$이라 하자.

1. **립시츠 완만 변화 (Lipschitz Slow Variation)**: $1 \le y \le z$인 모든 실수에 대하여
   $$
   \big|R_q(z) - R_q(y)\big| \le \frac{13}{y}(z - y)
   $$
   이며, 특히 $0 \le u \le v \le u + 1$일 때마다
   $$
   \big|R_q(e^v) - R_q(e^u)\big| \le 26(v - u)
   $$
   이다.
2. **무영점 영역에서의 로그 도함수 상계 (Logarithmic Derivative Bound in the Zero-Free Region)**: $l \ge 8\varphi(q) + 2$를 만족하는 충분히 큰 실수 $l$에 대하여, 고전적 무영점 영역
   $$
   \big\{s \in \mathbb{C} : \mathrm{Re}(s) \ge 1 - l^{-26},\; |s| \le e^l\big\}
   $$
   위에서 모든 $E_\psi$와 $E_{\psi\chi_K}$ ($\psi \bmod q$)는 영점을 갖지 않으며, 함수 $z \mapsto G_q(z)/z$는 정칙이고 다음 상계를 만족한다:
   $$
   \left|\frac{G_q(s)}{s}\right| \le l^{26}
   $$

---

### 명제 2.4의 증명

#### (1) 체비쇼프 상계와 아벨 부분합을 통한 립시츠 부등식 도출

계수 오차 함수를 $\mathcal{E}_q(t) := \sum_{n=1}^{\lfloor t \rfloor}\lambda_{d,q}(n) - \frac{t}{\varphi(q)}$로 정의하자. 파프누티 체비쇼프(1852)의 고전 소수 합 상계 $\sum_{n \le t}\Lambda(n) \le (\log 4 + 4)t \le 6t$ ([`appendix/01` 고전적 무영점 영역 문서](../appendix/01_analytic_theorems/classical_zero_free_region.md) 정리 A 참고)와 $0 \le \lambda_{d,q}(n) \le 2\Lambda(n)$을 결합하면 모든 $t \ge 0$에서
$$
\big|\mathcal{E}_q(t)\big| \le 12t + t = 13t
$$
이다. 구간 $[1, y]$ 위에서 수열 $\lambda_{d,q}(n)$과 가중치 $t^{-1}$에 아벨 부분합 공식([`02_analytic_number_theory/02`단원 정리 2.3(1)](../textbook/02_analytic_number_theory/02_von_mangoldt_and_abel_summation.md))을 적용하고 $\int_1^y \frac{t/\varphi(q)}{t^2}\,dt = \frac{\log y}{\varphi(q)}$를 빼 주면
$$
R_q(y) = \int_1^y \frac{\mathcal{E}_q(t)}{t^2}\,dt - c_q
$$
를 얻는다. 따라서 $1 \le y \le z$일 때 상수 $c_q$가 소거되어
$$
\big|R_q(z) - R_q(y)\big| = \left|\int_y^z \frac{\mathcal{E}_q(t)}{t^2}\,dt\right| \le \int_y^z \frac{13}{t}\,dt \le \frac{13}{y}(z - y)
$$
이다. 여기에 $y = e^u$, $z = e^v$ ($0 \le u \le v \le u + 1$)를 대입하고 구간 $w \in [0, 1]$에서 성립하는 부등식 $e^w - 1 \le 2w$ ($w := v - u$)를 쓰면 $|R_q(e^v) - R_q(e^u)| \le 13(e^{v-u} - 1) \le 26(v - u)$를 얻는다.

#### (2) 고전적 무영점 영역 내부의 크기 계산

총 $2\varphi(q)$개의 유한 개 완비(보정) $L$-함수 $E_\psi, E_{\psi\chi_K}$ ($\psi \bmod q$)에 대하여, 고전적 무영점 영역 및 로그 도함수 추정(Hadamard, 1896; de la Vallée Poussin, 1896; Montgomery & Vaughan, 2007 — [`02_analytic_number_theory/03`단원 정리 3.1(2)](../textbook/02_analytic_number_theory/03_zero_free_region_and_tauberian.md), [`appendix/01` 고전적 무영점 영역 문서](../appendix/01_analytic_theorems/classical_zero_free_region.md))은 충분히 큰 $l$에 대해 더 넓은 영역 $\mathrm{Re}(s) \ge 1 - l^{-25}$, $|s| \le e^l$ 위에서 이 함수들이 모두 영점을 갖지 않으며 각각의 로그 도함수 절댓값이 기껏해야 $2l^{25}$ 이하임을 보장한다.

이제 $l \ge 8\varphi(q) + 2 \ge 2$를 요구하고 $\mathrm{Re}(s) \ge 1 - l^{-26} \ge 1 - l^{-25}$, $|s| \le e^l$인 점 $s$를 택하자. 그러면 $\mathrm{Re}(s) \ge 1 - 2^{-25} \ge \frac{1}{2}$이므로 $|s| \ge \mathrm{Re}(s) \ge \frac{1}{2}$이다. 따라서 $z \mapsto G_q(z)/z$는 점 $s$에서 정칙이며 다음 부등식을 만족한다:
$$
\left|\frac{G_q(s)}{s}\right| \le \frac{\varphi(q)\cdot 2(2l^{25}) + 1}{\varphi(q)\cdot (1/2)} = 8l^{25} + \frac{2}{\varphi(q)} \le 8\varphi(q)l^{25} + 2 \le \big(8\varphi(q) + 2\big)l^{25} \le l^{26} \qquad \square
$$

---

### 정리 2.5 (나머지의 임의 다중로그 감쇠, Arbitrary Polylogarithmic Decay)

$d \neq 2$가 홀수 소수이고 양의 정수 $q \ge 1$이 $\gcd(q, d) = 1$을 만족한다고 하자. 그러면 임의의 자연수 $B \in \mathbb{N}$에 대하여, $y \to +\infty$에 따라 충분히 큰 모든 $y$에서
$$
\big|R_q(y)\big| \le \frac{1}{(\log y)^B}
$$
가 성립한다. 특히 $B = 1$을 택하면 $\lim_{y \to \infty} R_q(y) = 0$이다.

---

### 정리 2.5의 증명

$F(s) := G_q(s)/s$라 놓자. 정리 2.1(1)~(2)(앞서 확인했듯 홀수 소수 $d \neq 2$와 $\gcd(q, d) = 1$만으로 성립함)에 의해 $F(1) = G_q(1) = c_q$이고, $\mathrm{Re}(s) > 2$인 모든 $s$에서
$$
\int_0^{\infty} R_q(e^v)e^{(1-s)v}\,dv = \frac{F(s) - F(1)}{s - 1}
$$
이다. 명제 2.4에 의해 함수 $v \mapsto R_q(e^v)$는 가측함수이면서 립시츠 완만 변화 $|R_q(e^v) - R_q(e^u)| \le 26(v - u)$ ($0 \le u \le v \le u + 1$)를 만족하고, $F(s)$는 충분히 큰 $l$에 대해 영역 $\{\mathrm{Re}(s) \ge 1 - l^{-26},\; |s| \le e^l\}$ 위에서 정칙이며 다항 성장 상계 $|F(s)| \le l^{26}$을 만족한다.

이제 **고전적인 복소 경로 선적분을 멱급수의 테일러 계수 추정으로 대체한 정량적 타우버 정리** (Donald J. Newman, 1980; Jacob Korevaar, 2004 — [`02_analytic_number_theory/03`단원 정리 3.2](../textbook/02_analytic_number_theory/03_zero_free_region_and_tauberian.md) 및 [`appendix/01` 정량적 타우버 정리 문서](../appendix/01_analytic_theorems/classical_zero_free_region.md) 정리 C 참고)를 적용하면, 무영점 영역에서의 $F$의 성장 상계와 $R_q(e^v)$의 완만 변화가 결합하여 주어진 임의의 $B \in \mathbb{N}$에 대해 충분히 큰 모든 $v$에서
$$
\big|R_q(e^v)\big| \le v^{-B}
$$
임을 결론짓는다. 마지막으로 $v = \log y$ ($y \to +\infty$일 때 $v \to +\infty$)를 대입하면 충분히 큰 모든 $y$에서 $|R_q(y)| \le (\log y)^{-B}$를 얻는다. $\square$

![정량적 타우버 정리에 의한 다중로그 감쇠와 3단계 척도 증폭 구조](../img/main_proof/02_polylog_decay_and_scale_bridge.png)

> **그림 2.2**: (a) 실제 $d = 7$에서 수치 계산한 $|R_1(e^v)|$의 감쇠 곡선과 $(\log y)^{-1}, (\log y)^{-2}$ 포락선. 명제 2.4(1)의 기울기 상계 $26$이 바늘 모양의 급격한 스파이크를 원천 봉쇄하므로 라플라스 변환의 정칙 영역 정보가 점별 감쇠 $|R_q(y)| \le (\log y)^{-B}$로 온전히 전달된다. (b) 제4.3절에서의 결정적 활용: 목표 척도 $y = x$에서는 로그 감쇠가 너무 느리지만, $\log x_1 \ge x^{\delta/12}$을 만족하는 초지수 보조 척도 $y = x_1$에 $B \ge 24/\delta$로 대입하는 순간 $|R_{q_0}(x_1)|, |R_1(x_1)| \le x^{-2}$이라는 강력한 거듭제곱 소거기로 변신한다.

---

## 1부(제1장 · 제2장) 완결 요약 및 2부 연결 안내

이로써 주증명 **1부: 해석적 환원** 이 모두 마무리되었다. 우리가 제1장과 제2장에서 일구어 낸 논리 사슬을 거꾸로 되짚어 보면 앞으로 제3장~제7장이 무엇을 해야 하는지 손바닥 보듯 선명해진다.

1. 임의의 양의 정수 $q \ge 1$과 법 $q$의 지표 $\chi$, 그리고 $\mathrm{Re}(\rho) > \frac{1}{2}$ ($\rho \neq 1$)인 점 $\rho$가 주어졌을 때, 제4.3절에서는 $\frac{1}{2} < \beta < \mathrm{Re}(\rho)$를 고르고 $q_0 := 18480 q$, $d_0 := \frac{q_0}{2} - 1 \equiv 7 \pmod 8$ ($\gcd(d_0, q_0) = 1$)로 놓는다.
2. 만약 모든 소수 $d \equiv d_0 \pmod{q_0}$와 임의의 $\varepsilon > 0$에 대하여 **단측 소수 나머지 상계**
   $$
   R_{q_0}(y) \le y^{-1/2 + \varepsilon}
   $$
   ($\varepsilon := \beta - \frac{1}{2} > 0$ 대입 시 $y^{\beta - 1}$)만 증명해 내면:
   - **정리 2.3 (단측 무영점 판정법)** 이 즉시 유도 지표 $\tilde{\chi} \bmod q_0$에 대해 $L(\rho, \tilde{\chi}) \neq 0$, 따라서 유한 오일러 인자를 떼어 낸 $L(\rho, \chi) \neq 0$(정리 1.1(1))을 확정한다.
   - **[제1장 명제 1.3](./01_introduction_and_main_results.md)** 이 거울 대칭으로 **일반화 리만 가설(정리 1.1)과 리만 가설(정리 1.2)을 동시에 완결짓는다.**

### 제2장 참고 교재 및 부록 길잡이

| 본문 개념 및 정리 | 연결되는 기초 교과서 (`textbook/`) | 연결되는 고전 정리 부록 (`appendix/`) |
| :--- | :--- | :--- |
| 정칙·유리형 함수, 실해석 항등 정리($G_q(1) = c_q$), 제거가능 특이점 극한 판정 | [`01_complex_analysis/01`단원](../textbook/01_complex_analysis/01_holomorphic_and_meromorphic.md) | [`cauchy_analyticity_and_gamma_function.md`](../appendix/01_analytic_theorems/cauchy_analyticity_and_gamma_function.md) |
| 영점 위수 $\mathrm{ord}_\rho f$, 로그 도함수 $E'/E$, 정리 2.1(3) 유수 공식 유도 | [`01_complex_analysis/02`단원](../textbook/01_complex_analysis/02_residues_and_log_derivative.md) | — |
| 이동 라플라스·멜린 변환, 유한 구간 전해석성, 수렴횡좌표 $\sigma_c$, 토넬리 정리 | [`01_complex_analysis/03`단원 2절](../textbook/01_complex_analysis/03_gamma_and_laplace_mellin.md) | [`tonelli_and_stirling_bounds.md`](../appendix/01_analytic_theorems/tonelli_and_stirling_bounds.md) |
| 지표 직교성 필터, 오일러 상수 $\gamma$와 $c_1$ 공식, $\psi\chi_K$의 비주지표성 | [`02_analytic_number_theory/01`단원](../textbook/02_analytic_number_theory/01_zeta_and_dirichlet_l_functions.md) | [`functional_equation_of_l_functions.md`](../appendix/01_analytic_theorems/functional_equation_of_l_functions.md) |
| 폰 망골트 함수 $\Lambda(n)$, 메르텐스 추정, 체비쇼프 상계, 아벨 부분합 공식 | [`02_analytic_number_theory/02`단원](../textbook/02_analytic_number_theory/02_von_mangoldt_and_abel_summation.md) | [`classical_zero_free_region.md`](../appendix/01_analytic_theorems/classical_zero_free_region.md) |
| 경계 및 고전적 무영점 영역 로그 도함수 경계, 멱급수 정량적 타우버 정리(정리 2.5) | [`02_analytic_number_theory/03`단원](../textbook/02_analytic_number_theory/03_zero_free_region_and_tauberian.md) | [`classical_zero_free_region.md`](../appendix/01_analytic_theorems/classical_zero_free_region.md) |
| 단측 란다우 보조정리, 이차 비틀림 극점 분리, 단측 무영점 판정법(정리 2.3) | [`02_analytic_number_theory/04`단원](../textbook/02_analytic_number_theory/04_landau_lemma_and_quadratic_twists.md) | [`quadratic_twist_zero_density.md`](../appendix/01_analytic_theorems/quadratic_twist_zero_density.md) |

이제 **2부([제3장](./03_admissible_data_and_lattice_heights.md) · [제4장](./04_core_theorems_and_closure.md))** 로 나아가기 전에는 [`textbook/03_algebraic_number_theory/`](../textbook/03_algebraic_number_theory/README.md) ~ [`05_unitary_modular_forms_overview/`](../textbook/05_unitary_modular_forms_overview/README.md)를 통해 원분 CM 체 $E = K(\zeta_{q_1})$, 유리수 곱 공식과 비틀린 격자 높이, 그리고 유니타리 보형 형식 사슬의 큰 그림을 차례로 다지면 된다.
