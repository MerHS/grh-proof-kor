# 03. 허용 데이터 구성의 두 도구: 구면 베렌트 집합과 지겔-발피시 정리

> **상위 목차**: [`textbook/03_algebraic_number_theory/`](./README.md) | **이전 단원**: [`02_ideals_splitting_and_class_group.md`](./02_ideals_splitting_and_class_group.md) | **다음 파트**: [`04_padic_and_adelic_heights/`](../04_padic_and_adelic_heights/README.md)

## 단원 개요

주증명 [제3장](../../main_proof/03_admissible_data_and_lattice_heights.md)의 3.1절이 원분 CM 체 $E = K(\zeta_{q_1})$ 위에 세울 정밀 장치들의 **설계도라면**, 3.2절의 **정리 3.1(허용 데이터의 존재성)은** 그 까다로운 조건들을 하나도 빠짐없이 만족하는 실제 부품들이 충분히 큰 모든 정수 $x$마다 존재함을 조립해 보이는 **건설 현장이다.**

이 조립 과정에서는 두 가지 핵심 정리가 쓰인다. 첫째는 고차원 구면의 엄격 볼록성을 이용해 원분 무한 자리 군 $\Phi$ 안에서 밀도는 충분히 높으면서도 작은 소수들의 프로베니우스 궤도 위에서 세 번 연속 만나지 않는 **$L$-희소 집합 $\Phi_b$를** 구성하는 **구면 베렌트 구성(Spherical Behrend construction)이다.** 둘째는 초지수적 3단계 척도 위계 $x \ll x_1 \ll b$를 바탕으로 지정된 짧은 로그 창 안에서 합동 조건 $p \equiv 1 \pmod{q_2^2}$을 만족하는 주레벨 소수들과 레벨 소수 $N$의 존재성을 보장하는 **지겔-발피시 정리(Siegel–Walfisz theorem)이다.** 본 단원을 마치면 주증명 제3.1절과 제3.2절 전체를 자력으로 완독할 수 있다.

---

## 1. 구면 베렌트 구성과 $L$-희소 집합 $\Phi_b$

### 1.1 왜 프로베니우스 궤도의 3점 충돌을 막아야 하는가? — $L$-희소성 조건 $\mathrm{Sparse}(s, L, T)$

[`01`단원](./01_quadratic_and_cyclotomic_cm_fields.md)에서 세운 원분 무한 자리 아벨군 $\Phi \cong (\mathbb{Z}/q_1\mathbb{Z})^\times$ ($f = |\Phi| = \varphi(q_0)T(s)$) 위에서 주증명 제3.1절(3)은 두 부분집합 $\Phi_a$와 $\Phi_b$를 배치한다.
- 먼저 $\Phi_a := \{\tau \in \Phi : \pi_{q_0}(\tau) = 1\}$는 축소 사상 $\pi_{q_0} : \Phi \twoheadrightarrow (\mathbb{Z}/q_0\mathbb{Z})^\times$의 핵(부분군)으로서 원소 개수가 $|\Phi_a| = T(s)$이다([`00_bridge/03`단원 1.4절](../00_bridge/03_sets_groups_rings_fields.md)).
- 반면 $\Phi_b \subset \Phi$는 잉여류 $\pi_{q_0}^{-1}(-1)$ 안에 놓이는 부분집합으로서, 각 무한 자리 $\tau \in \Phi$의 가중치 함수 $\kappa(\tau)$를 다음과 같이 두 갈래로 결정한다($a := xb$, $q_1 x_1 \mid b$).
  $$
  \kappa(\tau) := \begin{cases} b = a/x, & \tau \in \Phi_b, \\ a/x_1, & \tau \notin \Phi_b. \end{cases}
  $$

이 가중치 함수 $\kappa(\tau)$에는 언뜻 서로 양립하기 어려워 보이는 **두 가지 상반된 요구사항이** 동시에 걸려 있다.
1. **충분히 높은 밀도 하계 ($|\Phi_b| \ge \frac{T(s)}{\log b}$)**: 제4장 명제 4.1(2)에서 $\tau \in \Phi_a$에 걸쳐 $\left(\frac{a}{\nu} - \kappa(-\nu\tau)\right)_+$를 합산할 때, $(-\nu)\tau \in \Phi_b$가 되는 정확히 $|\Phi_b|$개의 자리에서만 절단점이 $\frac{a}{b} = x$가 되어 우리가 원하는 목표 나머지항 $R_{q_0}(x)$를 만들어 낸다. 만약 $|\Phi_b|$가 너무 작으면 $R_{q_0}(x)$ 앞에 붙는 계수가 희석되어 오차항 $\mathcal{L}$에 묻혀 버리므로, $|\Phi_b|$는 전체 잉여류 크기 $T(s)$의 $\frac{1}{\log b}$ 이상으로 조밀해야 한다.
2. **작은 소수 궤도에서의 희소성 ($\mathrm{Sparse}(s, kt, \Phi_b)$)**: 반면 제5장(형식군 미분 가분성)과 제7장(브뢰유-키신 가군 결함 제어)에서는 $kt$ 이하의 작은 소수 $\ell$에 대하여 프로베니우스 걸음 $\sigma \mapsto (\pm \ell^i)\sigma$를 따라 자리들을 이동시킨다. 만약 이 궤도를 따라갈 때 큰 가중치 $b$가 놓인 $\Phi_b$의 원소들이 **세 번 연달아($\sigma, \tau, \rho \in \Phi_b$) 가깝게 나타나면**, 가중치 충돌 손실이 누적되어 허용 오차 상계를 벗어나게 된다.

주증명 제3.1절(3)은 이 두 번째 안전장치를 다음과 같이 엄밀한 군론적 조건으로 정식화한다.

**정의 ($L$-희소성 조건 $\mathrm{Sparse}(s, L, T)$)**
탑 지수 $s \in \mathbb{N}$ ($l_0(s) = 3^{\lfloor \log_3 s \rfloor + 4}$)와 상한 $L \in \mathbb{N}$이 주어졌다고 하자. 각 소수 $\ell \le L$에 대하여 $q_1$에서 $\ell$의 거듭제곱 인자를 모두 나누어 떼어 낸 **$\ell$-서로소 부분(Prime-to-$\ell$ part)을** $q_{1, \ell'}$이라 쓰고($\gcd(\ell, q_{1, \ell'}) = 1$), 자연스러운 법 축소 전사 준동형사상을
$$
\varphi_\ell : \Phi \twoheadrightarrow (\mathbb{Z}/q_{1, \ell'}\mathbb{Z})^\times
$$
이라 하자. 부분집합 $T \subset \Phi$가 **$L$-희소성 조건** $\mathrm{Sparse}(s, L, T)$를 만족한다는 것은, 임의의 소수 $\ell \le L$, 임의의 정수 $0 < i < j < l_0(s)$, 그리고 임의의 부호 $\varepsilon, \varepsilon' \in \{+1, -1\}$에 대하여
$$
\varphi_\ell(\tau / \sigma) = \varepsilon \ell^i \qquad \text{및} \qquad \varphi_\ell(\rho / \sigma) = \varepsilon' \ell^j
$$
를 동시에 만족하는 세 원소 $\sigma, \tau, \rho \in T$가 **단 한 조도 존재하지 않음을** 뜻한다.

### 1.2 구면 베렌트 구성을 원분 $2$-진 궤도에 이식하기 (정리 3.1 증명(1))

어떻게 잉여류 크기 $T(s)$의 $\frac{1}{\log b}$ 이상을 채우면서도 위 3점 충돌을 완벽히 피할 수 있을까? 열쇠는 1946년 펠릭스 베렌트(Felix Behrend)가 발견한 **고차원 구면 격자점 구성** ([`00_bridge/03`단원 정리 3.5](../00_bridge/03_sets_groups_rings_fields.md), [`appendix/02` 베렌트 구면 집합 문서](../../appendix/02_algebra_and_geometry_theorems/behrend_ap_free_construction.md))을 원분 자리 군 $\Phi$ 안의 위수 $2^s$짜리 순환 부분군 궤도에 이식하는 것이다. 먼저 [`00_bridge/03`단원](../00_bridge/03_sets_groups_rings_fields.md)에서 증명한 베렌트 보조정리를 간결히 다시 불러오자.

**보조정리 3.1 (가중 3항 관계 회피 구면 베렌트 보조정리)** *(F. A. Behrend, 1946 — 상세 증명은 [`00_bridge/03`단원 정리 3.5](../00_bridge/03_sets_groups_rings_fields.md) 수록)*
양의 정수 $n, H, L_{\mathrm{B}}, o \ge 1$이 $(L_{\mathrm{B}} H)^n \le o$를 만족할 때, 상자 $\{0, \dots, H - 1\}^n$에서 제곱합 반지름 $\sum_{l=0}^{n-1} v_l^2 = R$이 일정한 최대 구면을 밑 $L_{\mathrm{B}} H$ 전개 $v \mapsto \sum_{l=0}^{n-1} v_l (L_{\mathrm{B}} H)^l$로 사상하면 $|S| \ge \frac{H^n}{n H^2}$인 부분집합 $S \subset [0, o)$를 얻는다. 만약 $e_1, e_2, e_3 \in S$(구면 벡터 $u, v, w$에 대응)와 양의 정수 $\alpha, \alpha' > 0$ ($\alpha + \alpha' \le L_{\mathrm{B}}$)가 $(\alpha + \alpha')e_2 \equiv \alpha e_1 + \alpha' e_3 \pmod o$를 만족하면, 각 자릿수가 $L_{\mathrm{B}}(H - 1) < L_{\mathrm{B}} H$이고 양변이 $(L_{\mathrm{B}} H)^n \le o$보다 작아 받아올림 없는 자리별 등식 $(\alpha + \alpha')v_l = \alpha u_l + \alpha' w_l$로 격상되며, 구면 등반지름 항등식
$$
\sum_{l=0}^{n-1} \alpha\alpha'(u_l - w_l)^2 = (\alpha + \alpha')\sum_{l=0}^{n-1}\big(\alpha u_l^2 + \alpha' w_l^2\big) - \sum_{l=0}^{n-1}\big((\alpha + \alpha')v_l\big)^2 = (\alpha + \alpha')^2 R - (\alpha + \alpha')^2 R = 0
$$
에 의해 즉시 $u = v = w$, 즉 **$e_1 = e_2 = e_3$이** 강제된다.

이제 이 구면 지수 집합 $S \subset [0, 2^s)$를 원분 자리 군 $\Phi$에 심어 주증명 정리 3.1 증명(1) 전체를 완성하자.

**정리 3.2 (원분 자리 군 $\Phi$ 내부의 고밀도 $L$-희소 집합 구성 — 주증명 정리 3.1(1))**
$q_0 = 2^v u_0$ ($2 \nmid u_0$, $16 \mid q_0$이므로 $v \ge 4 \ge 2$)로 쓰고, 원소
$$
g_{\mathrm{int}} := 3 l_0(s) q_0 + 1 = 1 + 2^v \big(3 l_0(s) u_0\big), \qquad g := u(g_{\mathrm{int}}) \in \Phi
$$
를 정의하자. 만약 양수 $W$와 자연수 $n, s, L \ge 1$이 네 부등식
$$
W \le 2^s \le W^n, \qquad \big(2 l_0(s)\big)^n \le W, \qquad 3 l_0(s) n 2^n \le W^3, \qquad 2 l_0(s)(L + 1) < 2^s
$$
을 만족한다면, 부분집합 $T \subset \Phi$가 존재하여 다음 세 성질을 동시에 만족한다:
1. 모든 $\sigma \in T$에 대하여 $\pi_{q_0}(\sigma) = -1$이다.
2. 원소 개수가 $|T| \ge \frac{T(s)}{W^6}$이다.
3. $L$-희소성 조건 $\mathrm{Sparse}(s, L, T)$가 성립한다.

**증명.**
1. **생성원 $g$의 위수와 매개변수 $H$ 선택**: $3 l_0(s) u_0$는 홀수이고 $v \ge 2$이므로 [`00_bridge/02`단원 보조정리 2.5(1)](../00_bridge/02_modular_arithmetic_and_primes.md)에 의해 $g_{\mathrm{int}}$는 법 $2^{s+v}$에서 **정확히 곱셈 위수 $2^s$를** 갖는다(또한 $g_{\mathrm{int}} \equiv 1 \pmod{3 l_0(s) q_0}$이고 $q_1$의 모든 소인수가 $q_0$를 나누므로 $\gcd(g_{\mathrm{int}}, q_1) = 1$이어서 $g = u(g_{\mathrm{int}}) \in \Phi$가 잘 정의되며, $\pi_{2^{s+v}}(g)$의 위수가 정확히 $2^s$이다).
   첫째 가정에서 $\frac{2^s}{W} \ge 1 = (2^n)^0$이므로, $(2^n)^{k_0} \le \frac{2^s}{W} < (2^n)^{k_0 + 1}$을 만족하는 음이 아닌 정수 $k_0 \ge 0$를 유일하게 택해 $H := 2^{k_0} \ge 1$로 놓자. 그러면
   - $H^n = (2^n)^{k_0} \le \frac{2^s}{W} \le \frac{W^n}{W} = W^{n-1} < W^n$ ($W > 1$은 둘째 가정 $(2 l_0(s))^n \le W$에서 보장됨)이므로 **$H < W$이다.**
   - 둘째 가정 $(2 l_0(s))^n \le W$와 곱하면 $\big(2 l_0(s) H\big)^n = (2 l_0(s))^n H^n \le W \cdot \frac{2^s}{W} = 2^s$가 되어 보조정리 3.1의 조건 $(L_{\mathrm{B}} H)^n \le o$ ($L_{\mathrm{B}} := 2 l_0(s)$, $o := 2^s$)가 정확히 성립한다.
   보조정리 3.1이 준 구면 베렌트 집합 $S \subset [0, 2^s)$를 써서
   $$
   T := \big\{u(-1) g^e : e \in S\big\} \subset \Phi
   $$
   로 정의한다(그림 3.1(a)).

2. **법 $q_0$ 합동 및 밀도 하계 검산**: $g_{\mathrm{int}} \equiv 1 \pmod{q_0}$이므로 모든 $e \in S$에 대하여 $\pi_{q_0}(u(-1)g^e) = (-1)\cdot 1^e = -1$이다. 또한 $\pi_{2^{s+v}}(g)$의 위수가 $2^s$이므로 $e \in [0, 2^s)$에 대해 $u(-1)g^e$들은 모두 서로 다른 원소이다. $k_0$의 선택에 의해 $2^n H^n = (2^n)^{k_0 + 1} > \frac{2^s}{W} \implies H^n > \frac{2^s}{2^n W}$이고 $H < W$, 셋째 가정 $3 l_0(s) n 2^n \le W^3$, 그리고 $T(s) = 3 l_0(s) 2^s$를 차례로 대입하면
   $$
   |T| = |S| \ge \frac{H^n}{n H^2} > \frac{2^s}{2^n W \cdot n W^2} = \frac{3 l_0(s) 2^s}{\big(3 l_0(s) n 2^n\big) W^3} \ge \frac{T(s)}{W^3 \cdot W^3} = \frac{T(s)}{W^6}
   $$
   를 얻는다.

3. **$L$-희소성 $\mathrm{Sparse}(s, L, T)$ 귀류법 증명**: 결론을 부정하여 어떤 소수 $\ell \le L$, 정수 $0 < i < j < l_0(s)$, 부호 $\varepsilon, \varepsilon' \in \{\pm 1\}$, 그리고 세 원소 $\sigma = u(-1)g^{e_1}$, $\tau = u(-1)g^{e_2}$, $\rho = u(-1)g^{e_3} \in T$ ($e_1, e_2, e_3 \in S$)에 대하여
   $$
   \varphi_\ell(g^{e_2 - e_1}) = \varepsilon \ell^i \qquad \text{및} \qquad \varphi_\ell(g^{e_3 - e_1}) = \varepsilon' \ell^j
   $$
   가 동시에 성립한다고 가정하자. $\ell = 2$인 경우와 홀수 소수 $\ell > 2$인 경우로 나누어 확인한다.
   - **경우 1 ($\ell = 2$)**: $q_1 = q_0 \cdot 3^{\lfloor \log_3 s \rfloor + 5} 2^s$에서 $2$-거듭제곱을 모두 떼어 낸 홀수 부분 $q_{1, 2'}$은 여전히 $3 l_0(s) = 3^{\lfloor \log_3 s \rfloor + 5}$의 배수이다. 첫째 식 $\varphi_2(g^{e_2 - e_1}) = \varepsilon 2^i$를 더 작은 법 $3 l_0(s)$로 줄인 뒤 양변을 제곱하여 부호 $\varepsilon^2 = 1$을 지우자. 정의상 $g_{\mathrm{int}} = 3 l_0(s) q_0 + 1 \equiv 1 \pmod{3 l_0(s)}$이므로 좌변은 $1$이 되어
     $$
     1 \equiv (2^i)^2 = 4^i \pmod{3^{\lfloor \log_3 s \rfloor + 5}}
     $$
     을 얻는다. 그러나 [`00_bridge/02`단원 보조정리 2.5(2)](../00_bridge/02_modular_arithmetic_and_primes.md)에서 증명했듯이 법 $3^{\lfloor \log_3 s \rfloor + 5}$에서 $4$의 곱셈 위수는 **정확히 $3^{\lfloor \log_3 s \rfloor + 4} = l_0(s)$이므로**, $0 < i < l_0(s)$ 범위에서 $4^i \equiv 1$이 되는 것은 불가능하다(모순).
   - **경우 2 ($\ell > 2$인 홀수 소수)**: $\ell$이 홀수이므로 $q_1$의 $2$-거듭제곱 부분 $2^{s+v}$는 $\ell$-서로소 부분 $q_{1, \ell'}$을 그대로 나눈다($2^{s+v} \mid q_{1, \ell'}$). 따라서 두 충돌 식을 법 $2^{s+v}$로 줄인 뒤 각각 제곱하여 부호 $\varepsilon^2 = (\varepsilon')^2 = 1$을 없애면
     $$
     \pi_{2^{s+v}}(g)^{2(e_2 - e_1)} \equiv \ell^{2i} \pmod{2^{s+v}}, \qquad \pi_{2^{s+v}}(g)^{2(e_3 - e_1)} \equiv \ell^{2j} \pmod{2^{s+v}}
     $$
     이다. 첫째 식을 $j$제곱하고 둘째 식을 $i$제곱하면 우변이 둘 다 $\ell^{2ij}$로 같아지므로
     $$
     \pi_{2^{s+v}}(g)^{2j(e_2 - e_1)} = \ell^{2ij} = \pi_{2^{s+v}}(g)^{2i(e_3 - e_1)} \quad \text{in } (\mathbb{Z}/2^{s+v}\mathbb{Z})^\times
     $$
     를 얻는다. 1단계에서 $\pi_{2^{s+v}}(g)$의 곱셈 위수가 **정확히 $2^s$임을** 확인했으므로([`00_bridge/02`단원 정리 2.4(2)](../00_bridge/02_modular_arithmetic_and_primes.md)), 두 지수는 반드시 법 $2^s$로 합동이어야 한다:
     $$
     2j(e_2 - e_1) \equiv 2i(e_3 - e_1) \pmod{2^s} \iff \big(2(j - i) + 2i\big)e_2 \equiv 2(j - i)e_1 + 2i e_3 \pmod{2^s}.
     $$
     여기서 $\alpha := 2(j - i)$와 $\alpha' := 2i$로 놓으면, $0 < i < j < l_0(s)$이므로 $\alpha > 0$, $\alpha' > 0$이고 가중치 합이 $\alpha + \alpha' = 2j < 2 l_0(s) = L_{\mathrm{B}}$이다. 따라서 보조정리 3.1(베렌트 가중 3항 회피 성질)이 적용되어 **$e_1 = e_2 = e_3$이** 도출된다.
     이제 $e_1 = e_2$를 위 첫째 제곱 합동식에 되돌려 넣자($v \ge 2$이므로 $2^{s+1} \mid 2^{s+v}$). 좌변이 $\pi_{2^{s+v}}(g)^0 = 1$이 되므로
     $$
     \ell^{2i} \equiv 1 \pmod{2^{s+1}}, \quad \text{즉 } 2^{s+1} \mid (\ell^{2i} - 1)
     $$
     이어야 한다. 과연 홀수 $\ell \ge 3$에 대해 $\ell^{2i} - 1$이 얼마나 큰 $2$의 거듭제곱으로 나누어떨어질 수 있는지 직접 세어 보자. 먼저 $\ell^2 - 1 = (\ell - 1)(\ell + 1)$에서 연속한 두 짝수 $\ell - 1, \ell + 1$ 중 하나는 $4$의 배수가 아니므로 $2$를 단 한 번만 품고, 다른 하나는 기껏해야 자신의 크기인 $\ell + 1$ 이하의 $2$-거듭제곱만 품는다. 따라서 $\ell^2 = 1 + 2^w m$ ($2 \nmid m$, $w \ge 3$)으로 쓸 때 $2^w \le 2(\ell + 1)$이다. 이어서 $i = 2^r u'$ ($2 \nmid u'$)로 쓰면 홀수 거듭제곱 이항전개 $(\ell^2)^{u'} = 1 + 2^w m'$ ($2 \nmid m'$)에서도 $2$의 지수 $w$가 변하지 않고, $r$번 연속 제곱할 때 [`00_bridge/02`단원 보조정리 2.5(1)](../00_bridge/02_modular_arithmetic_and_primes.md)에 의해 $\ell^{2i} - 1$을 나누는 최대 $2$-거듭제곱은 정확히 $2^{w + r} = 2^w \cdot 2^r \le 2(\ell + 1)i$이다. 약수는 최대 $2$-거듭제곱 약수를 넘을 수 없으므로
     $$
     2^{s+1} \le 2(\ell + 1)i \implies 2^s \le (\ell + 1)i < (\ell + 1)(2i) \le 2 l_0(s)(L + 1)
     $$
     이 도출되어 넷째 가정 $2 l_0(s)(L + 1) < 2^s$와 정면으로 모순된다. 그러므로 $\mathrm{Sparse}(s, L, T)$가 완벽히 성립한다. $\square$

### 1.3 대척도 매개변수 $(x, x_1, b)$ 선택과 5대 척도 부등식 검산 (정리 3.1 증명(2))

이제 고정된 $P = (q_0, d)$와 $0 < \varepsilon < \frac{1}{100}$에 대하여, 충분히 큰 정수 $x$마다 정리 3.2의 가정과 제3.1절의 **5대 척도 부등식이** 왜 일제히 성립하는지 수치 계수 하나까지 투명하게 확인하자.

1. **보조 차원 $n$ 고정과 지수 성장 비교**: 먼저 $x$와 무관한 고정 자연수 $n > \frac{6 \cdot 99 q_0 d}{\varepsilon}$을 하나 택하고, 큰 정수 $x$에 대하여 $y := \log x$ 및 $W := x^{\varepsilon/6} = e^{(\varepsilon/6)y}$로 놓는다. $W$는 $y$의 지수함수이므로 $x$(따라서 $y$)가 충분히 크면 $y$의 임의의 일차식·다항식은 전부 $W$보다 작아지고, $\log W = \frac{\varepsilon}{6}y$와 $n\log W > 99 q_0 d y$를 이용해 다음 일곱 부등식을 동시에 만족시킬 수 있다($h_K$는 $d$에만 의존하는 고정 유수).
   $$
   \begin{gathered}
   100(6\log W + 1) \le y, \quad 10^{12} C_0(P) \le \log W, \quad 2 \cdot 10^6 y \le W, \quad 2 h_K + 2 \le W, \\
   99 q_0 d y \le n\log W, \quad (5184 y)^n \le W, \quad 7776 y n 2^n \le W.
   \end{gathered}
   $$
   (첫째 부등식은 $\frac{\varepsilon}{6} < \frac{1}{600} \implies 600\log W = 100\varepsilon y < y - 100$이므로 큰 $y$에서 즉시 성립한다.)
2. **$m, r, s$ 선택과 정리 3.2의 4대 가정 확인**: $m = 2^{e_1+1} \in [\sqrt{x}, 2\sqrt{x})$를 $m \ge \sqrt{x}$인 최소 $2$-거듭제곱, $r = 3^{e_2+1} \in [x^5, 3x^5)$를 $r \ge x^5$인 최소 $3$-거듭제곱으로 잡고 $2^s := m^{22}$로 둔다.
   - $x^{11} \le m^{22} = 2^s < 2^{22} x^{11}$이므로 양변에 로그를 취하면($y = \log x \ge 2$) $s < 22 + \frac{11}{\log 2}y < 32 y$이다.
   - 여기서 원문에 등장하는 두 숫자 $5184$와 $7776$의 정체가 밝혀진다: $l_0(s) \le 81 s \le 81(32 y) = 2592 y$이므로 **$2 l_0(s) \le 5184 y$이고** **$3 l_0(s) \le 7776 y$이다.** 따라서 위 부등식들로부터 $(2l_0(s))^n \le (5184 y)^n \le W$와 $3l_0(s)n 2^n \le 7776 y n 2^n \le W \le W^3$이 성립한다.
   - 또한 $W = x^{\varepsilon/6} < x^{11} \le 2^s$이고 $2^s < e^{32 y} < (q_0 d)^{2(s+6)} = q_2^2 \le e^{99 q_0 d y} \le W^n$이므로 $W \le 2^s \le W^n$과 **$q_2^2 \le W^n$이** 동시에 확인된다.
   - 마지막으로 $L := kt = k(5r) \le 5r^2 < 45 x^{10}$에 대하여 $2 l_0(s)(kt + 1) \le 5184(\log x)(45 x^{10} + 1) < x^{11} \le 2^s$이므로 정리 3.2의 네 가정이 모두 충족되어, $\mathrm{Sparse}(s, kt, \Phi_b)$, $\pi_{q_0} = -1$, $|\Phi_b| \ge \frac{T(s)}{W^6}$을 만족하는 희소 집합 $\Phi_b := T$를 얻는다.
3. **$x_1, b$ 정의와 5대 척도 부등식 일괄 통과**: $x_1 := \lfloor \exp W \rfloor$로 놓고, $b$를 $\exp(W^6) = \exp(x^\varepsilon)$보다 엄격히 큰 $q_1 x_1$의 최소 양의 배수로 택한다. $q_1 x_1 \le x^{12} e^W \ll \exp(W^6)$이므로 $\exp(x^\varepsilon) < b \le \exp(x^\varepsilon) + q_1 x_1 < \exp(x^\varepsilon + 1)$, 즉 $\log x_1 \in [W - 1, W]$이고 $\log b \in [W^6, W^6 + 1] = [x^\varepsilon, x^\varepsilon + 1]$이다. 특히 $W^6 \le \log b$로부터 $|\Phi_b| \ge \frac{T(s)}{W^6} \ge \frac{T(s)}{\log b}$가 보장되며, 제3.1절의 다섯 부등식도 다음과 같이 하나씩 확인된다:
   - $10^{12} C_0(P) \le \log W < 6\log W \le \log\log b$,
   - $100\log\log b \le 100\log(W^6 + 1) \le 100(6\log W + 1) \le y = \log x \implies (\log b)^{100} \le x$,
   - $10^6 \log x = 10^6 y \le W - 1 \le \log x_1 \implies x^{10^6} \le x_1$,
   - $10^6 \log x_1 \le 10^6 W \le W^6 \le \log b \implies x_1^{10^6} \le b$,
   - $(\log x_1)^6 \le W^6 \le \log b$.

---

## 2. 짧은 구간의 지겔-발피시 정리와 허용 데이터 조립 완결

### 2.1 왜 법 $q_2^2$가 커지는데도 짧은 로그 창에 항상 합동 소수가 존재하는가?

이제 허용 데이터 조립의 마지막 관문인 주레벨 $M = p_0 p_1$과 레벨 소수 $N$을 뽑아낼 차례이다. 우리는 지정된 좁은 구간 안에서 합동 조건
$$
p \equiv 1 \pmod{q_2^2} \qquad \big(q_2 := (q_0 d)^{s+6}\big)
$$
을 만족하는 소수 $p$들을 찾아야 한다. 여기서 주의할 점은 목표 척도 $x$가 커질 때 탑 지수 $s \asymp \log x$도 함께 자라므로, **법 $Q := q_2^2$ 역시 고정된 상수가 아니라 $x$의 거듭제곱 규모로 점점 커진다는** 사실이다.

해석적 정수론에서 법 $Q$가 목표 소수 크기 $X$에 비해 너무 빨리 커지면(예: $Q \approx \sqrt{X}$) 무영점 영역의 예외적 실수 영점(지겔 영점) 가능성 때문에 개별 합동류의 소수 존재성을 장담하기 어렵다. 그러나 카를 지겔(Carl Ludwig Siegel, 1935)과 아놀드 발피시(Arnold Walfisz, 1936)가 확립한 **지겔-발피시 정리** 는 법 $Q$가 **$\log X$의 임의의 고정 거듭제곱 $(\log X)^n$ 이하로만** 묶여 있으면 등차수열의 소수 정리가 균등한 오차항 $O_n\big(X\exp(-c_n\sqrt{\log X})\big)$과 함께 작동함을 보장한다.

방금 1.3절에서 설계한 **초지수 척도 격차가** 여기서 결정적인 위력을 발휘한다:
- 법 $Q = q_2^2$는 $x$의 다항식 규모이므로 $W = x^{\varepsilon/6}$의 고정 거듭제곱인 **$q_2^2 \le W^n$** 안에 갇혀 있다.
- 반면 우리가 소수 $p$를 찾을 구간의 위치는 $\log p = U \ge W = x^{\varepsilon/6}$, 즉 소수 자체의 크기가 **$p = e^U \ge \exp(x^{\varepsilon/6})$으로 초지수적으로 거대하다.**
- 따라서 $\log p \ge W$를 대입하는 순간 $q_2^2 \le W^n \le (\log p)^n$이 저절로 충족되어 지겔-발피시 정리가 가장 편안하게 작동하는 영역 안으로 들어온다.

**정리 3.3 (짧은 로그 창에서의 지겔-발피시 정리)** *(C. L. Siegel, 1935; A. Walfisz, 1936 — 고전적 형태로부터 아래 짧은 창 형태를 유도하는 증명 전체와 비효과성 해설은 [`appendix/01` 지겔-발피시 정리 문서](../../appendix/01_analytic_theorems/siegel_walfisz_theorem.md) 정리 A·B 참고)*
고정된 양의 정수 $n \ge 1$에 대하여 충분히 큰 양수 $W$를 택하자. 양의 정수 법 $Q$가 $1 \le Q \le W^n$을 만족하면, 큰 구간 $[W, W^{n+7}]$ 안에 포함되는 폭 $W$짜리 **모든 닫힌 구간** $[U, U + W] \subseteq [W, W^{n+7}]$마다
$$
p \equiv 1 \pmod Q \qquad \text{및} \qquad \log p \in [U, U + W]
$$
를 동시에 만족하는 소수 $p$가 적어도 하나 존재한다.

### 2.2 주레벨 $M$과 레벨 소수 $N$ 조립 완결 (정리 3.1 증명(3))

이제 정리 3.3($Q = q_2^2 \le W^n$)과 앞 단원 [`02_ideals_splitting_and_class_group.md`](./02_ideals_splitting_and_class_group.md)에서 준비한 두 대수 정리(정리 2.2, 정리 2.3)를 결합하여 주증명 정리 3.1의 증명에 마침표를 찍자(그림 3.1(b)).

1. **주레벨 $M = p_0 p_1$과 원소 $\bar{\pi}_M \in \mathcal{O}_K$ 조립**:
   1.3절에서 확보한 $2 h_K + 2 \le W$와 $\log b \ge W^6$에 의해 $(2 h_K + 1)W < W^2 \le W^6 \le \log b$이다. 따라서 구간 $[10\log b, 11\log b]$ 안에는 폭이 $W$이고 양옆으로 $W$만큼씩 띄어 놓은 **$h_K + 1$개의 서로 만나지 않는 닫힌 창들**
   $$
   \mathcal{I}_i := \big[10\log b + 2i W,\; 10\log b + (2i + 1)W\big] \qquad (i = 0, 1, \dots, h_K)
   $$
   이 여유롭게 들어간다. 또한 $10\log b \ge 10 W^6 > W$이고 $11\log b \le 11(W^6 + 1) < W^8 \le W^{n+7}$이므로 모든 창 $\mathcal{I}_i \subset [W, W^{n+7}]$이다.
   정리 3.3을 각 창 $\mathcal{I}_i$에 적용하면 $\log p_i \in \mathcal{I}_i \subset [10\log b, 11\log b]$ (즉 $p_i \in [b^{10}, b^{11}]$)이고 $p_i \equiv 1 \pmod{q_2^2}$인 소수 $p_0, \dots, p_{h_K}$를 얻는다. 창들이 서로소이므로 $p_i$들은 모두 서로 다른 소수이며, $q_1 d \mid q_2 \mid q_2^2$이므로 $p_i \equiv 1 \pmod{q_1 d}$를 만족한다. 이제 [`02`단원 정리 2.3](./02_ideals_splitting_and_class_group.md)(유군 $\mathrm{Cl}(\mathcal{O}_K)$ 비둘기집 원리)을 호출하면 즉시 $i \neq j$와 $\bar{\pi}_M \in \mathcal{O}_K$가 존재하여
   $$
   M := p_i p_j = \bar{\pi}_M \pi_M \in [b^{20}, b^{22}]
   $$
   가 완성된다.

2. **레벨 소수 $N$과 원소 $\pi_N \in \mathcal{O}_E$ 조립**:
   제3.1절(3)에 정의된 레벨 하한 공식
   $$
   \log N_- := m\left(\frac{1}{f}\sum_{\tau \in \Phi} \log \kappa(\tau)\right) + (m - 1)\log\left(\frac{M \cdot \mathrm{rd}_E}{2\pi}\right) - \frac{15}{2}\log b
   $$
   의 크기 범위를 확인하자.
   - **하계**: 모든 $\tau \in \Phi$에서 $\kappa(\tau) \ge \frac{a}{x_1} = \frac{xb}{x_1} \ge 1$ ($\log\kappa(\tau) \ge 0$)이고, $M \ge b^{20}$ 및 [`02`단원 정리 2.4(1)](./02_ideals_splitting_and_class_group.md)의 $\mathrm{rd}_E \ge 1$로부터 $\frac{M \cdot \mathrm{rd}_E}{2\pi} > b^{19}$이다. $m \ge \sqrt{x} > 100$이므로 $\log N_- \ge 0 + 19(m - 1)\log b - \frac{15}{2}\log b \ge m\log b$이다.
   - **상계**: $\kappa(\tau) \le b$ ($\frac{1}{f}\sum\log\kappa(\tau) \le \log b$), $M \le b^{22}$, 그리고 $\mathrm{rd}_E \le q_1 d \le b$로부터 $\frac{M \cdot \mathrm{rd}_E}{2\pi} \le b^{23}$이므로 $\log N_- \le m\log b + 23(m - 1)\log b - \frac{15}{2}\log b < 24 m\log b$이다.
   - **$[W, W^{n+7}]$ 포함 확인**: 왼쪽 끝은 $\log N_- \ge m\log b > W^6 > W$이다. 오른쪽 끝을 보면 1.3절에서 $n > \frac{6 \cdot 99 q_0 d}{\varepsilon} > \frac{6}{\varepsilon}$으로 잡았으므로 $x = W^{6/\varepsilon} < W^n$, 즉 $m \le 2\sqrt{x} < 2 W^{n/2}$이다. 따라서 $\log b \le W^6 + 1$과 곱하면 $\log N_- + W < 24(2 W^{n/2})(W^6 + 1) + W < W^{n+7}$이 성립하여 창 $[\log N_-, \log N_- + W] \subset [W, W^{n+7}]$이 확인된다(정리 3.3에서 상한 지수를 굳이 $W^{n+7}$로 잡은 이유가 바로 이 $m\log b \ll W^{n/2 + 6}$ 항을 품기 위함이다).
   이제 정리 3.3에 의해 창 $[\log N_-, \log N_- + W]$ 안에 $N \equiv 1 \pmod{q_2^2}$인 소수 $N$이 존재하며, $W = x^{\varepsilon/6} \le x^{\varepsilon/2} = \sqrt{x^\varepsilon} \le \sqrt{\log b}$이므로 요구된 정밀 구간
   $$
   \log N \in \big[\log N_-,\; \log N_- + \sqrt{\log b}\big]
   $$
   안에 정확히 안착한다. 마지막으로 $4 \mid q_2^2 \implies N \equiv 1 \pmod 4$와 $4 \mid 5040 \mid q_1$에 [`02`단원 정리 2.2](./02_ideals_splitting_and_class_group.md)(페르마의 두 제곱수 합 정리)를 적용하면 $\pi_N := a_0 + b_0\sqrt{-1} \in \mathcal{O}_E$가 $\pi_N \bar{\pi}_N = N$을 만족하며, 주변 CM 바일 데이터가 공급하는 기준 지표 $\upsilon_1$과 함께 허용 데이터의 모든 구성이 완결된다. $\square$

![베렌트 2-진 순환 궤도 희소성과 짧은 구간 지겔-발피시 소수 조립](../../img/03_algebraic_number_theory/03_behrend_orbit_and_siegel_walfisz.png)

> **그림 3.1**: (a) 잉여류 $\pi_{q_0}^{-1}(-1) \subset \Phi$ 안의 위수 $2^s$ 부분군 궤도 $T = \{u(-1)g^e : e \in S\}$. 만약 작은 홀수 소수 $\ell \le kt$의 프로베니우스 걸음이 $\Phi_b$의 세 점 $\sigma, \tau, \rho$를 연속으로 맞힌다면 이산로그 비교를 통해 법 $2^s$ 가중 3항 관계 $2j(e_2 - e_1) \equiv 2i(e_3 - e_1) \pmod{2^s}$가 유도되고, 베렌트 구면 볼록성이 $e_1 = e_2 = e_3$ 모순을 강제하여 3점 충돌을 원천 차단한다. (b) 초지수 척도 수직선 $[W, W^{n+7}]$ 위에 배치된 $h_K + 1$개의 서로소 주레벨 창과 레벨 소수 $N$ 창.

---

## 3. 이 파트를 마치면 바로 읽을 수 있는 주증명(`main_proof/`) 대목

이로써 [`03_algebraic_number_theory/`](./README.md)의 세 단원이 모두 완성되었다. 독자는 이제 주증명 [제3장(`03_admissible_data_and_lattice_heights.md`)](../../main_proof/03_admissible_data_and_lattice_heights.md)의 **3.1절(허용 데이터 설계도 및 표 3.1)과 3.2절(정리 3.1: 허용 데이터의 존재성 증명) 전체를** 처음부터 끝까지 막힘없이 읽을 수 있다(다만 3.1절 마지막 두 항목에 이름만 미리 등장하는 에르미트 공간 사슬 $X_j, Y_j$와 보형 형식 공간 $V_X, V_Y$의 기하학적 의미는 곧이어 [`05_unitary_modular_forms_overview/`](../05_unitary_modular_forms_overview/README.md)에서 친절하게 다룬다).

| 주증명 제3.1~3.2절 항목 | 핵심 내용 | 직결되는 교과서 단원 |
| :--- | :--- | :--- |
| **3.1절 (1) 고정 매개변수 $P = (q_0, d)$** | $d \equiv 7 \pmod 8$, $q_1$ 소인수의 완전분해성($\chi_K(p) = 1$), 비분해 소수 $p \ge 13$ | [`00_bridge/02`](../00_bridge/02_modular_arithmetic_and_primes.md), [`02`단원](./02_ideals_splitting_and_class_group.md) |
| **3.1절 (2) 원분 CM 체 $E = K(\zeta_{q_1})$** | $K \subset \mathbb{Q}(\zeta_d)$, $\Phi \cong \mathrm{Gal}(E/K) \cong (\mathbb{Z}/q_1\mathbb{Z})^\times$, $\mathrm{rd}_E \in [x^{10}, x^{12}]$, 주기 $\Omega$ | [`01`단원](./01_quadratic_and_cyclotomic_cm_fields.md), [`02`단원](./02_ideals_splitting_and_class_group.md) |
| **3.2절 정리 3.1 증명 (1)~(2)** | 구면 베렌트 궤도 $\Phi_b$, $\mathrm{Sparse}(s, kt, \Phi_b)$, $|\Phi_b| \ge T(s)/\log b$, 5대 척도 부등식 | **본 단원 1절 (`03_behrend_sets_and_siegel_walfisz.md`)** |
| **3.2절 정리 3.1 증명 (3)** | 짧은 창 지겔-발피시 정리 + 유군 비둘기집($M = \bar{\pi}_M \pi_M$) + 페르마 두 제곱수($N = \pi_N \bar{\pi}_N$) | [`02`단원](./02_ideals_splitting_and_class_group.md), **본 단원 2절** |

이제 다음 파트인 [`04_padic_and_adelic_heights/`](../04_padic_and_adelic_heights/README.md)로 넘어가 $p$-진 절댓값, 가군의 공길이 미적분, 그리고 주증명 제3.3절의 핵심 정리인 **비틀린 격자 곱 공식(정리 3.4)을** 학습하자.
