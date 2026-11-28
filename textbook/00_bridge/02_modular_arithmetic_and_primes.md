# 02. 합동식, 기약잉여계, 르장드르 기호와 이차상호법칙

> **상위 목차**: [`textbook/00_bridge/`](./README.md) | **이전 단원**: [`01_complex_plane_and_euler.md`](./01_complex_plane_and_euler.md) | **다음 단원**: [`03_sets_groups_rings_fields.md`](./03_sets_groups_rings_fields.md)

## 단원 개요

리만 제타 함수가 모든 소수 $2, 3, 5, 7, 11, \dots$의 전체 밀도를 다룬다면, 디리클레 $L$-함수에 대한 일반화 리만 가설(GRH)은 한 걸음 더 깊이 들어가 **등차수열 속의 소수들을** 정밀하게 추적한다. 예를 들어 "$q$로 나누었을 때 나머지가 $1$인 소수들은 얼마나 고르게 나타나는가?" 혹은 "홀수 소수 $d$로 나눈 나머지가 제곱수가 되지 않는 소수들은 어떻게 분포하는가?"라는 질문이 주증명 제2장과 제3장의 핵심 화두이다.

무한히 뻗은 정수들을 고정된 양의 정수 $q$로 나눈 나머지라는 유한 개의 방으로 접어 넣어 다루는 산술을 **법 산술(Modular arithmetic)이라** 부른다. 본 단원에서는 카를 프리드리히 가우스(Carl Friedrich Gauss)가 확립한 합동식에서 출발하여 베주 항등식, 오일러 피 함수 $\varphi(q)$, 소수 거듭제곱 위수 계산, 그리고 르장드르 기호 $\chi_K(n) = \left(\frac{n}{d}\right)$와 이차상호법칙까지 주증명 2~4장의 수식을 직접 손으로 검산할 수 있는 모든 초등 정수론 도구를 갖춘다.

---

## 1. 합동식과 최대공약수, 베주 항등식

### 1.1 약수 기호와 시계 산술로서의 합동식

두 정수 $a, b \in \mathbb{Z}$ ($a \neq 0$)에 대하여 어떤 정수 $k \in \mathbb{Z}$가 존재하여 $b = ak$를 만족할 때, **$a$가 $b$를 나눈다(Divides)** 또는 $b$는 $a$의 배수라 하고 세로 막대 기호로 $a \mid b$라고 쓴다. 나누어떨어지지 않을 때는 $a \nmid b$로 쓴다.

> **기호 주의 ($a \mid b$ 와 $a/b$)**: $3 \mid 12$는 "$3$이 $12$의 약수이다"라는 **참·거짓 명제(관계 기호)이지**, 분수 $\frac{3}{12}$이나 $\frac{12}{3}$이라는 숫자가 아니다.

이제 $12$시간마다 바늘이 제자리로 돌아오는 아날로그 시계를 떠올려 보자. 지금이 $10$시일 때 $5$시간이 흐르면 $15$시가 되지만 시계 바늘은 $15$를 $12$로 나눈 나머지인 $3$시를 가리킨다. 시계 위에서는 $3$, $15$, $27$, $-9$가 모두 똑같은 위치이다.

일반적으로 양의 정수 $q \ge 1$을 고정했을 때, 두 정수 $a, b \in \mathbb{Z}$를 $q$로 나눈 나머지가 같다는 조건은 두 수의 차이 $a - b$가 $q$의 배수라는 조건과 정확히 동치이다. 이를 **법 $q$에 대하여 $a$와 $b$가 합동이다(Congruent modulo $q$)라고** 부르며 다음과 같이 표기한다(Gauss, 1801).

$$
a \equiv b \pmod q \iff q \mid (a - b)
$$

이때 기준이 되는 양의 정수 $q$를 **법(Modulus)이라** 한다. 합동식이 강력한 이유는 나눗셈을 일일이 끝까지 계산하지 않고도 **덧셈, 뺄셈, 곱셈 도중에 언제든 같은 나머지로 갈아끼울 수 있기 때문이다.** 실제로 $a \equiv a' \pmod q$이고 $b \equiv b' \pmod q$이면 $a - a' = qk$, $b - b' = ql$ ($k, l \in \mathbb{Z}$)이므로

$$
(a \pm b) - (a' \pm b') = q(k \pm l), \qquad ab - a'b' = (a - a')b + a'(b - b') = q(kb + a'l)
$$

이 모두 $q$의 배수가 되어 $a \pm b \equiv a' \pm b' \pmod q$와 $ab \equiv a'b' \pmod q$가 무조건 성립한다. 거듭제곱 역시 곱셈의 반복이므로 $a^n \equiv (a')^n \pmod q$ ($n \ge 1$)가 그대로 유지된다.

그러나 **양변을 같은 수로 나누는 약분은 함부로 할 수 없다.** 예를 들어 $6 \equiv 2 \pmod 4$는 참($4 \mid 4$)이지만, 양변을 $2$로 나누면 $3 \equiv 1 \pmod 4$라는 거짓 명제가 된다. 나누려는 수 $2$가 법 $4$와 공약수를 공유하기 때문이다. 언제 안전하게 나눗셈(역원 곱하기)을 할 수 있는지 알려주는 열쇠가 바로 최대공약수와 베주 항등식이다.

### 1.2 최대공약수, 유클리드 호제법, 베주 항등식

둘 다 $0$은 아닌 두 정수 $a, q$를 동시에 나누는 가장 큰 양의 정수를 **최대공약수(Greatest common divisor)라** 하고 $\gcd(a, q)$로 쓴다. 특히 $\gcd(a, q) = 1$, 즉 $1$ 이외의 양의 공약수가 없을 때 두 정수 $a$와 $q$는 **서로소(Coprime 또는 Relatively prime)라** 한다.

**정리 2.1 (베주 항등식, Bézout's identity, 과 법 $q$의 곱셈 역원)**
임의의 정수 $a$와 양의 정수 $q \ge 1$에 대하여 다음이 성립한다.
1. **베주 항등식**: 적당한 두 정수 $x, y \in \mathbb{Z}$가 존재하여
   $$
   ax + qy = \gcd(a, q)
   $$
   를 만족한다.
2. **유클리드 보조정리(Euclid's lemma)**: $\gcd(a, q) = 1$이고 $q \mid ab$이면 반드시 $q \mid b$이다.
3. **곱셈 역원의 존재와 유일성**: 합동방정식 $ax \equiv 1 \pmod q$의 정수해 $x$가 존재할 필요충분조건은 $\gcd(a, q) = 1$이며, 이때 해 $x$는 법 $q$에 대하여 유일하다. 이 $x \bmod q$를 법 $q$에 대한 $a$의 **곱셈 역원(Multiplicative inverse)이라** 부른다.

**증명.**
(1) 집합 $S := \{au + qv : u, v \in \mathbb{Z},\; au + qv > 0\}$을 생각하자. $u = 0, v = 1$을 넣으면 $q > 0$이 $S$에 속하므로 $S$는 공집합이 아닌 자연수 부분집합이다. 따라서 $S$에는 가장 작은 양의 정수 원소 $g = ax + qy$ ($x, y \in \mathbb{Z}$)가 존재한다.
$a$를 $g$로 나눈 몫을 $m$, 나머지를 $r$ ($a = mg + r$, $0 \le r < g$)이라 하면
$$
r = a - m(ax + qy) = a(1 - mx) + q(-my)
$$
역시 $a$와 $q$의 정수 선형결합 꼴이다. 만약 $r > 0$이라면 $r \in S$이면서 최소 원소 $g$보다 작아 모순이므로 $r = 0$, 즉 $g \mid a$이다. 같은 이유로 $g \mid q$이므로 $g$는 $a$와 $q$의 공약수이다. 반대로 $a$와 $q$의 임의의 공약수 $c$는 $ax + qy = g$도 나누므로 $c \le g$이다. 그러므로 $g = \gcd(a, q)$이다(실제 $x, y$의 값은 유클리드 호제법의 나머지 식들을 거꾸로 대입하여 빠르게 구할 수 있다).
(2) $\gcd(a, q) = 1$이면 (1)에 의해 $ax + qy = 1$인 정수 $x, y$가 있다. 양변에 $b$를 곱하면 $(ab)x + q(yb) = b$인데, 가정에서 $q \mid ab$이므로 좌변의 두 항이 모두 $q$의 배수가 되어 $q \mid b$이다.
(3) $ax \equiv 1 \pmod q \iff ax - 1 = -qy \iff ax + qy = 1$이다. 만약 $\gcd(a, q) = g > 1$이면 좌변 $ax + qy$는 $g$의 배수이므로 절대 $1$이 될 수 없고, 반대로 $\gcd(a, q) = 1$이면 (1)이 해 $x$의 존재를 즉시 보장한다. 또한 $ax \equiv ax' \equiv 1 \pmod q$이면 $q \mid a(x - x')$이므로 (2)에 의해 $q \mid (x - x')$, 즉 $x \equiv x' \pmod q$로 유일하다. $\square$

예를 들어 법 $12$에서 $7$의 곱셈 역원을 구할 때, $\gcd(7, 12) = 1$이고 $7 \times 7 - 12 \times 4 = 49 - 48 = 1$이므로 $7 \times 7 \equiv 1 \pmod{12}$, 즉 $7$의 역원은 자기 자신인 $7$이다.

### 1.3 중국인의 나머지 정리(Chinese Remainder Theorem)

서로소인 여러 개의 법에 대한 나머지 정보를 하나로 합치거나 반대로 큰 법을 작은 소수 거듭제곱 법들로 쪼개어 분석할 때 쓰이는 핵심 도구가 **중국인의 나머지 정리(Chinese remainder theorem, CRT)이다.**

**정리 2.2 (중국인의 나머지 정리)**
두 양의 정수 $m, n \ge 1$이 서로소($\gcd(m, n) = 1$)라 하자. 그러면 임의의 정수 $r_1, r_2 \in \mathbb{Z}$에 대하여 연립합동식

$$
\begin{cases}
x \equiv r_1 \pmod m, \\
x \equiv r_2 \pmod n
\end{cases}
$$

을 동시에 만족하는 정수 $x$가 존재하며, 법 $mn$에 대하여 유일하다.

**증명.**
- **존재성**: $\gcd(m, n) = 1$이므로 베주 항등식(정리 2.1(1))에 의해 $mu + nv = 1$을 만족하는 정수 $u, v \in \mathbb{Z}$가 존재한다. 여기서 $nv \equiv 1 \pmod m$이고 $nv \equiv 0 \pmod n$이며, 반대로 $mu \equiv 0 \pmod m$이고 $mu \equiv 1 \pmod n$임에 주목하자. 따라서
  $$
  x := r_1(nv) + r_2(mu)
  $$
  로 놓으면 법 $m$에서는 $x \equiv r_1 \cdot 1 + r_2 \cdot 0 = r_1 \pmod m$이고, 법 $n$에서는 $x \equiv r_1 \cdot 0 + r_2 \cdot 1 = r_2 \pmod n$을 동시에 만족한다.
- **유일성**: 두 정수 $x, x'$가 모두 위 연립합동식을 만족하면 $x - x' \equiv 0 \pmod m$이고 $x - x' \equiv 0 \pmod n$, 즉 $m \mid (x - x')$이고 $n \mid (x - x')$이다. $x - x' = mk$로 놓으면 $n \mid mk$이고 $\gcd(m, n) = 1$이므로 유클리드 보조정리(정리 2.1(2))에 의해 $n \mid k$ ($k = nl$)가 되어 $x - x' = mnl$, 즉 $x \equiv x' \pmod{mn}$이다. $\square$

### 1.4 주증명 직접 검산 연습: $18480$, $q_0$, $d$의 합동 조건

지금 배운 약수·합동식 성질만으로 [`main_proof` 제3.1절과 제4.3절](../../main_proof/README.md)에 등장하는 매개변수 설정을 직접 손으로 검산해 보자.

1. **제3.1절의 고정 매개변수 $P = (q_0, d)$**: 주증명 제3.1절은 양의 정수 $q_0$와 소수 $d$에 다음 세 조건을 부여한다(단, $18480 = 16 \cdot 3 \cdot 5 \cdot 7 \cdot 11$).
   $$
   18480 \mid q_0, \qquad q_0 \mid 2(d + 1), \qquad q_0 \nmid (d + 1)
   $$
   - 왜 이 조건이 $d \equiv \frac{q_0}{2} - 1 \pmod{q_0}$와 동치일까? $16 \mid 18480 \mid q_0$이므로 $q_0$는 짝수이다. $2(d + 1) = k q_0$ ($k \in \mathbb{Z}$)로 쓰면 $d + 1 = k \cdot \frac{q_0}{2}$이다. 만약 $k = 2m$으로 짝수라면 $d + 1 = m q_0$가 되어 세 번째 조건 $q_0 \nmid (d + 1)$에 위배된다. 따라서 $k = 2m + 1$은 반드시 홀수이고,
     $$
     d + 1 = (2m + 1)\frac{q_0}{2} = m q_0 + \frac{q_0}{2} \iff d \equiv \frac{q_0}{2} - 1 \pmod{q_0}
     $$
     를 얻는다.
   - 왜 자동으로 $d \equiv 7 \pmod 8$일까? $16 \mid q_0$이므로 $\frac{q_0}{2}$은 $8$의 배수이다. 위 식에서 $d + 1 = k \cdot \frac{q_0}{2}$ 역시 $8$의 배수이므로 $d + 1 \equiv 0 \pmod 8$, 즉 $d \equiv -1 \equiv 7 \pmod 8$이 된다.
2. **제4.3절 최종 완결 증명의 선택**: 임의의 양의 정수 $q \ge 1$이 주어졌을 때 제4.3절은
   $$
   q_0 := 18480 q, \qquad d_0 := 9240 q - 1 = \frac{q_0}{2} - 1
   $$
   로 잡는다. 그러면 $8 \mid 18480 \mid q_0$이고, $d_0 + 1 = 9240 q = 8 \cdot 1155 q$이므로 $d_0 \equiv 7 \pmod 8$이다. 또한 $\gcd(d_0, q_0)$를 구해 보면, 관계식 $q_0 - 2d_0 = 18480 q - (18480 q - 2) = 2$에 의해 $d_0$와 $q_0$의 모든 양의 공약수는 $2$를 나누어야 한다($g \in \{1, 2\}$). 그런데 $d_0 = 2(4620 q) - 1$은 홀수($2 \nmid d_0$)이므로 즉시 $\gcd(d_0, q_0) = 1$이 확인된다.

---

## 2. 기약잉여계 $(\mathbb{Z}/q\mathbb{Z})^\times$와 오일러 피 함수 $\varphi(q)$

### 2.1 기약잉여계와 오일러 피 함수 공식

양의 정수 $q \ge 1$로 나눈 모든 나머지들의 집합 $\{0, 1, \dots, q - 1\}$을 $\mathbb{Z}/q\mathbb{Z}$라 쓴다. 정리 2.1(3)에서 보았듯이 이 중에서 법 $q$에 대한 곱셈 역원을 갖는 원소는 오직 $q$와 서로소인 나머지들뿐이다. 이 정예 원소들의 모임을 법 $q$의 **기약잉여계(Reduced residue system)라** 부르고 $(\mathbb{Z}/q\mathbb{Z})^\times$로 표기하며, 그 원소의 개수를 **오일러 피 함수(Euler's totient function)** $\varphi(q)$라 정의한다.

$$
(\mathbb{Z}/q\mathbb{Z})^\times := \big\{a \bmod q : 0 \le a < q,\; \gcd(a, q) = 1\big\}, \qquad \varphi(q) := \big|(\mathbb{Z}/q\mathbb{Z})^\times\big|
$$

예를 들어 $q = 12$일 때 $12$와 서로소인 수는 $\{1, 5, 7, 11\}$이므로 $\varphi(12) = 4$이고, $q = p$가 소수일 때는 $0$을 제외한 $\{1, 2, \dots, p - 1\}$ 전체가 $p$와 서로소이므로 $\varphi(p) = p - 1$이다($q = 1$일 때는 $\gcd(0, 1) = 1$이므로 $\varphi(1) = 1$이다).

**정리 2.3 (오일러 피 함수 공식과 소인수 공유 배수 성질)**
1. 양의 정수 $q \ge 1$의 소인수들에 대하여 다음 공식이 성립한다.
   $$
   \varphi(q) = q \prod_{p \mid q}\left(1 - \frac{1}{p}\right)
   $$
2. 특히 두 양의 정수 $q_0, T \ge 1$에서 **$T$의 모든 소인수가 이미 $q_0$의 약수라면**, 다음 등식이 정확히 성립한다.
   $$
   \varphi(q_0 T) = \varphi(q_0) \cdot T
   $$

**증명.**
(1) 먼저 소수의 거듭제곱 $q = p^k$ ($k \ge 1$)를 생각하자. $1$부터 $p^k$까지의 자연수 $p^k$개 중에서 소수 $p$와 서로소가 아닌 수는 $p$의 배수인 $p, 2p, 3p, \dots, p^{k-1}\cdot p$의 정확히 $p^{k-1}$개뿐이다. 따라서
$$
\varphi(p^k) = p^k - p^{k-1} = p^k\left(1 - \frac{1}{p}\right)
$$
이다. 다음으로 서로소인 두 수 $m, n$ ($\gcd(m, n) = 1$)에 대하여 중국인의 나머지 정리(정리 2.2)는 $x \bmod mn$과 순서쌍 $(x \bmod m, x \bmod n)$ 사이의 일대일 대응을 준다. 이때 $\gcd(x, mn) = 1$일 필요충분조건은 $\gcd(x, m) = 1$이고 동시에 $\gcd(x, n) = 1$인 것이므로, 가능한 순서쌍의 개수는 곱의 법칙에 의해 $\varphi(mn) = \varphi(m)\varphi(n)$이 된다. 이제 일반 양의 정수 $q = \prod_{i=1}^{r} p_i^{k_i}$를 서로소인 소수 거듭제곱들로 소인수분해하면
$$
\varphi(q) = \prod_{i=1}^{r} \varphi(p_i^{k_i}) = \prod_{i=1}^{r} p_i^{k_i}\left(1 - \frac{1}{p_i}\right) = q \prod_{p \mid q}\left(1 - \frac{1}{p}\right)
$$
을 얻는다.
(2) $T$의 모든 소인수가 $q_0$를 나누므로, 곱 $q_0 T$를 나누는 소수들의 집합 $\{p : p \mid q_0 T\}$는 $q_0$를 나누는 소수들의 집합 $\{p : p \mid q_0\}$와 완전히 일치한다. 따라서 (1)의 공식을 적용하면
$$
\varphi(q_0 T) = (q_0 T)\prod_{p \mid q_0 T}\left(1 - \frac{1}{p}\right) = T \cdot \left(q_0 \prod_{p \mid q_0}\left(1 - \frac{1}{p}\right)\right) = \varphi(q_0) \cdot T
$$
이다. $\square$

주증명 제3.1절(2)를 보자. 고정된 $q_0$는 $18480$의 배수이므로 이미 소인수 $2$와 $3$을 둘 다 품고 있다($2, 3 \mid q_0$). 반면 탑 매개변수 $T(s) := 3^{\lfloor \log_3 s \rfloor + 5} 2^s$는 오직 $2$와 $3$만으로 이루어진 수이다. 따라서 $q_1 := q_0 T(s)$에 정리 2.3(2)를 적용하면 왜 원분 확대 차수 $f = \varphi(q_1)$가 한 줄 만에 $f = \varphi(q_0) T(s)$로 깔끔하게 분해되는지 즉시 알 수 있다.

### 2.2 오일러 정리와 곱셈 위수(Multiplicative Order)

$\gcd(a, q) = 1$인 정수 $a$를 법 $q$에서 계속 거듭제곱해 나가면 언젠가는 반드시 $1$로 돌아온다.

**정리 2.4 (오일러 정리, Euler's theorem, 와 곱셈 위수)**
$\gcd(a, q) = 1$인 정수 $a$와 양의 정수 $q \ge 1$에 대하여 다음이 성립한다.
1. **오일러 정리**: $a^{\varphi(q)} \equiv 1 \pmod q$이다(특히 $q = p$가 소수일 때는 **페르마의 소정리** $a^{p-1} \equiv 1 \pmod p$가 된다).
2. $a^k \equiv 1 \pmod q$를 만족하는 가장 작은 양의 정수 $k \ge 1$을 법 $q$에 대한 $a$의 **곱셈 위수(Multiplicative order)라** 한다. 임의의 정수 $m \ge 0$에 대하여
   $$
   a^m \equiv 1 \pmod q \iff k \mid m
   $$
   이며, 특히 $k \mid \varphi(q)$이다.

**증명.**
(1) 기약잉여계 $(\mathbb{Z}/q\mathbb{Z})^\times$의 모든 원소를 $r_1, r_2, \dots, r_{\varphi(q)}$라 하자. 각 원소에 $a$를 곱한 목록 $a r_1, a r_2, \dots, a r_{\varphi(q)}$를 생각하면, $\gcd(a r_i, q) = 1$이므로 여전히 기약잉여계에 속하고, 만약 $a r_i \equiv a r_j \pmod q$이면 양변에 $a$의 역원을 곱해 $r_i \equiv r_j \pmod q$ ($i = j$)이므로 서로 중복도 없다. 즉, 새 목록은 원래 원소들의 순서만 뒤섞은 재배열이다. 따라서 전체 곱은 법 $q$에서 서로 합동이다.
$$
(a r_1)(a r_2)\cdots(a r_{\varphi(q)}) \equiv r_1 r_2 \cdots r_{\varphi(q)} \pmod q \implies a^{\varphi(q)} (r_1 \cdots r_{\varphi(q)}) \equiv r_1 \cdots r_{\varphi(q)} \pmod q
$$
곱 $R := r_1 \cdots r_{\varphi(q)}$ 역시 $q$와 서로소이므로 양변에 $R$의 곱셈 역원을 곱하면 $a^{\varphi(q)} \equiv 1 \pmod q$를 얻는다.
(2) (1)에 의해 $a^n \equiv 1 \pmod q$인 양의 정수(적어도 $n = \varphi(q)$)가 존재하므로 최소의 양의 정수인 위수 $k$가 잘 정의된다. $m$을 $k$로 나눈 몫과 나머지를 $m = kq' + r$ ($0 \le r < k$)이라 쓰면 $a^m = (a^k)^{q'} a^r \equiv 1^{q'} a^r = a^r \pmod q$이다. 따라서 $a^m \equiv 1 \pmod q \iff a^r \equiv 1 \pmod q$인데, $k$의 최소성에 의해 $0 \le r < k$ 범위에서 $a^r \equiv 1 \pmod q$가 되는 경우는 오직 $r = 0$($k \mid m$)뿐이다. 여기에 $m = \varphi(q)$를 대입하면 $k \mid \varphi(q)$이다. $\square$

### 2.3 소수 거듭제곱 법에서의 위수 리프팅 (Lifting the Exponent)

주증명 제3.2절 정리 3.1 증명(1)에서는 $2$의 높은 거듭제곱 법 $2^{s+v}$에서 정확히 위수 $2^s$를 갖는 원소와, $3$의 거듭제곱 법 $3^{\lfloor \log_3 s \rfloor + 5}$에서 정확히 위수 $l_0(s) = 3^{\lfloor \log_3 s \rfloor + 4}$를 갖는 원소 $4$를 사용한다. 이항전개를 이용한 귀납법으로 이 두 위수 공식을 직접 증명해 두면 제3.2절이 아주 투명해진다.

**보조정리 2.5 ($2$-진 및 $3$-진 거듭제곱 위수 공식)**
1. 정수 $v \ge 2$와 홀수 $u$ ($2 \nmid u$)가 주어졌을 때, 모든 정수 $s \ge 0$에 대하여 어떤 홀수 $u_s$ ($2 \nmid u_s$)가 존재하여
   $$
   (1 + 2^v u)^{2^s} = 1 + 2^{v+s} u_s
   $$
   를 만족한다. 따라서 법 $2^{v+s}$에서 $1 + 2^v u$의 곱셈 위수는 **정확히 $2^s$이다.**
2. 모든 정수 $m \ge 0$에 대하여 $3$으로 나누어떨어지지 않는 어떤 정수 $w_m$ ($3 \nmid w_m$)이 존재하여
   $$
   4^{3^m} = 1 + 3^{m+1} w_m
   $$
   를 만족한다. 따라서 법 $3^{m+1}$에서 $4$의 곱셈 위수는 **정확히 $3^m$이다.**

**증명.**
(1) $s \ge 0$에 대한 수학적 귀납법을 쓴다. $s = 0$일 때는 $u_0 = u$(홀수)로 자명하다. 어떤 $s \ge 0$에서 $(1 + 2^v u)^{2^s} = 1 + 2^{v+s} u_s$ ($2 \nmid u_s$)가 성립한다고 가정하고 양변을 제곱하자.
$$
\begin{aligned}
(1 + 2^v u)^{2^{s+1}} &= \big(1 + 2^{v+s} u_s\big)^2 = 1 + 2 \cdot 2^{v+s} u_s + 2^{2(v+s)} u_s^2 \\
&= 1 + 2^{v+s+1}\big(u_s + 2^{v+s-1} u_s^2\big)
\end{aligned}
$$
여기서 가정 $v \ge 2$와 $s \ge 0$ 덕분에 지수 $v + s - 1 \ge 2 + 0 - 1 = 1$이다. 따라서 $2^{v+s-1} u_s^2$은 짝수이고 $u_s$는 홀수이므로, $u_{s+1} := u_s + 2^{v+s-1} u_s^2$은 홀수가 되어 귀납 단계가 성립한다.
이제 위수를 판정하자. $s = 0$이면 법 $2^v$에서 $1 + 2^v u \equiv 1$이므로 위수는 $1 = 2^0$이다. $s \ge 1$일 때 위 식에 의해 $(1 + 2^v u)^{2^s} = 1 + 2^{v+s} u_s \equiv 1 \pmod{2^{v+s}}$이므로 정리 2.4(2)에 의해 위수 $k$는 $2^s$의 약수($1, 2, \dots, 2^{s-1}, 2^s$ 중 하나)여야 한다. 만약 $k < 2^s$라면 $k \mid 2^{s-1}$이어서 $(1 + 2^v u)^{2^{s-1}} \equiv 1 \pmod{2^{v+s}}$이어야 하는데, $s - 1$ 단계 식 $(1 + 2^v u)^{2^{s-1}} = 1 + 2^{v+s-1} u_{s-1}$에서 $u_{s-1}$이 홀수이므로 $2^{v+s} \nmid 2^{v+s-1} u_{s-1}$이어서 모순이다. 그러므로 위수는 정확히 $2^s$이다.
(2) $4 = 1 + 3 \cdot 1$이므로 $m = 0$일 때 $w_0 = 1$ ($3 \nmid 1$)로 성립한다. $4^{3^m} = 1 + 3^{m+1} w_m$ ($3 \nmid w_m$)의 양변을 세제곱하면 $(1 + A)^3 = 1 + 3A + 3A^2 + A^3$에 의해
$$
\begin{aligned}
4^{3^{m+1}} &= 1 + 3 \cdot 3^{m+1} w_m + 3 \cdot 3^{2m+2} w_m^2 + 3^{3m+3} w_m^3 \\
&= 1 + 3^{m+2}\big(w_m + 3^{m+1} w_m^2 + 3^{2m+1} w_m^3\big)
\end{aligned}
$$
이다. $m \ge 0$이므로 $m + 1 \ge 1$과 $2m + 1 \ge 1$이 성립하여 뒤의 두 항은 $3$의 배수이고 $w_m$은 $3$의 배수가 아니므로 $w_{m+1} := w_m + 3^{m+1} w_m^2 + 3^{2m+1} w_m^3$ 역시 $3 \nmid w_{m+1}$이다. (1)과 완전히 같은 약수 논리로 $4^{3^m} \equiv 1 \pmod{3^{m+1}}$이면서 $m \ge 1$일 때 $4^{3^{m-1}} = 1 + 3^m w_{m-1} \not\equiv 1 \pmod{3^{m+1}}$이므로, 법 $3^{m+1}$에서 $4$의 곱셈 위수는 정확히 $3^m$이다. $\square$

> **주증명 제3.2절 연결**: 제3.2절에서 $q_0 = 2^v u_0$ ($2 \nmid u_0$; $16 \mid q_0$이므로 $v \ge 4 \ge 2$)로 쓰고 $g_{\mathrm{int}} := 3 l_0(s) q_0 + 1 = 1 + 2^v(3 l_0(s) u_0)$를 정의한다. $3 l_0(s) u_0$가 홀수이므로 보조정리 2.5(1)에 의해 $g_{\mathrm{int}}$는 법 $2^{v+s}$에서 정확히 위수 $2^s$를 갖는다. 또한 $m = \lfloor \log_3 s \rfloor + 4$를 보조정리 2.5(2)에 대입하면 법 $3^{m+1} = 3^{\lfloor \log_3 s \rfloor + 5}$에서 $4$의 위수는 정확히 $3^m = l_0(s)$가 되어, $0 < i < l_0(s)$일 때 절대 $4^i \equiv 1 \pmod{3^{\lfloor \log_3 s \rfloor + 5}}$이 될 수 없다는 제3.2절의 모순법 줄이 그대로 증명된다.

---

## 3. 이차잉여, 르장드르 기호, 가우스의 이차상호법칙

### 3.1 시계 세계의 제곱수 판별기: 이차잉여와 르장드르 기호

실수 세계에서는 양수는 제곱근을 갖고 음수는 제곱근을 갖지 않는다. 그렇다면 홀수 소수 $d$를 법으로 하는 시계 산술 $(\mathbb{Z}/d\mathbb{Z})^\times$에서는 어떤 수가 제곱수가 될까? 예를 들어 $d = 7$일 때 $1$부터 $6$까지의 수를 각각 제곱해 법 $7$의 나머지를 구해 보자.

$$
1^2 \equiv 1, \quad 2^2 \equiv 4, \quad 3^2 \equiv 2, \quad 4^2 \equiv (-3)^2 \equiv 2, \quad 5^2 \equiv (-2)^2 \equiv 4, \quad 6^2 \equiv (-1)^2 \equiv 1 \pmod 7
$$

놀랍게도 $0$이 아닌 $6$개의 나머지 중 정확히 절반인 $\{1, 2, 4\}$만 제곱수로 나타나고, 나머지 절반인 $\{3, 5, 6\}$은 어떤 정수를 제곱해도 절대 나타나지 않는다. 이는 모든 홀수 소수 $d$에서 보편적인 현상이다. $x, y \in (\mathbb{Z}/d\mathbb{Z})^\times$에 대하여 $x^2 \equiv y^2 \pmod d \iff d \mid (x - y)(x + y) \iff y \equiv \pm x \pmod d$이고, $d$가 홀수 소수이면 $x \not\equiv -x \pmod d$이므로 항상 $\{x, -x\}$ 두 개씩 짝을 지어 같은 제곱수를 만들어 내기 때문이다. 따라서 $d - 1$개의 원소 중 정확히 절반인 $\frac{d - 1}{2}$개가 법 $d$의 제곱수(**이차잉여, Quadratic residue**)가 되고, 나머지 $\frac{d - 1}{2}$개는 제곱수가 아닌 수(**이차비잉여, Quadratic non-residue**)가 된다.

1798년 아드리앵마리 르장드르(Adrien-Marie Legendre)는 정수 $n$이 홀수 소수 $d$에 대해 어느 쪽에 속하는지를 $+1, -1, 0$ 세 숫자로 알려 주는 **르장드르 기호(Legendre symbol)를** 도입하였다. 주증명에서는 허수 이차체 $K = \mathbb{Q}(\sqrt{-d})$와의 연결 때문에 이 기호를 $\chi_K(n)$으로도 함께 표기한다.

$$
\chi_K(n) := \left(\frac{n}{d}\right) = \begin{cases}
1, & d \nmid n,\; \exists x \in \mathbb{Z} \text{ s.t. } n \equiv x^2 \pmod d, \\
-1, & d \nmid n,\; \forall x \in \mathbb{Z},\; n \not\equiv x^2 \pmod d, \\
0, & d \mid n.
\end{cases}
$$

> **주의**: 르장드르 기호 $\left(\frac{n}{d}\right)$는 괄호 안에 분수처럼 가로줄을 그어 쓰는 전통 표기법일 뿐, 나눗셈 분수 $\frac{n}{d}$가 아니다.

여기서 주증명 제2.1절과 제4.2절을 관통하는 가중치 $\Lambda_K(n) = \Lambda(n)(1 - \chi_K(n))$에서 **선택 필터 $1 - \chi_K(n)$이** 하는 역할을 확인해 보자.
- $\chi_K(p) = 1$인 소수(훗날 [`03_algebraic_number_theory`](../03_algebraic_number_theory/README.md)에서 배울 $K$의 **분해 소수, Split prime**)에서는 $1 - \chi_K(p) = 1 - 1 = 0$이 되어 합에서 완전히 지워진다.
- $\chi_K(p) = -1$인 소수(**비분해 관성 소수, Inert prime**)에서는 $1 - \chi_K(p) = 1 - (-1) = 2$가 되어 가중치 $2$로 살아남는다(유일한 분기 소수 $p = d$에서는 $1 - 0 = 1$이다).

즉, $1 - \chi_K(n)$은 제5장의 CM 타원곡선 미분 가분성 이득을 실제로 만들어 내는 비분해 소수들만 골라 담는 정밀한 체(Sieve) 스위치이다(구체적인 작동 모습은 아래 3.4절의 **그림 2.1** 참고).

### 3.2 오일러 판정법과 완전 곱셈성

실수에서 $($음수$) \times ($음수$) = ($양수$)$가 되듯, 시계 산술에서도 $($제곱수 아닌 수$) \times ($제곱수 아닌 수$) = ($제곱수$)$가 성립할까? 오일러 판정법이 이에 대해 명쾌한 긍정의 답을 준다.

**정리 2.6 (오일러 판정법, Euler's criterion, 과 완전 곱셈성)**
홀수 소수 $d$와 임의의 정수 $a, b \in \mathbb{Z}$에 대하여 다음이 성립한다.
1. **오일러 판정법**:
   $$
   \left(\frac{a}{d}\right) \equiv a^{\frac{d-1}{2}} \pmod d
   $$
2. **완전 곱셈성(Complete multiplicativity)**:
   $$
   \left(\frac{ab}{d}\right) = \left(\frac{a}{d}\right)\left(\frac{b}{d}\right)
   $$
3. **제1 보충법칙**: $\left(\frac{-1}{d}\right) = (-1)^{\frac{d-1}{2}}$이다(즉, $d \equiv 1 \pmod 4$이면 $+1$, $d \equiv 3 \pmod 4$이면 $-1$).

**증명.**
(1) $d \mid a$이면 양변 모두 법 $d$에서 $0$과 합동이므로 성립한다. 이제 $d \nmid a$라 하자. 페르마의 소정리(정리 2.4(1))에 의해 $a^{d-1} \equiv 1 \pmod d$이므로 인수분해하면
$$
d \,\Big|\, \big(a^{d-1} - 1\big) = \left(a^{\frac{d-1}{2}} - 1\right)\left(a^{\frac{d-1}{2}} + 1\right)
$$
이다. $d$는 소수이므로 $a^{\frac{d-1}{2}} \equiv 1 \pmod d$이거나 $a^{\frac{d-1}{2}} \equiv -1 \pmod d$이다.
- 만약 $a$가 이차잉여($a \equiv x^2 \pmod d$, $d \nmid x$)라면, $a^{\frac{d-1}{2}} \equiv (x^2)^{\frac{d-1}{2}} = x^{d-1} \equiv 1 \pmod d$이다.
- 법 $d$의 다항식 $X^k - 1$ ($k = \frac{d-1}{2}$)은 차수가 $\frac{d-1}{2}$인 다항식이므로 법 $d$에서 최대 $\frac{d-1}{2}$개의 근만 가질 수 있다(소수 법에서는 조립제법 인수분해 $(X - r_1)Q(X)$가 그대로 작동하기 때문이다). 그런데 이미 $\frac{d-1}{2}$개의 이차잉여들이 이 방정식의 근 자리를 모두 채웠으므로, 이차비잉여인 $a$는 절대 $a^{\frac{d-1}{2}} \equiv 1 \pmod d$을 만족할 수 없고 남는 선택지인 $a^{\frac{d-1}{2}} \equiv -1 \pmod d$을 만족해야 한다.
따라서 모든 경우에 $\left(\frac{a}{d}\right) \equiv a^{\frac{d-1}{2}} \pmod d$이다.
(2) 지수법칙과 (1)에 의해
$$
\left(\frac{ab}{d}\right) \equiv (ab)^{\frac{d-1}{2}} = a^{\frac{d-1}{2}} b^{\frac{d-1}{2}} \equiv \left(\frac{a}{d}\right)\left(\frac{b}{d}\right) \pmod d
$$
이다. 좌변과 우변은 모두 집합 $\{-1, 0, 1\}$의 원소이므로 두 수의 차이는 기껏해야 $0, \pm 1, \pm 2$ 중 하나인데, 홀수 소수 $d \ge 3$은 $\pm 1$이나 $\pm 2$를 나눌 수 없으므로 합동식이 정확한 등식 $\left(\frac{ab}{d}\right) = \left(\frac{a}{d}\right)\left(\frac{b}{d}\right)$가 된다.
(3) (1)에 $a = -1$을 대입하고 $d \ge 3$에서 $\pm 1$이 법 $d$로 구분됨을 쓰면 즉시 $\left(\frac{-1}{d}\right) = (-1)^{\frac{d-1}{2}}$을 얻는다. $\square$

### 3.3 가우스의 이차상호법칙과 야코비 기호

어떤 홀수 소수 $p$(예: $p = 5$)가 엄청나게 큰 홀수 소수 $d$(예: $d = 1000003$)를 법으로 할 때 제곱수인지 아닌지 판별하려면 $1$부터 $500001$까지 다 제곱해 보아야 할까? 1796년 열아홉 살의 가우스는 "$p$가 법 $d$에서 제곱수인가?"라는 어려운 질문을 뒤집어 **"$d$가 작은 법 $p$에서 제곱수인가?"라는 아주 쉬운 질문으로** 순식간에 바꾸어 주는 정수론의 황금 정리를 증명하였다.

**정리 2.7 (가우스의 이차상호법칙, Law of quadratic reciprocity)** *(C. F. Gauss, Disquisitiones Arithmeticae, 1801 — 증명 해설은 [`appendix/02` 이차상호법칙 문서](../../appendix/02_algebra_and_geometry_theorems/quadratic_reciprocity_and_two_squares.md) 참고)*
서로 다른 두 홀수 소수 $p \neq d$에 대하여 다음 세 법칙이 성립한다.
1. **상호법칙**:
   $$
   \left(\frac{p}{d}\right)\left(\frac{d}{p}\right) = (-1)^{\frac{p-1}{2}\frac{d-1}{2}}
   $$
   즉, $p$와 $d$ 중 적어도 하나가 $4$로 나누어 $1$이 남으면 $\left(\frac{p}{d}\right) = \left(\frac{d}{p}\right)$이고, **둘 다 $4$로 나누어 $3$이 남을 때만** 부호가 뒤집혀 $\left(\frac{p}{d}\right) = -\left(\frac{d}{p}\right)$가 된다.
2. **제1 보충법칙**: $\left(\frac{-1}{d}\right) = (-1)^{\frac{d-1}{2}}$
3. **제2 보충법칙**: $d \equiv \pm 1 \pmod 8$이면 $+1$, $d \equiv \pm 3 \pmod 8$이면 $-1$이다.
   $$
   \left(\frac{2}{d}\right) = (-1)^{\frac{d^2 - 1}{8}} = \begin{cases} 1, & d \equiv \pm 1 \pmod 8, \\ -1, & d \equiv \pm 3 \pmod 8. \end{cases}
   $$

아울러 카를 구스타프 야코비(Carl Gustav Jacob Jacobi, 1837)는 분모 자리에 홀수 소수뿐 아니라 임의의 양의 홀수 $m = \prod_{i} p_i^{e_i}$를 넣을 수 있도록 $\left(\frac{a}{m}\right) := \prod_{i} \left(\frac{a}{p_i}\right)^{e_i}$로 정의한 **야코비 기호(Jacobi symbol)를** 도입하였다(단, $m = 1$일 때는 빈 곱으로 $\left(\frac{a}{1}\right) = 1$). 야코비 기호 역시 $\gcd(m, n) = 1$인 양의 홀수 $m, n$에 대해 똑같은 상호법칙 $\left(\frac{m}{n}\right)\left(\frac{n}{m}\right) = (-1)^{\frac{m-1}{2}\frac{n-1}{2}}$과 제1·제2 보충법칙을 그대로 만족한다.

### 3.4 주증명 직접 검산 연습: 왜 $q_1$의 모든 소인수 $p$에 대해 $\chi_K(p) = 1$인가?

이제 이 단원의 하이라이트로서, [`main_proof` 제3.1절(1)](../../main_proof/README.md)의 다음 핵심 문장을 한 치의 생략도 없이 직접 증명해 보자.

> *"고정 매개변수가 $18480 \mid q_0$, $q_0 \mid 2(d + 1)$, $q_0 \nmid (d + 1)$을 만족할 때, $q_1 = q_0 T(s)$를 나누는 모든 소수 $p$에 대하여 $\chi_K(p) = \left(\frac{p}{d}\right) = 1$이다. 따라서 비분해 소수($\chi_K(p) \neq 1$)는 반드시 $p \ge 13$을 만족하며 $\gcd(q_1, d) = 1$이다."*

**단계별 검산.**
1. 1.4절에서 이미 확인했듯 $16 \mid 18480 \mid q_0$ 조건으로부터 $d \equiv 7 \pmod 8$이다. 또한 $T(s) = 3^{\lfloor \log_3 s \rfloor + 5} 2^s$의 소인수는 $2, 3$뿐인데 $2, 3 \mid 18480 \mid q_0$이므로, 소수 $p$가 $q_1$을 나누면 반드시 $p \mid q_0$이다.
2. **경우 1 ($p = 2$일 때)**: $d \equiv 7 \pmod 8$이므로 정리 2.7(3)의 제2 보충법칙에 의해 즉시
   $$
   \chi_K(2) = \left(\frac{2}{d}\right) = (-1)^{\frac{d^2 - 1}{8}} = +1
   $$
   이다($d = 8k + 7$이면 $\frac{d^2 - 1}{8} = 8k^2 + 14k + 6$으로 항상 짝수이다).
3. **경우 2 ($p \mid q_0$가 홀수 소수일 때)**: $p$가 홀수($\gcd(p, 2) = 1$)이고 $p \mid q_0 \mid 2(d + 1)$이므로 유클리드 보조정리(정리 2.1(2))에 의해 $p \mid (d + 1)$, 즉
   $$
   d \equiv -1 \pmod p
   $$
   이다(게다가 $8 \mid d + 1$이고 $\gcd(4, p) = 1$이므로 $4p \mid (d + 1)$도 성립하여 $p \neq d$임이 확실하다). 이제 홀수 소수 $p$와 $d$ 사이에 가우스의 이차상호법칙(정리 2.7(1))을 적용하자. $d \equiv 7 \equiv 3 \pmod 4$이므로 $\frac{d - 1}{2}$은 항상 홀수이고, 따라서 $(-1)^{\frac{p-1}{2}\frac{d-1}{2}} = (-1)^{\frac{p-1}{2}}$이다. 양변에 $\left(\frac{d}{p}\right) \in \{\pm 1\}$을 곱하고 $d \equiv -1 \pmod p$와 제1 보충법칙을 차례로 대입하면
   $$
   \chi_K(p) = \left(\frac{p}{d}\right) = (-1)^{\frac{p-1}{2}}\left(\frac{d}{p}\right) = (-1)^{\frac{p-1}{2}}\left(\frac{-1}{p}\right) = (-1)^{\frac{p-1}{2}} \cdot (-1)^{\frac{p-1}{2}} = (-1)^{p-1} = +1
   $$
   이 된다(원문처럼 야코비 기호를 쓰면 $4p \mid d + 1 \implies d \equiv 4p - 1 \pmod{4p}$와 $\left(\frac{4}{d}\right) = 2^2 \bmod d \implies 1$을 묶어 $\left(\frac{p}{d}\right) = \left(\frac{4p}{d}\right) = \left(\frac{4p}{4p-1}\right) = 1$로 한 줄에 쓸 수도 있다).
4. **결론 도출**: $18480 = 2^4 \cdot 3 \cdot 5 \cdot 7 \cdot 11$이 $q_0$를 나누므로, $13$보다 작은 다섯 소수 $p \in \{2, 3, 5, 7, 11\}$은 모두 $q_1$의 약수이며 방금 증명에 의해 예외 없이 $\chi_K(p) = +1$을 만족한다. 따라서 $\chi_K(p) \neq 1$(즉 $\chi_K(p) \in \{0, -1\}$)인 소수 $p$는 처음 다섯 소수 중 어느 것도 될 수 없으므로 최소한 여섯 번째 소수인 **$p \ge 13$ 이상이어야** 한다. 또한 $\chi_K(d) = 0 \neq 1$이므로 $d$는 절대 $q_1$의 소인수가 될 수 없어 $\gcd(q_1, d) = 1$까지 동시에 증명된다.

왜 원문 저자들이 하필 $18480 = 16 \cdot 3 \cdot 5 \cdot 7 \cdot 11$이라는 낯선 상수를 골랐는지 이제 완전히 납득할 수 있다. 작은 소수 $2, 3, 5, 7, 11$을 모두 분해 소수($\chi_K(p) = 1$)로 밀어 넣어, 제5장에서 까다로운 $p$-진 분석을 해야 하는 비분해 소수들이 전부 $p \ge 13$이라는 넉넉한 크기를 갖도록 처음부터 설계한 것이다.

![법 7 제곱 사상의 절반 분할과 선택 필터의 소수 체 작동](../../img/00_bridge/02_quadratic_residues_and_filter.png)

> **그림 2.1**: (a) 기약잉여계 $(\mathbb{Z}/7\mathbb{Z})^\times$에서 제곱 사상 $x \mapsto x^2 \pmod 7$은 $\{\pm x\}$ 쌍을 하나로 접어 전체 원소의 정확히 절반을 이차잉여($\chi_K = +1$), 나머지 절반을 이차비잉여($\chi_K = -1$)로 나눈다. (b) 주증명 제4.3절의 $q = 1$ 실제 매개변수($q_0 = 18480$, 소수 $d_0 = 9239$)에서 계산한 선택 필터 $1 - \chi_K(p)$의 값. $18480$의 소인수인 작은 소수 $p \le 11$은 모두 $\chi_K(p) = +1$이 되어 가중치 $0$으로 소거되고, 비분해 관성 소수($\chi_K(p) = -1$, 가중치 $2$)는 오직 $p \ge 13$ 구간에서만 나타난다.

다음 단원인 [`03_sets_groups_rings_fields.md`](./03_sets_groups_rings_fields.md)에서는 방금 다룬 기약잉여계 $(\mathbb{Z}/q_1\mathbb{Z})^\times$를 비롯한 대수적 구조들의 공통 언어인 군, 환, 체, 준동형사상과 구면 베렌트 구성의 핵심 원리를 살펴본다.
