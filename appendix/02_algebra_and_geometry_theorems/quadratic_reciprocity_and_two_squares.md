# 가우스의 이차상호법칙과 페르마의 두 제곱수 합 정리

> **상위 목차**: [`appendix/02_algebra_and_geometry_theorems/`](./README.md) | **연계 교과서**: [`textbook/00_bridge/02`단원](../../textbook/00_bridge/02_modular_arithmetic_and_primes.md), [`textbook/03_algebraic_number_theory/02`단원](../../textbook/03_algebraic_number_theory/02_ideals_splitting_and_class_group.md)

## 출처 문헌 (References)

- **이차상호법칙 최초 증명**: Carl Friedrich Gauss, *Disquisitiones Arithmeticae*, Arts. 107–145, Leipzig (1801).
- **격자점 기하학 증명**: Gotthold Eisenstein, *Geometrischer Beweis des Fundamentaltheorems für die quadratischen Reste*, J. Reine Angew. Math. **28** (1844), 246–248.
- **두 제곱수 합 정리**: Pierre de Fermat (1640년 서신); Leonhard Euler, *De numeris qui sunt aggregata duorum quadratorum*, Novi Comment. Acad. Sci. Petrop. **4** (1754/55), 3–40; Axel Thue (1902, 비둘기집 보조정리 증명).
- **표준 현대 교재**: Kenneth Ireland & Michael Rosen, *A Classical Introduction to Modern Number Theory*, 2nd ed., Springer (1990), Chapter 5.

---

## 1. 정리의 정확한 진술

**정리 A (가우스의 이차상호법칙과 제1·제2 보충법칙)**
서로 다른 두 홀수 소수 $p \neq d$에 대하여 [`00_bridge/02`단원](../../textbook/00_bridge/02_modular_arithmetic_and_primes.md)에서 정의한 르장드르 기호(Legendre symbol) $\left(\frac{a}{d}\right)$는 다음 세 항등식을 만족한다.

$$
\left(\frac{p}{d}\right)\left(\frac{d}{p}\right) = (-1)^{\frac{p-1}{2}\frac{d-1}{2}}, \qquad \left(\frac{-1}{d}\right) = (-1)^{\frac{d-1}{2}}, \qquad \left(\frac{2}{d}\right) = (-1)^{\frac{d^2 - 1}{8}}
$$

더 일반적으로 양의 홀수 $m = \prod_i p_i^{e_i}$에 대한 야코비 기호(Jacobi symbol) $\left(\frac{a}{m}\right) := \prod_i \left(\frac{a}{p_i}\right)^{e_i}$ 역시 $\gcd(m, n) = 1$인 모든 양의 홀수 $m, n$에 대하여 $\left(\frac{m}{n}\right)\left(\frac{n}{m}\right) = (-1)^{\frac{m-1}{2}\frac{n-1}{2}}$, $\left(\frac{-1}{m}\right) = (-1)^{\frac{m-1}{2}}$, $\left(\frac{2}{m}\right) = (-1)^{\frac{m^2 - 1}{8}}$을 그대로 만족한다.

**정리 B (페르마의 두 제곱수 합 정리, Fermat's two-squares theorem)**
홀수 소수 $N$이 $N \equiv 1 \pmod 4$를 만족할 필요충분조건은 $N$이 두 정수의 제곱합

$$
N = a_0^2 + b_0^2 \qquad (a_0, b_0 \in \mathbb{Z})
$$

으로 표현되는 것이다. 이때 가우스 정수 $\pi_N := a_0 + b_0 \sqrt{-1} \in \mathbb{Z}[\sqrt{-1}]$과 켤레복소수 $\bar{\pi}_N = a_0 - b_0 \sqrt{-1}$에 대하여 $N = \pi_N \bar{\pi}_N$으로 인수분해된다.

---

## 2. 핵심 증명 스케치 1: 가우스 보조정리와 아이젠슈타인의 격자점 분할

제1 보충법칙 $\left(\frac{-1}{d}\right) = (-1)^{\frac{d-1}{2}}$은 [`00_bridge/02`단원 정리 2.6](./../../textbook/00_bridge/02_modular_arithmetic_and_primes.md)에서 오일러 판정법으로 이미 증명하였다. 제2 보충법칙과 상호법칙은 가우스 보조정리와 2차원 직사각형 격자점 세기를 통해 세 단계로 투명하게 증명된다.

### Step 1: 가우스 보조정리 (Gauss's Lemma)

홀수 소수 $d$와 $d \nmid a$인 정수를 고정하고, 절반 집합 $H := \left\{1, 2, \dots, \frac{d-1}{2}\right\}$을 생각하자. 각 $k \in H$에 대하여 $ak$를 $d$로 나눈 **최소절대잉여** $r_k \in \left[-\frac{d-1}{2}, \frac{d-1}{2}\right] \setminus \{0\}$ ($ak \equiv r_k \pmod d$)를 택한다.
- 만약 두 절댓값이 $|r_j| = |r_k|$로 같다면 $r_j = \pm r_k$인데, $j, k \in H$이므로 $j + k < d$이고 $j - k \in (-d, d)$여서 $r_j = -r_k$는 불가능하고 $j = k$여야 한다. 따라서 절댓값들의 집합 $\{|r_1|, \dots, |r_{(d-1)/2}|\}$는 원래 집합 $H$의 재배열이다.
- 음수인 $r_k < 0$의 개수를 $\mu$라 하면, 모든 식 $ak \equiv \mathrm{sgn}(r_k)|r_k| \pmod d$를 변변 곱했을 때
  $$
  a^{\frac{d-1}{2}} \left(\frac{d-1}{2}\right)! \equiv (-1)^\mu \left(\frac{d-1}{2}\right)! \pmod d
  $$
  가 된다. $\left(\frac{d-1}{2}\right)!$은 $d$와 서로소이므로 약분하고 오일러 판정법을 쓰면 **가우스 보조정리** $\left(\frac{a}{d}\right) = (-1)^\mu$를 얻는다.
- 특히 $a = 2$를 대입하면 $2, 4, \dots, d - 1$ 중에서 $\frac{d}{2}$보다 커서 음수 최소절대잉여로 넘어가는 원소 개수는 $\mu = \frac{d-1}{2} - \left\lfloor \frac{d}{4} \right\rfloor$개이며, $d \bmod 8 \in \{1, 3, 5, 7\}$ 네 경우를 대입해 비교하면 $\mu \equiv \frac{d^2 - 1}{8} \pmod 2$가 되어 **제2 보충법칙** $\left(\frac{2}{d}\right) = (-1)^{\frac{d^2 - 1}{8}}$이 도출된다.

### Step 2: 음수 개수 $\mu$를 가우스 기호 합으로 바꾸기 ($a = p$가 홀수 소수일 때)

각 $k \in H$에 대하여 $pk = d\left\lfloor \frac{pk}{d} \right\rfloor + u_k$ ($1 \le u_k \le d - 1$)로 나눗셈 정리를 쓰자.
- $u_k \le \frac{d-1}{2}$인 경우($r_k > 0$)에는 $r_k = u_k$이고, $u_k > \frac{d-1}{2}$인 경우($r_k < 0$, 총 $\mu$개)에는 $u_k = d + r_k = d - |r_k|$이다.
- 위 식들을 $k = 1$부터 $\frac{d-1}{2}$까지 모두 더한 뒤 법 $2$로 읽자. $p \equiv d \equiv 1 \pmod 2$이고 $\sum_{k \in H} k = \sum_{k \in H} |r_k|$이므로,
  $$
  \sum_{k=1}^{(d-1)/2} k \equiv p\sum_{k=1}^{(d-1)/2} k = d\sum_{k=1}^{(d-1)/2}\left\lfloor \frac{pk}{d} \right\rfloor + \mu d + \sum_{r_k > 0}|r_k| - \sum_{r_k < 0}|r_k| \equiv \sum_{k=1}^{(d-1)/2}\left\lfloor \frac{pk}{d} \right\rfloor + \mu + \sum_{k=1}^{(d-1)/2}|r_k| \pmod 2
  $$
  이다. 양변의 합 $\sum k$가 소거되어 $\mu \equiv \sum_{k=1}^{(d-1)/2}\left\lfloor \frac{pk}{d} \right\rfloor \pmod 2$, 즉 $\left(\frac{p}{d}\right) = (-1)^{\sum_{x=1}^{(d-1)/2}\lfloor px/d \rfloor}$를 얻는다.

### Step 3: 아이젠슈타인의 직사각형 격자점 분할

좌표평면의 직사각형 격자 집합 $\mathcal{R} := \left\{1, 2, \dots, \frac{d-1}{2}\right\} \times \left\{1, 2, \dots, \frac{p-1}{2}\right\}$을 생각하자. 전체 정수 격자점 개수는 $|\mathcal{R}| = \frac{p-1}{2}\cdot\frac{d-1}{2}$개이다.

원점과 $(d, p)$를 잇는 대각선 직선 $y = \frac{p}{d}x$를 그으면, $\gcd(p, d) = 1$이고 $1 \le x < d$이므로 **대각선 위에는 정수 격자점이 단 하나도 놓이지 않는다**($dx = py \implies d \mid y$인데 $1 \le y < \frac{p}{2}$라 불가능).
- 대각선 **아래쪽**($y < \frac{p}{d}x$)의 격자점들을 세로줄 $x$별로 세면 $\sum_{x=1}^{(d-1)/2}\left\lfloor \frac{px}{d} \right\rfloor$개이다(단, $x \le \frac{d-1}{2}$이면 $\frac{px}{d} < \frac{p}{2}$이므로 자동으로 $y \le \frac{p-1}{2}$ 안에 들어온다).
- 대각선 **위쪽**($x < \frac{d}{p}y$)의 격자점들을 가로줄 $y$별로 세면 대칭적으로 $\sum_{y=1}^{(p-1)/2}\left\lfloor \frac{dy}{p} \right\rfloor$개이다.

두 삼각형 영역의 합이 직사각형 전체 격자점 개수와 일치하므로

$$
\sum_{x=1}^{(d-1)/2}\left\lfloor \frac{px}{d} \right\rfloor + \sum_{y=1}^{(p-1)/2}\left\lfloor \frac{dy}{p} \right\rfloor = \frac{p-1}{2}\cdot\frac{d-1}{2}
$$

이며, 양변을 $(-1)$의 지수에 올리고 Step 2를 대입하면 즉시 $\left(\frac{p}{d}\right)\left(\frac{d}{p}\right) = (-1)^{\frac{p-1}{2}\frac{d-1}{2}}$이 완성된다. 야코비 기호로의 확장은 홀수 $u, v$에 대해 $\frac{uv - 1}{2} \equiv \frac{u - 1}{2} + \frac{v - 1}{2} \pmod 2$와 $\frac{(uv)^2 - 1}{8} \equiv \frac{u^2 - 1}{8} + \frac{v^2 - 1}{8} \pmod 2$가 성립함으로부터 소인수 귀납법으로 바로 따라 나온다.

---

## 3. 핵심 증명 스케치 2: 투에의 비둘기집 보조정리와 두 제곱수 합 정리

1. **필요조건**: 모든 정수의 제곱은 법 $4$에서 $0^2 \equiv 0$, $(\pm 1)^2 \equiv 1$, $2^2 \equiv 0 \pmod 4$이므로 $0$ 또는 $1$만 가진다. 따라서 두 제곱수의 합 $a_0^2 + b_0^2 \bmod 4$는 $0, 1, 2$만 가능하며 절대 $3 \bmod 4$가 될 수 없다. 그러므로 홀수 소수 $N$이 $a_0^2 + b_0^2$로 표현되려면 반드시 $N \equiv 1 \pmod 4$여야 한다.
2. **충분조건 ($N \equiv 1 \pmod 4$인 소수)**:
   - **Step 1**: 제1 보충법칙에 의해 $\left(\frac{-1}{N}\right) = (-1)^{\frac{N-1}{2}} = +1$이므로, $u^2 \equiv -1 \pmod N$을 만족하는 정수 $u$가 존재한다.
   - **Step 2 (투에 비둘기집 적용)**: $K := \lfloor \sqrt{N} \rfloor$로 놓자. $N$은 소수(제곱수가 아님)이므로 $K < \sqrt{N} < K + 1$, 즉 $(K + 1)^2 > N$이다. 이제 집합 $\{0, 1, \dots, K\}^2$에 속한 $(K + 1)^2$개의 정수 순서쌍 $(x, y)$마다 값 $x - uy \bmod N \in \{0, 1, \dots, N - 1\}$을 대응시키자. 순서쌍 개수 $(K + 1)^2$가 가능한 나머지 개수 $N$보다 엄격히 크므로, [`00_bridge/03`단원](../../textbook/00_bridge/03_sets_groups_rings_fields.md)의 비둘기집 원리에 의해 서로 다른 두 순서쌍 $(x_1, y_1) \neq (x_2, y_2)$가 같은 나머지를 갖는다:
     $$
     x_1 - u y_1 \equiv x_2 - u y_2 \pmod N \implies (x_1 - x_2) \equiv u(y_1 - y_2) \pmod N
     $$
   - **Step 3**: $a_0 := |x_1 - x_2|$, $b_0 := |y_1 - y_2|$로 놓자. 두 쌍이 서로 다르므로 $a_0, b_0$ 둘 다 $0$일 수는 없어 $a_0^2 + b_0^2 > 0$이고, 각 차이의 크기가 $0 \le a_0, b_0 \le K < \sqrt{N}$이므로 $a_0^2 + b_0^2 \le K^2 + K^2 < N + N = 2N$이다. 한편 위 합동식의 양변을 제곱하고 $u^2 \equiv -1 \pmod N$을 대입하면
     $$
     a_0^2 \equiv u^2 b_0^2 \equiv -b_0^2 \pmod N \implies N \mid (a_0^2 + b_0^2)
     $$
     이다. $0$과 $2N$ 사이에 있는 $N$의 배수는 오직 $N$ 하나뿐이므로 정확히 $a_0^2 + b_0^2 = N$이다.

---

## 4. 주증명(`main_proof/`)에서의 활용 위치

1. **[제3장 3.1절(1) 고정 매개변수 분해 성질](../../main_proof/03_admissible_data_and_lattice_heights.md)**: $d \equiv 7 \pmod 8$과 $q_0 \mid 2(d + 1)$로부터 $q_1$의 모든 소인수 $p$가 $4p \mid (d + 1)$을 만족함을 보인 뒤, 정리 A(이차상호법칙 및 야코비 기호)를 대입하여 $\chi_K(p) = \left(\frac{p}{d}\right) = \left(\frac{4p}{4p-1}\right) = 1$을 얻는다(상세 풀이는 [`00_bridge/02`단원 3.4절](../../textbook/00_bridge/02_modular_arithmetic_and_primes.md) 수록).
2. **[제3장 3.2절 정리 3.1 증명(3) 레벨 소수 $N$의 원소 분해](../../main_proof/03_admissible_data_and_lattice_heights.md)**: 지겔-발피시 정리로 뽑은 레벨 소수 $N \equiv 1 \pmod{q_2^2}$은 $4 \mid q_2^2$에 의해 $N \equiv 1 \pmod 4$를 만족한다. 여기에 정리 B(페르마의 두 제곱수 합 정리)를 적용해 $N = a_0^2 + b_0^2$로 쓰고, $4 \mid 5040 \mid q_1$ 덕분에 원분 CM 체 정수환 $\mathcal{O}_E$ 안에 $i = \sqrt{-1} = \zeta_{q_1}^{q_1/4} \in \mathcal{O}_E$가 들어 있음을 결합하여 아이디얼이 아닌 진짜 원소 $\pi_N := a_0 + b_0 \sqrt{-1} \in \mathcal{O}_E$로 $N = \pi_N \bar{\pi}_N$을 인수분해한다.
