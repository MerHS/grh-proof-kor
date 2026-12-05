# 제4장. 세 가지 핵심 산술 정리(A·B·C)와 주증명의 완결

> **상위 목차**: [`main_proof/`](./README.md) | **원문 대응**: [`GRH_Proof_EN.tex`](../GRH_Proof_EN.tex) Section 4 | **이전 장**: [제3장: 허용 데이터, 원분 CM 체, 비틀린 격자 높이 이론](./03_admissible_data_and_lattice_heights.md) | **선수 교재**: [`05_unitary_modular_forms_overview/`](../textbook/05_unitary_modular_forms_overview/README.md) 전체 | **다음 장**: 제5장: 정리 A의 증명 (`main_proof/` [3부 안내](./README.md))

---

## 장 개요: 거대 높이항 $d_T \mathcal{M}$ 의 완전 상쇄와 주증명 주 줄기의 정상

이 장은 [제1장](./01_introduction_and_main_results.md)에서 출발한 주증명 **주 줄기(1차 등반 코스)의 클라이맥스** 이다. 앞서 준비한 해석적 도구([제2장](./02_analytic_reduction.md))와 원분 CM 체·비틀린 격자 도구([제3장](./03_admissible_data_and_lattice_heights.md))가 이 장에서 세 개의 핵심 산술 정리(**정리 A, 정리 B, 정리 C** — 각각의 내부 증명은 3부인 제5·6·7장에서 독립적으로 완성됨)와 결합하여 마침내 일반화 리만 가설과 리만 가설을 완결짓는다.

본 장이 수행하는 결정적인 곡예는 **거대한 산의 몸통을 통째로 지워 버리고 꼭대기의 미세한 돌출부만 남기는 정밀 상쇄(Exact cancellation)** 이다. 부정부호 유니타리 군 $U(Y_0)$ 위의 좋은 형식 공간 $V_Y$(차원 $d_T = \dim_{\mathbb{C}} V_Y$)에서 보형 격자의 자연스러운 기준 로그 높이는 $\mathcal{M} \ge x^4 f a$라는 거대한 양수 값으로 치솟는다. 만약 상계와 하계의 앞계수가 $0.01\%$라도 어긋난다면, 우리가 찾고자 하는 미세한 소수 나머지항 $m \cdot \mathrm{rem}$은 거대한 오차 속에 흔적도 없이 묻혀 버릴 것이다. 그러나 본 증명의 아키텍처는 위와 아래 양쪽을 한 치의 틈도 없이 맞물린다.

1. **4.1절 (명제 4.1 & 목표 비틀린 격자)**: 유한 소수 합 $s_{\mathrm{fin}}$, 아르키메데스 제트 크기 $s_\infty$, 주 높이항 $\mathcal{M}$, 총 나머지 $\mathrm{rem}$을 정의한다. 주 높이항이 강한 양수 하계 $\mathcal{M} \ge x^4 f a \ge 0$을 만족함을 보이고, 무한 자리 군 $\Phi$의 준동형 대칭성을 이용해 총 나머지 $\mathrm{rem}$이 [제2장](./02_analytic_reduction.md)의 가중 소수 나머지들 $R_{q_0}(x)$, $R_{q_0}(x_1)$, $R_1(x_1)$의 정확한 선형결합으로 분해됨을 증명한다. 이어서 반복 하단 사슬 세타 리프트 $\Theta_\vartheta$를 통해 $V_Y$ 위에 목표 비틀린 격자를 장착한다.
2. **4.2절 (국소 이득 $\gamma_\ell$, 역이득 인자 $c_B$, 정리 A·B·C 진술)**: 비분해 소수 $\ell < x_1$에서의 국소 리프팅 이득 $\gamma_\ell$을 유리수 스칼라 $c_B = \prod \ell^{-g_\ell}$로 나누어 **$\ell$-진 가분성 여유분을 복소 노름 감소로 환전** 하는 정규화 푸앵카레 사상 $\mathcal{P}_s$를 정의하고, 세 기둥인 **정리 A**(짧은 적분 형식 생성 및 작은 지표 상계), **정리 B**(적은 평행이동에 의한 $(1 - 4/b^2)d_T$ 차원 덮개), **정리 C**(긴 적분 기저에 대한 공부피 하계)를 엄밀히 진술한다.
3. **4.3절 (정리 4.2, 정리 4.3, 그리고 최종 완결 증명)**: 정리 A와 B로 뽑아낸 $n \ge (1 - 4/b^2)d_T$개의 짧은 기저를 정리 C의 하계 부등식에 집어넣는다. 그 순간 양변의 거대 주 높이항 $d_T \mathcal{M}$이 **계수 $1:1$로 완전히 상쇄** 되어 주 부등식 $(*)$: $m \cdot \mathrm{rem} \le f a \log^5 b$가 도출된다(정리 4.2). 여기에 제2장의 다중로그 감쇠($|R_q(x_1)| \le x^{-2}$)와 립시츠 보간을 결합해 단측 상계 $R_{q_0}(y) \le y^{-1/2 + \varepsilon}$을 확립하고(정리 4.3), 단측 무영점 판정법(정리 2.3)과 거울 반사(명제 1.3)로 **정리 1.1(GRH)과 정리 1.2(RH)의 증명을 마친다.**

---

## 4.1 소수 합 분해와 목표 비틀린 격자 (Prime-Sum Decomposition and the Target Twisted Lattice)

### 다섯 핵심 높이·나머지 양의 정의

고정 매개변수 $P = (q_0, d)$와 [제3장 3.1절](./03_admissible_data_and_lattice_heights.md)의 허용 데이터 튜플이 주어졌다고 하자. 유한 소수 합(Finite prime sum) $s_{\mathrm{fin}}(y, \sigma)$ ($y \in \mathbb{R}, \sigma \in \Phi$), 제트 크기(Jet size) $s_\infty(j)$ ($j \in \mathbb{N}$), **주 높이항(Main height term)** $\mathcal{M}$, 기댓값 주항(Expected main term) $s_{\mathrm{main}}$, 그리고 **총 나머지(Total remainder)** $\mathrm{rem}$을 다음과 같이 정의한다(여기서 $\Lambda_K(\nu) = \Lambda(\nu)(1 - \chi_K(\nu))$이고 $c_1 = \mathrm{Re}\,G_1(1)$은 [제2장 2.1절](./02_analytic_reduction.md)에서 정의한 상수이다).

$$
s_{\mathrm{fin}}(y, \sigma) := \sum_{\nu=1}^{a} \Lambda_K(\nu)\left(\frac{y}{\nu} - \kappa(-\nu\sigma)\right)_+, \qquad s_\infty(j) := \log(j!) + j\log\left(\frac{M}{\Omega}\right)
$$

$$
\mathcal{M} := m k \sum_{\sigma \in \Phi} \Big(s_\infty\big(\kappa(\sigma)\big) - s_{\mathrm{fin}}\big(\kappa(\sigma), \sigma\big)\Big), \qquad s_{\mathrm{main}} := a\left(\log a - \frac{1}{f}\sum_{\tau \in \Phi}\log\kappa(\tau) + c_1\right)
$$

$$
\mathrm{rem} := \sum_{\tau \in \Phi_a}\big(s_{\mathrm{fin}}(a, \tau) - s_{\mathrm{main}}\big)
$$

> **동기 및 산술적 의미**: 제5장의 CM 타원곡선 세타 함수 미분 평가에서 $j$계 테일러 계수의 아르키메데스 크기는 코시 미분 공식의 $j!$과 주레벨·주기 비율 $(M/\Omega)^j$의 곱으로 나타나며, 그 로그가 바로 $s_\infty(j)$이다. 반면 비분해 소수 거듭제곱 $\nu = l^e$에서는 프로베니우스 합동 덕분에 미분 계수가 $l$의 높은 거듭제곱으로 나누어떨어지는데, 그 가분성 로그 총합이 바로 $s_{\mathrm{fin}}(y, \sigma)$이다. 따라서 아르키메데스 크기에서 유한 소수 가분성을 뺀 순수 높이 $s_\infty(\kappa(\sigma)) - s_{\mathrm{fin}}(\kappa(\sigma), \sigma)$를 $m$단계 사슬과 원천 계수 $k$, 모든 자리 $\sigma \in \Phi$에 대해 합산한 $\mathcal{M}$이 목표 보형 공간의 차원당 기준 높이가 되며, 원천 가중치 $y = a$에서 기댓값 $s_{\mathrm{main}}$을 뺀 편차가 바로 총 나머지 $\mathrm{rem}$이 된다.

---

### 명제 4.1 (소수 합 상계와 총 나머지 분해, Prime-Sum Bounds and Total Remainder Decomposition)

1. 모든 $0 \le y \le a$와 모든 $\sigma \in \Phi$에 대하여 $0 \le s_{\mathrm{fin}}(y, \sigma) \le y\log b$이며, 모든 정수 $0 \le j \le a$에 대하여 $20j\log b \le s_\infty(j) \le 25j\log b$이다. 그 귀결로서 주 높이항 $\mathcal{M}$은 다음의 강한 양수성 하계를 만족한다.
   $$
   \mathcal{M} \ge x^4 f a \ge 0
   $$
2. 총 나머지 $\mathrm{rem}$은 [제2장](./02_analytic_reduction.md)에서 정의한 가중 소수 거듭제곱 나머지들의 선형결합으로 정확히 분해된다:
   $$
   \mathrm{rem} = a\Big(|\Phi_b|\big(R_{q_0}(x) - R_{q_0}(x_1)\big) + |\Phi_a| R_1(x_1)\Big)
   $$

---

### 명제 4.1의 증명 및 단계별 해설

#### (1) $s_{\mathrm{fin}}$, $s_\infty$ 의 범위와 $\mathcal{M}$ 의 강한 양수성 증명

1. **$s_{\mathrm{fin}}(y, \sigma)$ 상계**: $\nu > x_1$인 항들을 먼저 보자. 모든 자리에서 가중치 최솟값은 $\kappa(-\nu\sigma) \ge \frac{a}{x_1}$인 반면, $0 \le y \le a$이고 $\nu > x_1$이므로 $\frac{y}{\nu} < \frac{a}{x_1} \le \kappa(-\nu\sigma)$이다. 따라서 $\nu > x_1$인 모든 항에서 양의 부분 $\left(\frac{y}{\nu} - \kappa(-\nu\sigma)\right)_+ = 0$으로 소멸한다.
   남은 $1 \le \nu \le \lfloor x_1 \rfloor$ 구간에서는 $0 \le \Lambda_K(\nu) \le 2\Lambda(\nu)$, [제2장 2.1절](./02_analytic_reduction.md)의 메르텐스 상계 $\sum_{\nu=1}^{\lfloor x_1 \rfloor}\frac{\Lambda(\nu)}{\nu} \le 2\log x_1$, 그리고 척도 부등식 $(\log x_1)^6 \le \log b$(충분히 큰 척도에서 $4\log x_1 \le \log b$)를 결합하여
   $$
   0 \le s_{\mathrm{fin}}(y, \sigma) \le \sum_{\nu=1}^{\lfloor x_1 \rfloor} 2\Lambda(\nu)\frac{y}{\nu} \le 4y\log x_1 \le y\log b
   $$
   를 얻는다.
2. **$s_\infty(j)$ 범위**: $x \le b$이므로 $a = xb \le b^2$이고, $0 \le j \le a$일 때 $0 \le \log(j!) \le j\log a \le 2j\log b$이다. 한편 주레벨 조건 $M \in [b^{20}, b^{22}]$과 주기 범위 $\Omega \in [x^{-13}, 1]$(여기서 $0 \le \log(1/\Omega) \le 13\log x \le \log b$)을 합치면 $\log(M/\Omega) = \log M + \log(1/\Omega) \in [20\log b, 23\log b]$이다. 두 범위를 더하면 $20j\log b \le s_\infty(j) \le 25j\log b$이다.
3. **$\mathcal{M}$ 하계**: $j = \kappa(\sigma) \le b \le a$를 대입해 두 부등식을 빼면 모든 $\sigma \in \Phi$에서
   $$
   s_\infty\big(\kappa(\sigma)\big) - s_{\mathrm{fin}}\big(\kappa(\sigma), \sigma\big) \ge 20\kappa(\sigma)\log b - \kappa(\sigma)\log b = 19\kappa(\sigma)\log b \ge \kappa(\sigma)\log b \ge 0
   $$
   이다. 모든 항이 음이 아니므로 큰 가중치 $\kappa(\sigma) = b$를 갖는 부분집합 $\sigma \in \Phi_b$만 남겨도 부등호가 유지된다. 여기에 허용 데이터의 밀도 하계 $|\Phi_b|\log b \ge T(s) = |\Phi_a|$와 계수 부등식 $m \ge \sqrt{x}$, $k \ge \frac{r}{2} \ge \frac{1}{2}x^5$, $f = \varphi(q_0)|\Phi_a|$ ($\varphi(q_0) \le C_0(P) \ll \sqrt{x}$이므로 $mk b|\Phi_a| = \frac{mk}{\varphi(q_0)x} f(xb) \ge x^4 f a$)를 차례로 대입하면
   $$
   \mathcal{M} \ge m k \sum_{\sigma \in \Phi_b} b\log b = m k b\big(|\Phi_b|\log b\big) \ge m k b|\Phi_a| \ge x^4 f a \ge 0
   $$
   을 얻는다.

#### (2) 무한 자리 군 필터링과 총 나머지 $\mathrm{rem}$ 분해 증명

1. **합동 조건 $\nu \equiv 1 \pmod{q_0}$ 의 정확한 추출**:
   자연수 $\nu \in \{1, \dots, a\}$를 고정하고, 집합 $\{\tau \in \Phi_a : (-\nu)\tau \in \Phi_b\}$의 원소 개수를 세어 보자.
   - 만약 $\gcd(\nu, q_0) > 1$이면($q_0$와 $q_1$은 소인수 집합이 같으므로 $\gcd(-\nu, q_1) > 1$), [제3장 3.1절(2)](./03_admissible_data_and_lattice_heights.md)의 규약에 의해 $u(-\nu) = 1 \in \Phi$이다. 그러면 $\tau \in \Phi_a$일 때 $\pi_{q_0}((-\nu)\tau) = \pi_{q_0}(\tau) = +1$인 반면 $\Phi_b$의 모든 원소는 법 $q_0$로 $-1$에 사영되므로($8 \mid q_0 \implies +1 \not\equiv -1 \pmod{q_0}$) 교집합은 공집합(개수 $0$)이다.
   - 만약 $\gcd(\nu, q_0) = 1$이면 축소 준동형사상 성질에 의해 $\tau \in \Phi_a$ ($\pi_{q_0}(\tau) = 1$)에 대하여 $\pi_{q_0}\big(u(-\nu)\tau\big) = \pi_{q_0}\big(u(-\nu)\big) = -\nu \bmod q_0$이다. 따라서 $u(-\nu)\tau \in \Phi_b$가 성립하려면 반드시 $-\nu \equiv -1 \pmod{q_0}$, 즉 **$\nu \equiv 1 \pmod{q_0}$** 이어야 한다. 역으로 $\nu \equiv 1 \pmod{q_0}$이면 $\pi_{q_0}(u(-\nu)) = -1$이고, 임의의 $\sigma \in \Phi_b$마다 $\tau := u(-\nu)^{-1}\sigma \in \Phi$를 잡으면 $\pi_{q_0}(\tau) = (-1)^{-1}(-1) = +1 \implies \tau \in \Phi_a$가 되어 왼쪽 곱셈 사상 $\tau \mapsto u(-\nu)\tau$가 $\{\tau \in \Phi_a : (-\nu)\tau \in \Phi_b\}$와 $\Phi_b$ 사이의 전단사 사상을 이룬다([`00_bridge/03`단원 1.3절](../textbook/00_bridge/03_sets_groups_rings_fields.md)).
   결론적으로 모든 $1 \le \nu \le a$에 대하여 다음 등식이 정확히 성립한다:
   $$
   \big|\{\tau \in \Phi_a : (-\nu)\tau \in \Phi_b\}\big| = |\Phi_b|\,\mathbf{1}_{\nu \equiv 1 \pmod{q_0}}
   $$
2. **합산 순서 교환 및 제2.1절 항등식 대입**:
   $\kappa$의 정의($\Phi_b$ 위에서 $\frac{a}{x}$, 바깥에서 $\frac{a}{x_1}$)에 의해 모든 $\nu, \tau$에서 조각별 항등식
   $$
   \left(\frac{a}{\nu} - \kappa(-\nu\tau)\right)_+ = \left(\frac{a}{\nu} - \frac{a}{x_1}\right)_+ + \mathbf{1}_{(-\nu)\tau \in \Phi_b}\left[\left(\frac{a}{\nu} - \frac{a}{x}\right)_+ - \left(\frac{a}{\nu} - \frac{a}{x_1}\right)_+\right]
   $$
   이 성립한다. 양변에 $\Lambda_K(\nu)$를 곱하고 $\tau \in \Phi_a$와 $1 \le \nu \le a$에 대해 합산 순서를 뒤집어 더하자. 위 1단계에서 구한 개수 공식과 $\Lambda_K(\nu)\mathbf{1}_{\nu \equiv 1 \pmod{q_0}} = \lambda_{d, q_0}(\nu)$, $\Lambda_K(\nu) = \lambda_{d, 1}(\nu)$를 대입하면
   $$
   \sum_{\tau \in \Phi_a} s_{\mathrm{fin}}(a, \tau) = |\Phi_a|\sum_{\nu=1}^{a}\lambda_{d,1}(\nu)\left(\frac{a}{\nu} - \frac{a}{x_1}\right)_+ + |\Phi_b|\sum_{\nu=1}^{a}\lambda_{d,q_0}(\nu)\left[\left(\frac{a}{\nu} - \frac{a}{x}\right)_+ - \left(\frac{a}{\nu} - \frac{a}{x_1}\right)_+\right]
   $$
   이다. 여기에 [제2장 2.1절](./02_analytic_reduction.md)의 양의 부분 동치 표현(양변에 $a$를 곱한 식)
   $$
   \sum_{\nu=1}^{a} \lambda_{d,q}(\nu)\left(\frac{a}{\nu} - \frac{a}{z}\right)_+ = a\left(R_q(z) + \frac{\log z}{\varphi(q)} + c_q\right)
   $$
   을 $(q, z) = (1, x_1), (q_0, x), (q_0, x_1)$ 세 쌍에 각각 대입하면(대괄호 안에서 상수 $c_{q_0} - c_{q_0} = 0$이 깨끗이 소거됨에 주목하라):
   $$
   \begin{aligned}
   \sum_{\tau \in \Phi_a} s_{\mathrm{fin}}(a, \tau)
   &= a\Big(|\Phi_b|\big(R_{q_0}(x) - R_{q_0}(x_1)\big) + |\Phi_a| R_1(x_1)\Big) \\
   &\qquad + a\left(|\Phi_a|(\log x_1 + c_1) + |\Phi_b|\frac{\log x - \log x_1}{\varphi(q_0)}\right)
   \end{aligned}
   $$
   을 얻는다.
3. **기댓값 주항 $|\Phi_a| s_{\mathrm{main}}$ 과의 일치 확인**:
   한편 모든 $\tau \in \Phi$에서 $\log\kappa(\tau) = \log a - \log x_1 - \mathbf{1}_{\tau \in \Phi_b}(\log x - \log x_1)$이므로 이를 $\tau \in \Phi$ ($|\Phi| = f$)에 대해 모두 더하면 $\frac{1}{f}\sum_{\tau \in \Phi}\log\kappa(\tau) = \log a - \log x_1 - \frac{|\Phi_b|}{f}(\log x - \log x_1)$이다. 이를 $s_{\mathrm{main}}$의 정의식에 넣고 $f = |\Phi_a|\varphi(q_0)$를 써서 양변에 $|\Phi_a|$를 곱하면
   $$
   |\Phi_a| s_{\mathrm{main}} = a\left(|\Phi_a|(\log x_1 + c_1) + |\Phi_b|\frac{\log x - \log x_1}{\varphi(q_0)}\right)
   $$
   가 되어 2단계 식의 둘째 줄 주항과 정확히 일치한다. 두 식을 빼면 명제 4.1(2)의 분해 공식이 완성된다. $\square$

---

### 목표 공간 $V_Y$ 위의 목표 비틀린 격자(Target Twisted Lattice) 장착

이제 [제3장 3.3절](./03_admissible_data_and_lattice_heights.md)에서 구축한 추상 비틀린 격자 틀을 실제 보형 형식 공간 $V = V_Y$ ($d_T = \dim_{\mathbb{C}} V_Y$) 위에 구체화한다([`05_unitary_modular_forms_overview/03`단원](../textbook/05_unitary_modular_forms_overview/03_theta_lifts_and_master_cancellation.md)):

- **비틀림 집합과 허용성**: 비틀림 첨자 집합 $T$를 $m$-중 반원분 비틀림 $\vartheta$들의 모임으로 두고, 소수 $\ell$에서 $\vartheta$가 허용될 필요충분조건을 $\gcd(\ell, \mathrm{Nm}(\vartheta)) = 1$로 정의한다.
- **반복 세타 리프트와 적분 내적 공리 충족**: 각 $\vartheta \in T$에 대한 선형사상은 하단 사슬 $U(Y_0) \to U(Y_1) \to \dots \to U(Y_m)$을 따라가는 반복 하단 리프트 사상 $\Theta_\vartheta$로 주어진다. 제7.1절에서 증명되듯 $\Theta_\vartheta$는 $V_Y$를 완전 정부호 종착 군 $U(Y_m)$ 위의 대응 레벨 대수적 보형 형식 공간 안으로 **단사(Injective)** 매장한다. 또한 선택된 주레벨 $M = p_0 p_1$ 부분군이 $U(Y_m)$의 모든 이중 잉여류 안정자군을 자명군으로 강제하므로([`appendix/03` 그로스 대수적 보형 형식 문서](../appendix/03_automorphic_and_theta_theorems/gross_algebraic_modular_forms.md) 정리 B), 분모 없는 내적 적분 공리 $\|\langle \varphi, \varphi' \rangle_{\mathbb{C}}\|_\iota \le 1$이 자동으로 만족된다.
- **유리수 그람 행렬과 비틀린 부피**: 자명한 비틀림 $\Theta_1$의 목표 공간에는 이중 잉여류 대표원 위의 바일 값 좌표계(Weyl-value coordinates)에서 양정부호 유리수 그람 행렬이 부여되어 $\|\Theta_1 y\|_\sigma^2$이 켤레 노름 제곱이 되며, 비틀린 격자 부피는 $Z(\vartheta) = \det(\Theta_\vartheta^* \Theta_\vartheta) > 0$이다.

---

## 4.2 세 가지 핵심 산술 정리 (The Three Core Arithmetic Theorems)

### 오차 척도, 국소 리프팅 이득 $\gamma_l$, 역이득 인자 $c_B$, 그리고 정규화 푸앵카레 사상 $\mathcal{P}_s$

국소 가분성 오차 단위 $\mathcal{E}$와 로그 오차 척도 $\mathcal{L}, I_0$를 다음과 같이 정의한다.

$$
\mathcal{E} := f a \log^3 b, \qquad \mathcal{L} := f a \log^4 b, \qquad I_0 := 10\log(1 + 2b^2)\,\mathcal{E}
$$

각 소수 $l$에 대하여 **국소 $l$-진 리프팅 이득(Local $l$-adic lifting gain)** $\gamma_l \ge 0$을 다음과 같이 정의한다(소수가 아닌 자연수에 대해서는 $\gamma_l = 0$으로 둔다).

$$
\gamma_l := \frac{m}{2\log l}\left(\sum_{\tau \in \Phi_a}\sum_{e \ge 1}\Lambda_K(l^e)\left(\frac{a}{l^e} - \kappa(-l^e\tau)\right)_+ + k\sum_{\sigma \in \Phi}\sum_{e \ge 1}\Lambda_K(l^e)\left(\frac{\kappa(\sigma)}{l^e} - \kappa(-l^e\sigma)\right)_+\right)
$$

이 식에서 두 가지 결정적인 소멸 성질을 즉시 확인할 수 있다:
1. **완전분해 소수 소멸**: $\chi_K(l) = 1$이면 모든 $e \ge 1$에서 $\Lambda_K(l^e) = \Lambda(l^e)(1 - 1^e) = 0$이므로 $\gamma_l = 0$이다.
2. **$x_1$ 이상인 큰 소수(및 레벨 소수 $N$) 소멸**: $l \ge x_1$이면 모든 $e \ge 1$에서 $\frac{a}{l^e} \le \frac{a}{x_1} \le \kappa(\cdot)$이고 $\frac{\kappa(\sigma)}{l^e} \le \frac{b}{x_1} < \frac{a}{x_1} \le \kappa(\cdot)$이므로 모든 양의 부분 $(\cdot)_+$가 $0$이 되어 $\gamma_l = 0$이다. 특히 3.1절의 척도 부등식은 무조건 $N \ge b^{101} > x_1$을 보장하므로 **레벨 소수에서 반드시 $\gamma_N = 0$이다.**

이제 $\mathcal{S}_{\mathrm{ns}}$를 $\lceil x_1 \rceil$보다 엄격히 작으면서 $K$에서 완전분해되지 않는($\chi_K(\ell) \neq 1$) 모든 소수들의 유한집합이라 하자. 제5장(정리 5.5)에서 증명되듯, 국소 가분성 오차 함수 $\mathrm{err}(\ell) \ge 0$로서 $\ell \neq N$이고 ($\chi_K(\ell) = 1$ 또는 $\ell \ge x_1$)일 때마다 $\mathrm{err}(\ell) = 0$이며 모든 유한 소수 집합 $U$에 대해 $\sum_{\ell \in U} \mathrm{err}(\ell)\log \ell \le \mathcal{E}$를 만족하는 것이 존재한다. 이를 바탕으로 정수 지수 $g_\ell := \lfloor \gamma_\ell - \mathrm{err}(\ell) \rfloor$와 양의 유리수 **역이득 인자(Inverse gain factor)** 를 정의한다:

$$
c_B := \prod_{\ell \in \mathcal{S}_{\mathrm{ns}} \cup \{N\}} \ell^{-g_\ell} \in \mathbb{Q}_{>0}
$$

나아가 대칭쌍 시소 항등식에 의해 결정되는 비영 스칼라 $c_{\mathrm{ss}} \in \mathbb{C}^\times$와 $U(X_0)$에서 $U(Y_0)$로 가는 푸앵카레 급수 연산자 $\mathcal{P}$를 취하고, 상단 사슬 $X_0 \to \dots \to X_m$을 따라 올린 뒤 $Y_m \subset X_m$으로 제한한 상단 복합 리프트를 $\widetilde{\Theta}_{\vartheta, \Psi}$라 하자(제5장 정리 5.3에서 시소 항등식 $\Theta_\vartheta(\mathcal{P}(c_{\mathrm{ss}}^{-1}\varphi)) = \widetilde{\Theta}_{\vartheta, \Psi}(\varphi)$가 확립됨). 유한군 $\mathfrak{G}$의 각 원소 $s \in \mathfrak{G}$에 대하여 **사영 푸앵카레 사상(Projected Poincaré map)** $\mathcal{P}_s^{(0)}$와 **정규화 푸앵카레 사상(Normalized Poincaré map)** $\mathcal{P}_s$를 다음과 같이 정의한다:

$$
\mathcal{P}_s^{(0)}(\varphi) := |\mathfrak{G}|\,e_0\, s\big(\mathcal{P}(c_{\mathrm{ss}}^{-1}\varphi)\big), \qquad \mathcal{P}_s(\varphi) := c_B\,\mathcal{P}_s^{(0)}(\varphi) \qquad (\varphi \in V_X^{\mathrm{ram}})
$$

여기서 $e_0 \in \mathbb{C}[\mathfrak{G}]$는 좋은 형식 중심 멱등원이고, $V_X^{\mathrm{int}} \subset V_X^{\mathrm{ram}}$은 모든 소수 $\ell$ 위의 매장 $\iota \mid \ell$에서 적분적인 분기 원천 형식들의 모임이다.

![평행 에르미트 사슬 시소 다리와 역이득 인자 c_B의 가분성-복소노름 환전](../img/main_proof/04_hermitian_chains_and_seesaw_bridge.png)

> **그림 4.1**: (a) 부정부호 목표 사슬 $Y_0 \to \dots \to Y_m$ 위의 리프트 $\Theta_\vartheta$와 상단 완전 정부호 사슬 $X_0 \to \dots \to X_m$ 위의 리프트 $\widetilde{\Theta}_{\vartheta,\Psi}$를 양 끝에서 푸앵카레 사상 $\mathcal{P}$와 여차원 $1$ 제한으로 묶는 반복 시소 항등식. (b) 왜 유리수 $c_B = \prod \ell^{-g_\ell}$을 곱하면 상계에 $\mathcal{M} - m\cdot\mathrm{rem}$이 나타나는가? 모든 소수 $l$에 대해 $2\gamma_l\log l$을 더하면 정확히 $m\sum_{\tau \in \Phi_a} s_{\mathrm{fin}}(a, \tau) + mk\sum_{\sigma \in \Phi} s_{\mathrm{fin}}(\kappa(\sigma), \sigma)$가 된다. 따라서 정규화 전 벡터의 복소 아르키메데스 로그 노름 제곱(제트 합 $m|\Phi_a|s_{\mathrm{main}} + mk\sum_\sigma s_\infty(\kappa(\sigma))$)에 $c_B^2 \approx \exp(-2\sum \gamma_l\log l)$을 곱하면, $\ell$-진 가분성 여유분이 소진되어 적분성 경계 근처($\le 2\mathcal{E}$)로 올라오는 대가로 복소 로그 노름 제곱이 정확히 **$\mathcal{M} - m\cdot\mathrm{rem} + O(\mathcal{L})$** 로 줄어든다.

---

### 정리 A, 정리 B, 정리 C 의 진술

주증명은 아래의 세 핵심 산술 정리로 환원되며, 각각의 완전한 증명은 3부인 제5장, 제6장, 제7장에서 독립적으로 제시된다.

---

### 정리 A (짧고 적분적인 분기 형식들에 의한 생성 및 작은 표준 지표 상계 — 제5장에서 증명)

1. **짧은 형식들에 의한 생성 (Spanning by Short Forms)**: 분기 원천 공간 $V_X^{\mathrm{ram}}$ 안에서, 모든 자리에서 동시에 적분적이면서 정규화된 켤레 짧은 상계(Normalized conjugate short bound)를 만족하는 형식들의 복소 선형생성(Span)은 $V_X^{\mathrm{ram}}$ 전체와 일치한다:
   $$
   \mathrm{span}_{\mathbb{C}}\Big\{\varphi \in V_X^{\mathrm{int}} \;\Big|\; \forall s \in \mathfrak{G},\; \forall \sigma \in \mathrm{Aut}(\mathbb{C}),\; \big\|\Theta_1(\mathcal{P}_s\varphi)\big\|_\sigma^2 \le \exp\big(\mathcal{M} - m\cdot\mathrm{rem} + \mathcal{L}\big)\Big\} = V_X^{\mathrm{ram}}
   $$
2. **작은 표준 지표 상계 (Small Canonical Index Bound)**: $S \subset \mathfrak{G}$를 유한 부분집합이라 하자. 목표 형식들의 튜플 $y = (y_1, \dots, y_n) \in V_Y^n$이 모든 $i \in \{1, \dots, n\}$마다 어떤 $s \in S$에 대해 $y_i \in \mathcal{P}_s(V_X^{\mathrm{int}})$를 만족하면, 목표 비틀린 격자 안에서 $y$의 로그 지표는 다음 상계를 만족한다:
   $$
   \mathrm{ind}(y) \le |S| \cdot \dim_{\mathbb{C}}(V_X^{\mathrm{ram}}) \cdot 2\mathcal{E}
   $$

---

### 정리 B (적은 수의 $\mathfrak{G}$-평행이동에 의한 충분한 차원 덮개 — 제6장에서 증명)

좋은 형식들의 목표 공간은 영공간이 아니며, 즉 $d_T = \dim_{\mathbb{C}} V_Y > 0$이고, 다음 두 부등식을 동시에 만족하는 평행이동들의 유한 부분집합 $S \subset \mathfrak{G}$가 존재한다:

$$
|S| \cdot \dim_{\mathbb{C}}(V_X^{\mathrm{ram}}) \le 5\,d_T\log(1 + 2b^2), \qquad \dim_{\mathbb{C}}\left(\bigvee_{s \in S}\mathrm{range}(\mathcal{P}_s)\right) \ge \left(1 - \frac{4}{b^2}\right)d_T
$$

---

### 정리 C (적분 형식들의 긴 기저에 대한 하계 — 제7장에서 증명)

$y = (y_1, \dots, y_n) \in V_Y^n$이 선형독립이고 기저 개수 조건 $n \ge \left(1 - \frac{4}{b^2}\right)d_T$를 만족한다고 하자. 만약 $y$가 목표 비틀린 격자 안에서 공부피 상계 $\mathrm{cov}(y) \le c$와 지표 상계 $\mathrm{ind}(y) \le \delta$를 만족한다면, 다음 부등식이 성립한다:

$$
d_T\big(\mathcal{M} - 3\mathcal{L}\big) \le c + 2\delta
$$

---

### 세 핵심 정리의 입출력 맞물림 요약

| 정리 | 담당 장 | 핵심 산술·해석 엔진 | 제4.3절에 넘겨주는 출력 |
| :--- | :---: | :--- | :--- |
| **정리 A** | 제5장 | CM 형식군 테일러 가분성 · 반복 시소 항등식 · 스테파노프/슈어 헤케 초등인자 | 짧은 적분 원천 기저($\|\Theta_1(\mathcal{P}_s\varphi)\|_\sigma^2 \le e^{\mathcal{M} - m\cdot\mathrm{rem} + \mathcal{L}}$) 및 지표 단가 $2\mathcal{E}$ |
| **정리 B** | 제6장 | 단순 아서-셀베르그 대각합 공식 · 이산 계열 베셀 주기 · 클루스터만 큰 체 · 탐욕 덮개 | $d_T > 0$, 적은 평행이동 수 $|S|\dim V_X^{\mathrm{ram}} \le 5d_T\log(1+2b^2)$, 높은 차원 덮개 $n \ge (1 - 4/b^2)d_T$ |
| **정리 C** | 제7장 | 지겔-바일/랄리스 사슬 행렬식 · 가짜 리프트 직교 소거 · 갈루아/셀머/브뢰유-키신 합동 + 정리 3.4 | 임의의 긴 적분 기저($n \ge (1 - 4/b^2)d_T$)가 넘어야 할 절대 장벽 $d_T(\mathcal{M} - 3\mathcal{L}) \le c + 2\delta$ |

---

## 4.3 주 부등식 $(*)$ 과 단측 나머지 상계의 완결 (The Master Inequality $(*)$ and Closure of the One-Sided Remainder Bound)

이제 세 기둥을 조립하여 주 부등식 $(*)$을 도출하고, [제2장](./02_analytic_reduction.md)과 [제1장](./01_introduction_and_main_results.md)의 환원 사슬을 닫아 증명을 최종 완결한다(그림 4.2 참조).

---

### 정리 4.2 (주 부등식 $(*)$, Master Inequality $(*)$)

$P = (q_0, d)$에 결부된 임의의 허용 데이터에 대하여 다음 부등식이 성립한다:

$$
m \cdot \mathrm{rem} \le f a \log^5 b \qquad (*)
$$

---

### 정리 4.2의 증명 및 단계별 해설

일곱 단계의 명징한 선형대수·산술 추론으로 완결된다.

1. **평행이동 부분집합 $S$ 선택 (정리 B 호출)**: 정리 B에 의해 $d_T > 0$이고, $|S|\cdot\dim_{\mathbb{C}}(V_X^{\mathrm{ram}}) \le 5 d_T\log(1 + 2b^2)$와 $\dim_{\mathbb{C}}\big(\bigvee_{s \in S}\mathrm{range}(\mathcal{P}_s)\big) \ge \left(1 - \frac{4}{b^2}\right)d_T$를 동시에 만족하는 유한 부분집합 $S \subset \mathfrak{G}$가 존재한다.
2. **짧은 적분 생성 집합 정의 (정리 A(1) 호출)**:
   $$
   \mathrm{short} := \Big\{\varphi \in V_X^{\mathrm{int}} \;\Big|\; \forall s \in \mathfrak{G},\; \forall \sigma \in \mathrm{Aut}(\mathbb{C}),\; \big\|\Theta_1(\mathcal{P}_s\varphi)\big\|_\sigma^2 \le \exp(\mathcal{M} - m\cdot\mathrm{rem} + \mathcal{L})\Big\}
   $$
   로 놓으면, 정리 A(1)에 의해 $\mathrm{span}_{\mathbb{C}}(\mathrm{short}) = V_X^{\mathrm{ram}}$이다.
3. **긴 선형독립 목표 기저 $y = (y_1, \dots, y_n)$ 추출**: 상들의 합집합 $\bigcup_{s \in S} \mathcal{P}_s(\mathrm{short}) \subset V_Y$를 생각하자. 선형사상 $\mathcal{P}_s$는 선형생성을 보존하므로($\mathrm{span}\,\mathcal{P}_s(\mathrm{short}) = \mathcal{P}_s(\mathrm{span}\,\mathrm{short}) = \mathrm{range}(\mathcal{P}_s)$), 이 합집합이 생성하는 부분공간은 정확히 합공간 $\bigvee_{s \in S}\mathrm{range}(\mathcal{P}_s)$와 같다. 따라서 생성 집합에서 기저를 추출하는 기본 선형대수 정리([`00_bridge/04`단원 정리 4.1](../textbook/00_bridge/04_linear_algebra_and_hermitian_spaces.md))에 의해, 이 합집합의 원소들만으로 이루어진 기저 $y = (y_1, \dots, y_n)$을 뽑을 수 있다. 그러면 $y_1, \dots, y_n$은 선형독립이고, 각 $y_i$는 어떤 $s \in S$에 대해 $y_i \in \mathcal{P}_s(\mathrm{short})$이며, 차원 범위
   $$
   \left(1 - \frac{4}{b^2}\right)d_T \le n \le d_T
   $$
   를 만족한다.
4. **아다마르 공부피 상계 $c$ 계산**: 각 $y_i = \mathcal{P}_s(\varphi)$ ($\varphi \in \mathrm{short}$)는 모든 $\sigma \in \mathrm{Aut}(\mathbb{C})$에서 $\|\Theta_1 y_i\|_\sigma^2 \le \exp(\mathcal{M} - m\cdot\mathrm{rem} + \mathcal{L})$을 만족한다. 따라서 [제3장 명제 3.3(2)](./03_admissible_data_and_lattice_heights.md)(아다마르 공부피 상계)에 의해
   $$
   \mathrm{cov}(y) \le c := n\big(\mathcal{M} - m\cdot\mathrm{rem} + \mathcal{L}\big)
   $$
   이다.
5. **로그 지표 상계 $\delta$ 계산**: $\mathrm{short} \subset V_X^{\mathrm{int}}$이므로 정리 A(2)와 1단계의 정리 B 평행이동 개수 상계를 결합하면
   $$
   \mathrm{ind}(y) \le |S| \cdot \dim_{\mathbb{C}}(V_X^{\mathrm{ram}}) \cdot 2\mathcal{E} \le 5 d_T\log(1 + 2b^2) \cdot 2\mathcal{E} = d_T I_0 =: \delta
   $$
   를 얻는다.
6. **정리 C 대입과 거대 주 높이항 $d_T \mathcal{M}$ 의 완전 상쇄**: 이제 $(y, c, \delta)$에 정리 C를 적용한다. 이때 명제 4.1(1)에서 미리 확보해 둔 양수성 $\mathcal{M} \ge 0$(따라서 $\mathcal{M} + \mathcal{L} \ge 0$)과 $n \le d_T$ 덕분에 **$n(\mathcal{M} + \mathcal{L}) \le d_T(\mathcal{M} + \mathcal{L})$** 로 계수를 $d_T$로 늘릴 수 있다:
   $$
   \begin{aligned}
   d_T\big(\mathcal{M} - 3\mathcal{L}\big)
   &\le n(\mathcal{M} + \mathcal{L}) - n(m \cdot \mathrm{rem}) + 2 d_T I_0 \\
   &\le d_T(\mathcal{M} + \mathcal{L}) - n(m \cdot \mathrm{rem}) + 2 d_T I_0
   \end{aligned}
   $$
   양변에 똑같이 놓여 있는 거대 주 높이항 **$d_T \mathcal{M}$이 양변에서 항등적으로 완전히 상쇄(Cancels identically)되며**, 남은 항들을 이항해 정리하면 다음 부등식을 얻는다:
   $$
   n(m \cdot \mathrm{rem}) \le d_T(4\mathcal{L} + 2 I_0)
   $$
7. **$n > 0$ 약분 및 오차 흡수**: 척도 부등식으로부터 $\frac{4}{b^2} \le \frac{1}{2}$이므로 $1 - \frac{4}{b^2} \ge \frac{1}{2}$, 즉 $d_T \le 2\left(1 - \frac{4}{b^2}\right)d_T \le 2n$이다(특히 $d_T > 0$이므로 $n > 0$). 또한 $b$가 충분히 크므로 $\log(1 + 2b^2) \le 3\log b$이고 $\log b \ge 128$이어서
   $$
   2(4\mathcal{L} + 2 I_0) = 8 f a \log^4 b + 40\log(1 + 2b^2) f a \log^3 b \le 128 f a \log^4 b \le f a \log^5 b
   $$
   이다. 따라서 $d_T \le 2n$을 대입하면
   $$
   n(m \cdot \mathrm{rem}) \le d_T(4\mathcal{L} + 2 I_0) \le 2n(4\mathcal{L} + 2 I_0) \le n(f a \log^5 b)
   $$
   가 되며, 양변을 $n > 0$으로 나누면 $m \cdot \mathrm{rem} \le f a \log^5 b$가 증명된다. $\square$

![거대 주 높이항 d_T M 상쇄와 일반화 리만 가설 최종 완결 파이프라인](../img/main_proof/04_master_cancellation_and_closure.png)

> **그림 4.2**: (a) 정리 4.2의 핵심 상쇄 메커니즘. 정리 C의 하계 기둥과 정리 A·B의 상계 기둥에서 몸통 $d_T \mathcal{M}$이 $1:1$로 사라지고 꼭대기 오차 비교만으로 주 부등식 $(*)$이 도출된다. (b) 명제 4.1(2)의 분해식에서 출발하여 초지수 척도 $x_1$의 잔여 오차 소거(정리 2.5), 연속 변수 보간(명제 2.4(1)), 단측 무영점 판정법(정리 2.3), 함수방정식 반사(명제 1.3)를 거쳐 GRH와 RH에 도달하는 4단계 완결 경로.

---

### 정리 4.3 (단측 소수 나머지 상계, One-Sided Prime Remainder Bound)

양의 정수 $q_0 \ge 1$이 $18480 \mid q_0$를 만족하고, $d \equiv \frac{q_0}{2} - 1 \pmod{q_0}$가 소수이며, $\varepsilon > 0$이 임의의 양수라 하자. 그러면 충분히 큰 모든 실수 $y$에 대하여 다음 단측 상계가 성립한다:

$$
R_{q_0}(y) \le y^{-1/2 + \varepsilon}
$$

---

### 정리 4.3의 증명

가정으로부터 $2(d + 1) \equiv q_0 \equiv 0 \pmod{q_0}$이고 $d + 1 \equiv \frac{q_0}{2} \not\equiv 0 \pmod{q_0}$이므로 $P = (q_0, d)$는 [제3장 3.1절](./03_admissible_data_and_lattice_heights.md)의 모든 고정 매개변수 가정을 만족한다.

1. **보조 지수 $\delta$ 설정 및 허용 데이터 호출**:
   $\delta := \min\left(\frac{1}{200}, \frac{\varepsilon}{7}\right) \in \left(0, \frac{1}{100}\right)$로 놓으면 $7\delta \le \varepsilon$이다. 충분히 큰 양의 정수 $x$에 대하여 매개변수 $\delta$로 **[제3장 정리 3.1](./03_admissible_data_and_lattice_heights.md)(허용 데이터의 존재성)** 을 호출하면, 다음 세 부등식을 만족하는 허용 데이터를 얻는다:
   $$
   x^{\delta/6} - 1 \le \log x_1, \qquad \log b \le x^\delta + 1 \le 2 x^\delta, \qquad m \ge x^{1/2}
   $$
   여기서 $u := x^{\delta/12}$라 놓으면 충분히 큰 $x$에서 $u \ge 2$이므로 $u(u - 1) \ge 2 > 1$, 즉 $u^2 - 1 > u$가 되어 $\log x_1 \ge x^{\delta/6} - 1 \ge x^{\delta/12}$를 얻는다.

2. **초지수 보조 척도 $x_1$ 에서의 잔여 오차 $x^{-2}$ 소거 (정리 2.5 호출)**:
   고정된 $\delta$에 대해 $B \ge \frac{24}{\delta}$인 자연수 $B \in \mathbb{N}$을 택하자. $d > 64 \implies d \neq 2$이고 $\gcd(q_0, d) = 1$이므로 [제2장 정리 2.5](./02_analytic_reduction.md)(임의 다중로그 감쇠)를 법 $q_0$와 법 $1$에 각각 적용할 수 있다. 충분히 큰 $x$에 대하여 $x_1 \ge \exp(x^{\delta/12})$이 정리 2.5의 임계치를 넘어서면 즉시 다음 두 상계를 얻는다:
   $$
   \big|R_{q_0}(x_1)\big| \le (\log x_1)^{-B} \le \big(x^{\delta/12}\big)^{-B} = x^{-\frac{\delta}{12} B} \le x^{-2}, \qquad \big|R_1(x_1)\big| \le x^{-2}
   $$

3. **정수 점 $x$ 에서의 단측 상계 도출**:
   명제 4.1(2)의 분해식 $|\Phi_b|\big(R_{q_0}(x) - R_{q_0}(x_1)\big) + |\Phi_a| R_1(x_1) = \frac{\mathrm{rem}}{a}$과 정리 4.2의 주 부등식 $\frac{\mathrm{rem}}{a} \le \frac{f \log^5 b}{m}$을 결합하고, 양변을 $|\Phi_b| > 0$으로 나누자. 이때 $\frac{|\Phi_a|}{|\Phi_b|} = \frac{T(s)}{|\Phi_b|} \le \log b$이고 $\frac{f}{|\Phi_b|} = \varphi(q_0)\frac{|\Phi_a|}{|\Phi_b|} \le \varphi(q_0)\log b$이므로, 위 1~2단계의 부등식들을 그대로 대입하면
   $$
   \begin{aligned}
   R_{q_0}(x)
   &\le \frac{\varphi(q_0)\log^6 b}{m} + \big|R_{q_0}(x_1)\big| + \log b \cdot \big|R_1(x_1)\big| \\
   &\le \frac{\varphi(q_0)(2 x^\delta)^6}{x^{1/2}} + x^{-2} + 2 x^\delta \cdot x^{-2} \le C\,x^{-1/2 + 6\delta}
   \end{aligned}
   $$
   를 얻는다. 여기서 상수는 $C := 64\varphi(q_0) + 3$이며, 지수 비교 $-2 \le -2 + \delta \le -\frac{1}{2} + 6\delta$를 사용하였다.

4. **립시츠 완만 변화를 통한 연속 실수 변수 $y$ 로의 확장**:
   마지막으로 지수 $t_0 := -\frac{1}{2} + 6\delta$로 놓자($\delta \le \frac{1}{200}$이므로 $t_0 \in [-1, 0]$이다). 충분히 큰 실수 $y \ge 2$에 대하여 정수 부분 $x := \lfloor y \rfloor$는 $\lfloor y \rfloor \ge \frac{y}{2}$와 $0 \le y - \lfloor y \rfloor \le 1$을 만족하며, $t_0 \in [-1, 0]$이므로 $\lfloor y \rfloor^{t_0} \le (y/2)^{t_0} = 2^{-t_0} y^{t_0} \le 2 y^{t_0}$이고 $y^{-1} \le y^{t_0}$이다. 이제 [제2장 명제 2.4(1)](./02_analytic_reduction.md)의 립시츠 완만 변화 부등식을 적용하고, 충분히 큰 $y$에서 성립하는 $2C + 26 \le y^\delta$와 $\delta + t_0 = -\frac{1}{2} + 7\delta \le -\frac{1}{2} + \varepsilon$을 결합하면
   $$
   \begin{aligned}
   R_{q_0}(y)
   &\le R_{q_0}(\lfloor y \rfloor) + \frac{13}{\lfloor y \rfloor}(y - \lfloor y \rfloor) \le C \lfloor y \rfloor^{t_0} + \frac{26}{y} \\
   &\le 2C y^{t_0} + 26 y^{t_0} = (2C + 26) y^{t_0} \le y^{\delta + t_0} \le y^{-1/2 + \varepsilon}
   \end{aligned}
   $$
   가 되어 모든 큰 실수 $y$에 대한 증명이 완성된다. $\square$

---

### 정리 1.1 및 정리 1.2 의 최종 완결 증명 (Final Closure Proof of Theorems 1.1 and 1.2)

드디어 모든 준비가 끝났다. 먼저 **[제1장 정리 1.1(1)](./01_introduction_and_main_results.md)(우반평면 무영점성)** 을 증명하자.

양의 정수 $q \ge 1$, 법 $q$에 대한 복소 디리클레 지표 $\chi$, 그리고 $\mathrm{Re}(\rho) > \frac{1}{2}$이면서 ($\chi \neq 1$ 또는 $\rho \neq 1$)을 만족하는 복소수 $\rho \in \mathbb{C}$를 임의로 택하자.

1. **경계점 $\rho = 1$ 인 경우**: 가정에 의해 반드시 비주지표 $\chi \neq 1$이어야 하며, 닫힌 반평면 $\mathrm{Re}(s) \ge 1$ 위에서의 비주지표 고전 무영점 정리(Hadamard & de la Vallée Poussin, 1896 — [`appendix/01` 고전적 무영점 영역 문서](../appendix/01_analytic_theorems/classical_zero_free_region.md) 정리 B(1) 참고)에 의해 즉시 $L(1, \chi) \neq 0$이다.
2. **일반점 $\rho \neq 1$ ($\mathrm{Re}(\rho) > \frac{1}{2}$) 인 경우**:
   - $\frac{1}{2} < \beta < \mathrm{Re}(\rho)$를 만족하는 실수 $\beta$를 하나 고르고, 확장 법 $q_0$와 합동 기준수 $d_0$를 다음과 같이 설정한다:
     $$
     q_0 := 18480\,q, \qquad d_0 := 9240\,q - 1 = \frac{q_0}{2} - 1
     $$
   - 그러면 $8 \mid 18480 \mid q_0$이고, $d_0 + 1 = 9240 q = 8(1155 q)$이므로 $d_0 \equiv 7 \pmod 8$이며, $q_0 = 2(d_0 + 1)$에서 $d_0$가 홀수($2 \nmid d_0$)이므로 $\gcd(d_0, q_0) = \gcd(d_0, 2) = 1$이다.
   - 이제 합동 조건 $d \equiv d_0 \pmod{q_0}$를 만족하는 **임의의** 소수 $d$에 대하여, 정리 4.3에 $\varepsilon := \beta - \frac{1}{2} > 0$을 대입하면 충분히 큰 모든 실수 $y$에서
     $$
     R_{q_0}(y) \le y^{-1/2 + \varepsilon} = y^{\beta - 1}
     $$
     이 성립한다.
   - 약수 관계 $q \mid q_0$를 통해 $\chi$가 유도하는 법 $q_0$의 디리클레 지표를 $\tilde{\chi}$라 하자. $(q_0, d_0, \beta, \tilde{\chi}, \rho)$에 **[제2장 정리 2.3](./02_analytic_reduction.md)(단측 무영점 판정법)** 을 적용하면
     $$
     L(\rho, \tilde{\chi}) \neq 0
     $$
     을 얻는다.
   - 마지막으로 유도 지표와 원래 지표 사이의 유한 오일러 인자 관계식([`02_analytic_number_theory/01`단원 정리 1.3(1)](../textbook/02_analytic_number_theory/01_zeta_and_dirichlet_l_functions.md))
     $$
     L(\rho, \tilde{\chi}) = L(\rho, \chi) \prod_{\substack{p \mid q_0 \\ p \nmid q}} \big(1 - \chi(p)p^{-\rho}\big)
     $$
     을 살펴보면, $\mathrm{Re}(\rho) > \frac{1}{2} > 0$이므로 유한 곱의 각 인자마다 $|\chi(p)p^{-\rho}| \le p^{-\mathrm{Re}(\rho)} < 1$이어서 $1 - \chi(p)p^{-\rho} \neq 0$이다. 따라서 반드시 **$L(\rho, \chi) \neq 0$** 이어야 한다.

이로써 정리 1.1(1)이 완전히 증명되었다. 이제 **[제1장 명제 1.3](./01_introduction_and_main_results.md)(함수방정식 대칭 환원)** 을 적용하면 **정리 1.1(2)~(3)(모든 디리클레 $L$-함수에 대한 일반화 리만 가설)** 과 **정리 1.2(리만 제타 함수에 대한 리만 가설)** 의 증명이 동시에 완결된다. $\square$

---

## 2부 완결 요약 (1차 등반 완주) 및 3부 심화 안내

축하한다. [제1장](./01_introduction_and_main_results.md)부터 제4장까지 이어진 **주증명 주 줄기(1차 등반 코스)** 를 모두 완주하였다. 우리가 방금 오른 정상의 전경을 한눈에 되돌아보면 다음과 같다:

1. **함수방정식 반사 ([제1장](./01_introduction_and_main_results.md))**: 임계선 $\mathrm{Re}(s) = \frac{1}{2}$ 정렬 문제를 우반평면 $\mathrm{Re}(s) > \frac{1}{2}$ 무영점성으로 절반 압축하였다.
2. **단측 무영점 판정법 ([제2장](./02_analytic_reduction.md))**: 이차 비틀림 영점 분리와 단측 란다우 보조정리로 절댓값 기호를 벗겨 내고 단측 상계 $R_{q_0}(y) \le y^{-1/2 + \varepsilon}$ 문제로 번역하였다.
3. **원분 CM 체와 비틀린 격자 곱 공식 ([제3장](./03_admissible_data_and_lattice_heights.md))**: 초지수 3단계 척도 $(x, x_1, b)$, 구면 베렌트 희소 집합 $\Phi_b$, 그리고 유리수 곱 공식에 뿌리를 둔 비틀린 격자 높이 부등식(정리 3.4)을 건설하였다.
4. **세 기둥의 결합과 $d_T \mathcal{M}$ 상쇄 (제4장)**: 정리 A·B·C가 맞물리며 거대 주 높이항 $d_T \mathcal{M}$이 정확히 사라져 $m \cdot \mathrm{rem} \le f a \log^5 b$가 도출되었고, $m \ge \sqrt{x}$와 보조 척도 $x_1$의 $x^{-2}$ 오차 소거를 통해 마침내 $R_{q_0}(y) \le y^{-1/2 + \varepsilon}$과 GRH·RH가 완결되었다.

이제 남은 **3부(제5장 · 제6장 · 제7장 — 2차 등반 코스)** 는 본 장에서 블랙박스 인터페이스로 호출한 **정리 A, 정리 B, 정리 C** 세 기둥 각각의 내부 엔진을 바닥부터 증명하는 여정이다. 세 장은 서로 논리적으로 독립이므로 독자가 가장 흥미를 느끼는 기둥부터 자유롭게 탐험할 수 있다([`main_proof/README.md`](./README.md) 참조).

### 제4장 참고 교재 및 부록 길잡이

| 본문 개념 및 정리 | 연결되는 기초 교과서 (`textbook/`) | 연결되는 고전 정리 부록 (`appendix/`) |
| :--- | :--- | :--- |
| 메르텐스 상계, $R_q(z)$ 양의 부분 표현, 립시츠 완만 변화, 다중로그 감쇠(정리 2.5) | [`02_analytic_number_theory/02`~`03`단원](../textbook/02_analytic_number_theory/02_von_mangoldt_and_abel_summation.md) | [`classical_zero_free_region.md`](../appendix/01_analytic_theorems/classical_zero_free_region.md) |
| 무한 자리 군 $\Phi$ 준동형 필터링, 중심 멱등원 $e_0$, 아다마르 공부피 상계 | [`00_bridge/03`~`04`단원](../textbook/00_bridge/04_linear_algebra_and_hermitian_spaces.md) | [`hadamard_and_fischer_inequalities.md`](../appendix/02_algebra_and_geometry_theorems/hadamard_and_fischer_inequalities.md) |
| 에르미트 공간 사슬 $X_j, Y_j$, 완전 정부호 군 대수적 보형 형식, 바일 값 좌표 내적 | [`05_unitary_modular_forms_overview/01`~`02`단원](../textbook/05_unitary_modular_forms_overview/02_algebraic_modular_forms_and_poincare.md) | [`gross_algebraic_modular_forms.md`](../appendix/03_automorphic_and_theta_theorems/gross_algebraic_modular_forms.md) |
| 역이득 인자 $c_B$, 푸앵카레 사상 $\mathcal{P}_s$, 세타 리프트 $\Theta_\vartheta$, 주 높이항 $\mathcal{M}$ 상쇄 구조 | [`05_unitary_modular_forms_overview/02`~`03`단원](../textbook/05_unitary_modular_forms_overview/03_theta_lifts_and_master_cancellation.md) | — |
