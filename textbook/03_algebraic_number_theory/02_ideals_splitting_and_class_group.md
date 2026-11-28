# 02. 대수적 정수환, 소수 분해 법칙, 아이디얼 유군과 근판별식

> **상태**: 초안 설계 (Draft Blueprint) — 추후 본문 집필 시 아래 절별 구성을 바탕으로 동기·직관적 비유·수식 전개를 완전히 서술한다.
> **상위 목차**: [`textbook/03_algebraic_number_theory/`](./README.md) | **이전 단원**: [`01_quadratic_and_cyclotomic_cm_fields.md`](./01_quadratic_and_cyclotomic_cm_fields.md) | **다음 단원**: [`03_behrend_sets_and_siegel_walfisz.md`](./03_behrend_sets_and_siegel_walfisz.md)

## 단원 개요

보통 정수 $\mathbb{Z}$에서 소수였던 $5$는 가우스 정수 $\mathbb{Z}[i]$로 올라가면 $(2 + i)(2 - i)$로 두 동강이 나지만, $3$은 끝까지 쪼개지지 않고 버틴다. 앞 단원 [`01_quadratic_and_cyclotomic_cm_fields.md`](./01_quadratic_and_cyclotomic_cm_fields.md)에서 세운 수체 $K$와 $E$ 안의 '정수' 세계($\mathcal{O}_K, \mathcal{O}_E$)에서 소수가 어떻게 분해되는지, 유일 소인수분해의 실패를 어떻게 **아이디얼과 유군으로** 다스리는지, 그리고 격자 밀도를 재는 **근판별식** $\mathrm{rd}_E$가 무엇인지 살펴본다.

---

## 1. 대수적 정수환 $\mathcal{O}_K, \mathcal{O}_E$와 소수의 세 가지 분해 법칙

- **도입 동기 및 직관**: 수체 $K = \mathbb{Q}(\sqrt{-d})$ 안에서 최고차항 계수가 $1$인 정수 계수 다항식의 근들을 모으면 '대수적 정수환 $\mathcal{O}_K$'가 된다. 원소의 유일 소인수분해는 깨질 수 있어도, 쿠머와 데데킨트가 창안한 '아이디얼(배수 묶음)' 단위에서는 유일 소인수분해가 완벽하게 부활한다.
- **설명할 핵심 개념**:
  - **대수적 정수환(Ring of integers)** $\mathcal{O}_K = \mathbb{Z}\left[\frac{1 + \sqrt{-d}}{2}\right]$ ($d \equiv 7 \pmod 8$) 및 원분 정수환 $\mathcal{O}_E = \mathcal{O}_K[\zeta_{q_1}]$ ($\gcd(q_1, d) = 1$일 때 성립)
  - 유리 소수 $p$가 허수 이차체 $K$에서 겪는 세 가지 분해 양상과 르장드르 지표 $\chi_K(p)$의 정확한 일치:
    1. **완전분해(Split)**: $\chi_K(p) = 1 \iff p\mathcal{O}_K = \mathfrak{p}\bar{\mathfrak{p}}$ ($\mathfrak{p} \neq \bar{\mathfrak{p}}$)
    2. **비활성(Inert)**: $\chi_K(p) = -1 \iff p\mathcal{O}_K = \mathfrak{p}$ (그대로 소 아이디얼 유지)
    3. **분기(Ramified)**: $\chi_K(p) = 0$ ($p = d$) $\iff d\mathcal{O}_K = \mathfrak{d}^2$
- **다룰 정리 및 보조정리**:
  - 데데킨트-쿠머 소수 분해 판정법: 최소다항식을 법 $p$로 환원했을 때 일차식 두 개로 쪼개지는지 여부($\left(\frac{-d}{p}\right) = \left(\frac{p}{d}\right) = 1$)가 곧 아이디얼 분해를 결정한다
  - **페르마의 두 제곱수 합 정리** (Fermat / Euler 1749 — [`appendix/02`](../../appendix/02_algebra_and_geometry_theorems/README.md) 연계): $N \equiv 1 \pmod 4$인 소수는 $N = a_0^2 + b_0^2$으로 표현된다. 특히 $4 \mid q_1$이므로 $i = \sqrt{-1} \in \mathbb{Z}[\zeta_{q_1}] \subset \mathcal{O}_E$이고, 따라서 $\pi_N := a_0 + b_0\sqrt{-1} \in \mathcal{O}_E$는 $\pi_N \bar{\pi}_N = N$을 만족한다.
- **이 절을 마치면 이해 가능한 `main_proof` 범위**:
  - [`main_proof` 제3장](../../main_proof/README.md) 3.1절(1)의 소수 분해 진술, **3.2절 정리 3.1 증명(3) 후반부의 $\pi_N \in \mathcal{O}_E$ 구성**, 그리고 [`main_proof` 제4장](../../main_proof/README.md) 4.2절에서 왜 완전분해 소수($\chi_K(l) = 1$)가 빠져나가고 비분해 소수 집합 $\mathcal{S}_{\mathrm{ns}}$만 남는지 산술적 배경을 완벽히 이해할 수 있다.

---

## 2. 아이디얼 유군($\operatorname{Cl}(\mathcal{O}_K)$), 상이 아이디얼, 근판별식($\mathrm{rd}_E$)

- **도입 동기 및 직관**: 소 아이디얼 $I_i$ 자체는 한 원소의 배수(주 아이디얼)가 아닐 수 있지만, 유군이라는 유한개의 방 안에 충분히 많은 소 아이디얼들을 집어넣으면 같은 방에 들어간 두 아이디얼이 짝을 이루어 **단일 원소 $\bar{\pi}_M \in \mathcal{O}_K$로 생성되는 주 아이디얼을** 만들어 낸다.
- **설명할 핵심 개념**:
  - 주 아이디얼이 아닌 정도를 측정하는 몫군인 **아이디얼 유군(Ideal class group)** $\operatorname{Cl}(\mathcal{O}_K)$와 유수(Class number) $h_K := |\operatorname{Cl}(\mathcal{O}_K)|$ ($I \bar{I} = (p)$이므로 유군 안에서 $[\bar{I}] = [I]^{-1}$)
  - 수체 격자의 기본 평행육면체 부피 제곱인 판별식 $|d_E|$와 차원당 평균 길이 척도인 **근판별식(Root discriminant)** $\mathrm{rd}_E := |d_E|^{1/[E:\mathbb{Q}]}$
  - 대각합 쌍대 격자와의 차이를 재는 **상대 상이 아이디얼(Relative different ideal)** $\mathfrak{D}_{E/K}$ (원분 다항식의 미분 $\Phi_{q_1}'(\zeta_{q_1})$으로 생성됨)과 주기 상수 $\Omega := \exp\left(\gamma - \operatorname{Re}\frac{L'}{L}(1, \chi_K)\right)\frac{2\pi}{\mathrm{rd}_E}$
- **다룰 정리 및 보조정리**:
  - 아이디얼 유군의 유한성(민코프스키 격자점 정리 — [`appendix/02`](../../appendix/02_algebra_and_geometry_theorems/README.md) 연계) 및 유군 비둘기집 구성: 서로 다른 $h_K + 1$개의 완전분해 소수 $(p_i) = I_i J_i$ ($J_i = \bar{I}_i$)를 뽑으면 비둘기집 원리에 의해 $i \neq j$가 존재해 $[I_i] = [I_j]$이고, 따라서 $[I_i J_j] = [I_i][I_j]^{-1} = 1$이므로 $I_i J_j = (\bar{\pi}_M)$은 주 아이디얼이며 $\bar{\pi}_M \pi_M = p_i p_j = M$을 만족한다.
  - 탑 판별식 공식과 근판별식 범위: $\gcd(q_1, d) = 1$인 $E = K(\zeta_{q_1})$에서 $\Phi_{q_1}'(\zeta_{q_1}) = T(s)\zeta_{q_1}^{T(s)-1}\Phi_{q_0}'(\zeta_{q_1}^{T(s)})$를 이용해 $\mathrm{rd}_E \in [x^{10}, x^{12}]$ 및 $1 \le \mathrm{rd}_E \le q_1 d$임을 확인한다
- **이 절을 마치면 이해 가능한 `main_proof` 범위**:
  - [`main_proof` 제3장](../../main_proof/README.md) **3.1절(1)~(2)의 상수 $C_0(P)$ 및 주기 $\Omega$ 정의**, **3.2절 정리 3.1 증명(3)의 $M = p_0 p_1 = \bar{\pi}_M \pi_M$ 구성 전체**, 그리고 [`main_proof` 제5장](../../main_proof/README.md) **5.1절 도입부에서** $\Phi_{q_1}'$을 위상 조정해 얻는 순허수 생성원 $\delta_E \in \mathcal{O}_E$의 크기 $|\tau(\delta_E)| \approx \mathrm{rd}_E \in [x^{10}, x^{12}]$를 완전히 이해할 수 있다.
