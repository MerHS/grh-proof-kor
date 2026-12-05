# 베렌트의 3항 등차수열 회피 구면 집합 구성

> **상위 목차**: [`appendix/02_algebra_and_geometry_theorems/`](./README.md) | **연계 교과서**: [`textbook/00_bridge/03`단원](../../textbook/00_bridge/03_sets_groups_rings_fields.md), [`textbook/03_algebraic_number_theory/03`단원](../../textbook/03_algebraic_number_theory/03_behrend_sets_and_siegel_walfisz.md)

## 출처 문헌 (References)

- **최초 논문**: Felix A. Behrend, *On sets of integers which contain no three terms in arithmetical progression*, Proc. Nat. Acad. Sci. U.S.A. **32** (1946), 331–332.
- **표준 현대 교재**: Terence Tao & Van H. Vu, *Additive Combinatorics*, Cambridge Studies in Advanced Mathematics **105**, Cambridge Univ. Press (2006), Section 10.2 (Theorem 10.7).

---

## 1. 정리의 정확한 진술

**정리 A (가중 3항 관계 회피 구면 베렌트 정리, Spherical Behrend Construction)**
양의 정수 $n, H, L, o \ge 1$이 $(LH)^n \le o$를 만족한다고 하자.
1. $n$차원 정수 상자 $\{0, 1, \dots, H - 1\}^n$ 안에는 제곱합 반지름 $\sum_{l=0}^{n-1} v_l^2 = R$이 일정한 구면 부분집합 $\mathcal{S}_R$로서 원소 개수가 $|\mathcal{S}_R| \ge \frac{H^n}{n H^2}$ 이상인 것이 존재한다.
2. 밑 $LH$ 진법 전개 $v \mapsto \sum_{l=0}^{n-1} v_l (LH)^l$에 의한 상(Image) $S \subseteq [0, o)$는 $|S| \ge \frac{H^n}{n H^2}$을 만족하며, 임의의 $e_1, e_2, e_3 \in S$와 $\alpha, \alpha' \in \mathbb{Z}_{>0}$ ($\alpha + \alpha' \le L$)에 대하여 다음 회피 성질을 만족한다.
   $$
   (\alpha + \alpha')e_2 \equiv \alpha e_1 + \alpha' e_3 \pmod o \implies e_1 = e_2 = e_3
   $$

**정리 B (고전적 베렌트 밀도 하계 — 참고 배경)**
정리 A에서 $L = 2$, $\alpha = \alpha' = 1$을 택하고 주어진 큰 정수 $o$에 맞추어 차원 $n \asymp \sqrt{\log o}$를 최적화하면, 구간 $\{0, 1, \dots, o - 1\}$ 안에 자명하지 않은 3항 등차수열($e_1 + e_3 = 2e_2$)을 전혀 포함하지 않으면서도 크기가 $|S| \ge o \exp\big(-c\sqrt{\log o}\big)$인 조밀한 부분집합이 존재한다(즉, 어떤 거듭제곱 손실 $o^{1 - \delta}$도 겪지 않는 준선형 밀도를 달성한다).

---

## 2. 핵심 증명 스케치: 무받아올림 진법 전개와 구면의 엄격 볼록성

정리 A의 대수적 계산 전체는 [`textbook/00_bridge/03`단원 3.2~3.3절](../../textbook/00_bridge/03_sets_groups_rings_fields.md)에 한 줄도 생략 없이 수록되어 있으며, 핵심 기하학적 메커니즘은 세 단계로 요약된다.

1. **구면 껍질 비둘기집 분류**: $\{0, \dots, H - 1\}^n$의 $H^n$개 격자점에 대해 유클리드 노름 제곱 $\sum_{l=0}^{n-1} v_l^2$은 $0$ 이상 $n(H - 1)^2 \le n H^2 - 1$ 이하의 정수이므로 가능한 반지름 제곱 값이 기껏해야 $nH^2$개이다. 비둘기집 원리에 의해 적어도 하나의 구면 $\mathcal{S}_R$은 $\frac{H^n}{nH^2}$개 이상의 격자점을 품는다.
2. **여유 밑 $LH$를 통한 받아올림 차단**: 자릿수가 $H - 1$ 이하이고 가중치 합이 $\alpha + \alpha' \le L$이므로, 선형결합된 각 자리 계수 $(\alpha + \alpha')v_l$과 $\alpha u_l + \alpha' w_l$은 모두 $0$ 이상 $L(H - 1) < LH$ 미만이다. 따라서 밑 $LH$ 진법에서 자리 간 받아올림(Carry)이 절대 일어나지 않으며, 전체 합도 $(LH)^n \le o$보다 작아 법 $o$ 합동식이 자리별 정확한 정수 등식 $(\alpha + \alpha')v_l = \alpha u_l + \alpha' w_l$ ($\forall l$)로 격상된다.
3. **엄격 볼록성 이차 항등식**: 구면 $\sum u_l^2 = \sum v_l^2 = \sum w_l^2 = R$ 위에서 자리별 등식을 대입하면
   $$
   \sum_{l=0}^{n-1} \alpha\alpha'(u_l - w_l)^2 = (\alpha + \alpha')\sum_{l=0}^{n-1}(\alpha u_l^2 + \alpha' w_l^2) - \sum_{l=0}^{n-1}\big((\alpha + \alpha')v_l\big)^2 = (\alpha + \alpha')^2 R - (\alpha + \alpha')^2 R = 0
   $$
   이다. $\alpha\alpha' > 0$이므로 모든 $l$에서 $u_l = w_l$이고 곧 $u = v = w$ ($e_1 = e_2 = e_3$)가 강제된다. 기하학적으로 구면은 모든 방향으로 둥글게 휘어 있는 엄격 볼록 곡면(Strictly convex surface)이므로, 서로 다른 두 구면 점을 잇는 현의 내분점 $\frac{\alpha}{\alpha + \alpha'}u + \frac{\alpha'}{\alpha + \alpha'}w$는 반드시 구면 내부(더 작은 반지름)로 들어가 다시 구면 위에 놓일 수 없기 때문이다.

---

## 3. 승강 보조정리(LTE)와 원분 2-진 순환 궤도에서의 위수 검산

주증명 제3.2절 정리 3.1 증명(1)에서는 정리 A로 만든 지수 집합 $S \subset [0, 2^s)$를 원분 무한 자리 군 $\Phi \cong (\mathbb{Z}/q_1\mathbb{Z})^\times$ 안의 원소 $g = u(g_{\mathrm{int}})$의 거듭제곱 지수에 올려 $T = \{u(-1)g^e : e \in S\}$를 구성한다. 이때 쓰이는 두 가지 초등 정수론 위수 성질(승강 보조정리, Lifting the Exponent Lemma)을 확인해 두자.

1. **$g_{\mathrm{int}} = 1 + 2^v(3 l_0(s) u_0)$의 법 $2^{s+v}$ 위수가 정확히 $2^s$인 이유**:
   $q_0 = 2^v u_0$ ($2 \nmid u_0$, $16 \mid q_0$이므로 $v \ge 4 \ge 2$)로 쓸 때, 홀수 $k := 3 l_0(s) u_0$에 대하여 $g_{\mathrm{int}} = 1 + 2^v k$이다. $v \ge 2$일 때 제곱을 반복하면
   $$
   (1 + 2^w m)^2 = 1 + 2^{w+1} m(1 + 2^{w-1} m)
   $$
   이고 $m$이 홀수이면 $m(1 + 2^{w-1} m)$ 역시 홀수이므로, 귀납법에 의해 모든 $r \ge 0$에서 $g_{\mathrm{int}}^{2^r} - 1$을 나누는 $2$의 최대 거듭제곱은 정확히 $2^{v + r}$이다. 따라서 법 $2^{s+v}$에서 $g_{\mathrm{int}}^e \equiv 1 \pmod{2^{s+v}}$가 되는 최소 양의 지수는 정확히 $e = 2^s$이다.
2. **법 $3^{\lfloor \log_3 s \rfloor + 5} = 3 l_0(s)$에서 $4$의 위수가 정확히 $l_0(s) = 3^{\lfloor \log_3 s \rfloor + 4}$인 이유**:
   $4 = 1 + 3$이므로 $3$-진 승강 보조정리($(1 + 3^w m)^3 = 1 + 3^{w+1}m(1 + 3^w m + 3^{2w-1}m^2)$, $w \ge 1, 3 \nmid m$)에 의해 $4^{3^r} - 1$을 나누는 $3$의 최대 거듭제곱은 정확히 $3^{1 + r}$이다. 그러므로 법 $3^{\lfloor \log_3 s \rfloor + 5}$에서 $4$의 곱셈 위수는 정확히 $3^{\lfloor \log_3 s \rfloor + 4} = l_0(s)$이다. 이 성질이 $\ell = 2$일 때 $0 < i < l_0(s)$에 대한 충돌 합동식 $4^i \equiv 1 \pmod{3 l_0(s)}$를 즉시 모순으로 기각해 준다.

---

## 4. 주증명(`main_proof/`)에서의 활용 위치

1. **[제3장 3.2절 정리 3.1 증명(1)](../../main_proof/03_admissible_data_and_lattice_heights.md)**: 매개변수 $(n, H, 2l_0(s), 2^s)$에 정리 A를 적용해 가중치 $b$가 놓이는 희소 무한 자리 집합 $\Phi_b \subset \Phi$를 구성하여, 밀도 하계 $|\Phi_b| \ge T(s)/\log b$와 $L$-희소성 $\mathrm{Sparse}(s, kt, \Phi_b)$를 동시에 확립한다.
2. **제5장 5.1절 명제 5.2 (12-복사본 정밀 평가) 및 제7장 7.3절 정리 7.5 (브뢰유-키신 가군 결함 제어)**: $\Phi_b$가 만족하는 $\mathrm{Sparse}(s, kt, \Phi_b)$ 덕분에 임의의 작은 소수 $\ell \le kt$의 프로베니우스 궤도를 따라 걸어갈 때 거대 가중치 $b$를 가진 자리가 연속 세 번 가깝게 나타나지 않아, 형식군 미분 가분성 손실과 결정론적 호지-테이트 가중치 결함이 모두 허용 오차 $\mathcal{E}$ 안으로 통제된다.
