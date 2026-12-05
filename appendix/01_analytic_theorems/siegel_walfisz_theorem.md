# 등차수열 속 소수에 대한 지겔-발피시 정리

> **상위 목차**: [`appendix/01_analytic_theorems/`](./README.md) | **연계 교과서**: [`textbook/03_algebraic_number_theory/03`단원](../../textbook/03_algebraic_number_theory/03_behrend_sets_and_siegel_walfisz.md)

## 출처 문헌 (References)

- **지겔의 예외적 실수 영점 부등식**: Carl Ludwig Siegel, *Über die Classenzahl quadratischer Zahlkörper*, Acta Arith. **1** (1935), 83–86.
- **등차수열 소수 정리의 균등 오차항**: Arnold Walfisz, *Zur additiven Zahlentheorie. II*, Math. Z. **40** (1936), 592–607.
- **표준 현대 교재**: Hugh L. Montgomery & Robert C. Vaughan, *Multiplicative Number Theory I: Classical Theory*, Cambridge Univ. Press (2007), Chapter 11 (Theorem 11.11, Theorem 11.16, Corollary 11.19–11.21); Henryk Iwaniec & Emmanuel Kowalski, *Analytic Number Theory*, AMS Colloquium Publications **53** (2004), Theorem 5.29.

---

## 1. 정리의 정확한 진술

서로소인 양의 정수 $a, q$ ($\gcd(a, q) = 1$)에 대하여, 법 $q$의 합동류 $n \equiv a \pmod q$에 속하는 소수 거듭제곱의 가중합을 $\psi(X; q, a) := \sum_{\substack{n \le X \\ n \equiv a \pmod q}} \Lambda(n)$이라 표기하자.

**정리 A (고전적 지겔-발피시 정리, Siegel–Walfisz Theorem)**
임의의 고정된 양수 $A > 0$에 대하여 양수 상수 $c_A > 0$와 $C_A > 0$가 존재하여, $X \ge 2$, $1 \le q \le (\log X)^A$, 그리고 $\gcd(a, q) = 1$을 만족하는 모든 $(X, q, a)$에 대하여 다음 점근 부등식이 균등하게 성립한다.

$$
\left|\psi(X; q, a) - \frac{X}{\varphi(q)}\right| \le C_A X \exp\big(-c_A\sqrt{\log X}\big)
$$

마찬가지로 순수한 소수 개수 계량 함수 $\pi(X; q, a) := \#\{p \le X \text{ 소수} : p \equiv a \pmod q\}$에 대해서도 적분 로그 함수 $\mathrm{Li}(X) := \int_2^X \frac{dt}{\log t}$와 비교할 때 $\left|\pi(X; q, a) - \frac{\mathrm{Li}(X)}{\varphi(q)}\right| \le C'_A X \exp(-c'_A\sqrt{\log X})$가 균등하게 성립한다.

**정리 B (짧은 로그 창에서의 합동류 소수 존재성 — 주증명 제3.2절 형태)**
임의의 고정된 양의 정수 $n \ge 1$에 대하여 충분히 큰 양수 $W$를 택하자. 만약 양의 정수 법 $Q$가 $1 \le Q \le W^n$을 만족한다면, 구간 $[W, W^{n+7}]$ 안에 포함되는 길이 $W$짜리 **모든** 닫힌 구간 $[U, U + W] \subseteq [W, W^{n+7}]$마다 합동 조건과 크기 조건

$$
p \equiv 1 \pmod Q \qquad \text{및} \qquad U \le \log p \le U + W \quad \big(\text{즉, } p \in [e^U, e^{U+W}]\big)
$$

을 동시에 만족하는 소수 $p$가 적어도 하나 존재한다.

---

## 2. 핵심 증명 스케치 1: 왜 법 $q$가 커질 때 지겔의 정리가 필요한가?

[`classical_zero_free_region.md`](./classical_zero_free_region.md)에서는 **고정된** 법 $q$에 대한 유한 개의 $L(s, \chi)$를 다루었으나, 주증명 제3.2절에서는 변수 $x$가 커짐에 따라 법 $Q = q_2^2 = (q_0 d)^{2(s+6)}$도 함께 증가한다. 법 $q$에 따라 균등하게 무영점 영역을 잡으려 할 때 마주치는 유일한 장애물이 바로 **지겔 영점(Siegel zero, 또는 란다우-지겔 예외 영점)** 가능성이다.

1. **복소 영점의 균등 경계 (Landau–Page)**: 허수부 $t \neq 0$이거나 복소(비실수) 지표 $\chi \bmod q$인 경우, 드 라 발레푸생의 부등식 $3 + 4\cos\theta + \cos 2\theta \ge 0$을 정량화하면 절대 상수 $c_1 > 0$가 존재하여 영역 $\mathrm{Re}(s) \ge 1 - \frac{c_1}{\log(q(|t| + 4))}$ 안에 영점이 전혀 없다. 또한 법 $q$ 전체에서 실수 원시 지표의 실수 영점은 구간 $\left[1 - \frac{c_1}{\log q}, 1\right)$ 안에 **기껏해야 단 한 개** $\beta_1$만 존재할 수 있다(Page, 1935).
2. **지겔의 정리 (Siegel, 1935)**: 만약 예외적인 실수 이차 지표 $\chi_1 \bmod q$가 $1$에 매우 가까운 실수 영점 $\beta_1$을 갖는다면 평균값 정리에 의해 $L(1, \chi_1) = (1 - \beta_1)|L'(\xi, \chi_1)| \ll (1 - \beta_1)\log^2 q$이므로 $L(1, \chi_1)$이 비정상적으로 작아야 한다. 지겔은 두 이차 수체 $K_1, K_2$의 합성체(사차체 $K_1 K_2$)의 데데킨트 제타 함수 $\zeta_{K_1 K_2}(s) = \zeta(s)L(s, \chi_1)L(s, \chi_2)L(s, \chi_1\chi_2)$가 음이 아닌 디리클레 계수를 갖는다는 대수적 사실과 에스터만(Estermann)의 해석적 보간법을 결합하여, 임의의 $\varepsilon > 0$에 대해 상수 $C(\varepsilon) > 0$가 존재해
   $$
   L(1, \chi_1) \ge C(\varepsilon)\,q^{-\varepsilon} \implies 1 - \beta_1 \ge C'(\varepsilon)\,q^{-\varepsilon}
   $$
   이 성립함을 증명하였다.
3. **발피시의 결합 ($q \le (\log X)^A$ 영역)**: $\varepsilon := \frac{1}{4A}$로 고정하자. $q \le (\log X)^A$이면 지겔의 하계는 $1 - \beta_1 \ge C'\,(\log X)^{-1/4}$을 보장한다. 이제 절단 높이 $T := \exp(\frac{1}{2}\sqrt{\log X})$에서 페론 공식(또는 평활 가중 합)으로 $\psi(X; q, a) = \frac{1}{\varphi(q)}\sum_{\chi \bmod q}\overline{\chi}(a)\psi(X, \chi)$를 평가하자.
   - 복소 영점들의 기여는 $\mathrm{Re}(\rho) \le 1 - \frac{c_1}{\log(qT)} \ll 1 - \frac{c_2}{\sqrt{\log X}}$이므로 $X^\rho$의 크기가 $X\exp(-c_3\sqrt{\log X})$ 이하이다.
   - 가능한 단일 예외 영점 $\beta_1$의 기여 역시 $X^{\beta_1} \le X\exp\big(-C'(\log X)^{3/4}\big) \ll X\exp(-c_3\sqrt{\log X})$로 훨씬 작게 눌린다.
   두 기여를 합치면 $\varphi(q)$개의 지표에 대해 합산하더라도($(\log X)^A$는 $\exp(\frac{1}{2}c_3\sqrt{\log X})$에 흡수되므로) 정리 A의 균등 오차항 $C_A X \exp(-c_A\sqrt{\log X})$가 확립된다.

> **비효과성(Ineffectiveness)에 대한 중요 노트**: 지겔의 상수 $C(\varepsilon)$은 귀류법("만약 $L(1, \chi_1)$이 극도로 작은 기준 지표가 하나 있다면 그 지표가 나머지 모든 지표를 밀어낸다")으로 얻어지므로 구체적인 수치 계산이 불가능한 비효과적 상수이다. 그러나 주증명 제3.2절의 정리 3.1과 제4.3절의 정리 4.3은 주어진 고정 $(q_0, d, \varepsilon)$에 대해 **"충분히 큰 모든 $x$에 대하여 존재한다($\exists X_0,\; \forall x \ge X_0$)"** 는 점근적 존재성만을 필요로 하므로, 지겔-발피시 정리의 유한 임계치 존재성만으로 논리적 공백이나 비효과성 문제 없이 100% 엄밀하게 작동한다(그리고 증명이 최종 완결된 뒤에는 정리 1.1의 GRH 자체가 모든 지겔 영점의 부재를 사후에 함의한다).

---

## 3. 핵심 증명 스케치 2: 정리 A에서 짧은 로그 창 존재성(정리 B) 유도

고정된 자연수 $n \ge 1$에 대하여 $A := n$으로 두고 정리 A의 상수 $c_n, C_n > 0$를 가져오자. 구간 $[U, U + W] \subseteq [W, W^{n+7}]$에 대하여 $X_1 := e^U$, $X_2 := e^{U+W}$로 놓는다.
1. **지겔-발피시 조건 확인**: $U \le W^{n+7}$이 아니라 **아랫방향 부등식** $U \ge W$로부터 $\log X_1 = U \ge W$이고 $\log X_2 = U + W \ge W$이다. 따라서 가정 $Q \le W^n$은
   $$
   Q \le W^n \le (\log X_1)^n \le (\log X_2)^n
   $$
   을 만족하므로, $X = X_1$과 $X = X_2$ 모두에 지수 $A = n$인 정리 A($a = 1$)를 그대로 적용할 수 있다.
2. **창 내부 소수 거듭제곱 합의 하계**: 구간 $(X_1, X_2]$ 안에 있는 $m \equiv 1 \pmod Q$의 가중합은 삼각부등식에 의해
   $$
   \psi(X_2; Q, 1) - \psi(X_1; Q, 1) \ge \frac{X_2 - X_1}{\varphi(Q)} - 2 C_n X_2 \exp\big(-c_n\sqrt{U}\big)
   $$
   이다($\log X_1 = U \le \log X_2$이고 $X_1 < X_2$이므로 두 오차항 모두 $C_n X_2 \exp(-c_n\sqrt{U})$ 이하이다).
3. **주항과 오차항 및 거듭제곱 찌꺼기 비교**: $\varphi(Q) \le Q \le W^n$이고, 충분히 큰 $W \ge 2$에서 $X_2 - X_1 = X_2(1 - e^{-W}) \ge \frac{1}{2}X_2$이므로 주항은 적어도 $\frac{X_2}{2 W^n}$ 이상이다. 반면 $U \ge W$이므로 오차항의 감소 인자는 $\exp(-c_n\sqrt{U}) \le \exp(-c_n\sqrt{W})$이다. 지수 감소 함수 $\exp(-c_n\sqrt{W})$는 다항식 역수 $W^{-n}$보다 비교할 수 없이 빠르게 작아지므로, 충분히 큰 $W$에서 $\psi(X_2; Q, 1) - \psi(X_1; Q, 1) \ge \frac{X_2}{4 W^n}$이다.
4. **소수 거듭제곱($p^k, k \ge 2$) 기여 제거**: 구간 $(X_1, X_2]$ 안에서 $k \ge 2$인 거듭제곱 $p^k \le X_2$들의 가중합 전체는 합동 조건을 무시하더라도 체비쇼프 추정에 의해 기껏해야 $O(\sqrt{X_2}\log X_2)$이다. 한편 위쪽 경계 $U + W \le W^{n+7} + W \le 2 W^{n+7}$로부터 $\sqrt{X_2} = e^{-(U+W)/2} X_2 \le e^{-W/2} X_2 \ll \frac{X_2}{8 W^n}$이므로, $k \ge 2$인 항들을 전부 빼고도 순수 소수($k = 1$)들의 합 $\sum_{\substack{X_1 < p \le X_2 \\ p \equiv 1 \pmod Q}} \log p > 0$이 양수로 살아남는다. 따라서 구간 $[e^U, e^{U+W}]$ 안에 $p \equiv 1 \pmod Q$인 소수 $p$가 반드시 존재한다.

---

## 4. 주증명(`main_proof/`)에서의 활용 위치

- **[제3장 3.2절 정리 3.1 증명(3)](../../main_proof/03_admissible_data_and_lattice_heights.md)**: 보조 척도 $W = x^{\varepsilon/6}$에 대하여 법 $Q = q_2^2 = (q_0 d)^{2(s+6)} \le W^n$이 성립하도록 차원 정수 $n > \frac{6 \cdot 99 q_0 d}{\varepsilon}$을 먼저 고정한다.
  1. **주레벨 $M = p_0 p_1$ 구성**: 구간 $[10\log b, 11\log b] \subset [W, W^{n+7}]$ 안에 서로 겹치지 않는 $h_K + 1$개의 창 $[10\log b + 2iW, 10\log b + (2i + 1)W]$를 배치하고 정리 B를 적용해 서로 다른 소수 $p_0, \dots, p_{h_K} \equiv 1 \pmod{q_2^2}$를 뽑는다. 이어서 $K$의 아이디얼 유군 $\mathrm{Cl}(\mathcal{O}_K)$ (원소 개수 $h_K$) 위에 비둘기집 원리를 적용해 주 아이디얼 생성원 $\bar{\pi}_M \in \mathcal{O}_K$를 갖는 $M = p_i p_j$를 얻는다.
  2. **레벨 소수 $N$ 구성**: $\log N_- \in [m\log b, 24m\log b] \subset [W, W^{n+7}]$임을 확인한 뒤 창 $[\log N_-, \log N_- + W]$에 정리 B를 적용하여($W = x^{\varepsilon/6} \le x^{\varepsilon/2} \le \sqrt{\log b}$이므로) $\log N \in [\log N_-, \log N_- + \sqrt{\log b}]$이고 $N \equiv 1 \pmod{q_2^2}$인 소수 $N$을 얻는다.
