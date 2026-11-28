# 01. 허수 이차체, 원분 다항식, 원분 CM 체 $E = K(\zeta_{q_1})$와 갈루아 군

> **상태**: 초안 설계 (Draft Blueprint) — 추후 본문 집필 시 아래 절별 구성을 바탕으로 동기·직관적 비유·수식 전개를 완전히 서술한다.
> **상위 목차**: [`textbook/03_algebraic_number_theory/`](./README.md) | **선수 단원**: [`00_bridge/02`단원](../00_bridge/02_modular_arithmetic_and_primes.md), [`00_bridge/03`단원](../00_bridge/03_sets_groups_rings_fields.md) | **다음 단원**: [`02_ideals_splitting_and_class_group.md`](./02_ideals_splitting_and_class_group.md)

## 단원 개요

유리수 $\mathbb{Q}$에 $\sqrt{-d}$를 덧붙이면 평면 격자 대칭을 지닌 허수 이차체 $K$가 만들어지고, 여기에 $q_1$차 단위근 $\zeta_{q_1}$을 한 번 더 덧붙이면 거대한 아벨 대칭군 $(\mathbb{Z}/q_1\mathbb{Z})^\times$가 작용하는 **원분 CM 체** $E = K(\zeta_{q_1})$가 탄생한다. 본 단원에서는 주증명 제3.1절의 배경 무대인 이 수체의 대수적 구조와 무한 자리 집합 $\Phi$의 정체를 밝힌다.

---

## 1. 허수 이차체 $K = \mathbb{Q}(\sqrt{-d})$와 이차 수체의 기본 구조

- **도입 동기 및 직관**: 유리수 사칙연산의 세계에 다항식 $X^2 + d = 0$의 해 $\sqrt{-d}$ 하나를 새 식구로 받아들이면, 모든 원소가 $a + b\sqrt{-d}$ ($a, b \in \mathbb{Q}$) 꼴로 표현되는 2차원 유리수 벡터공간이자 나눗셈까지 닫혀 있는 새로운 체가 탄생한다.
- **설명할 핵심 개념**:
  - **대수적 수체(Algebraic number field)** 와 확장 차수 $[K : \mathbb{Q}] = 2$, **허수 이차체(Imaginary quadratic field)** $K := \mathbb{Q}(\sqrt{-d})$ ($d \equiv 7 \pmod 8$, $d > 64$인 소수)
  - 켤레 복소 대칭(Complex conjugation) $z \mapsto \bar{z}$와 상대 체 노름 $N_{K/\mathbb{Q}}(a + b\sqrt{-d}) = a^2 + db^2 \ge 0$
  - [`00_bridge/02`단원](../00_bridge/02_modular_arithmetic_and_primes.md)의 르장드르 기호 $\chi_K(n) = \left(\frac{n}{d}\right)$가 허수 이차체 $K$에 고유하게 대응하는 이차 지표인 이유
- **다룰 정리 및 보조정리**:
  - 가우스 합에 의한 포함 관계 $K \subset \mathbb{Q}(\zeta_d)$: $d \equiv 3 \pmod 4$인 소수에 대하여 이차 가우스 합 $\sum_{a=1}^{d-1}\left(\frac{a}{d}\right)\zeta_d^a = \pm \sqrt{-d} \in \mathbb{Q}(\zeta_d)$이므로 $K = \mathbb{Q}(\sqrt{-d})$는 $d$차 원분체 안에 들어간다 (가우스 합의 제곱 계산으로 직접 유도)
- **이 절을 마치면 이해 가능한 `main_proof` 범위**:
  - [`main_proof` 제3장](../../main_proof/README.md) 3.1절(1)~(2)의 허수 이차체 $K = \mathbb{Q}(\sqrt{-d})$ 설정과 $K \subset \mathbb{Q}(\zeta_d)$ 포함 관계를 이해할 수 있다.

---

## 2. 원분 다항식과 원분 CM 체 $E = K(\zeta_{q_1})$, 무한 자리 집합 $\Phi$

- **도입 동기 및 직관**: 복소평면의 단위원 위에 박힌 원시 $q_1$차 단위근들은 서로 구별 불가능한 쌍둥이들이다. 단위근 $\zeta_{q_1}$을 $\zeta_{q_1}^\nu$ ($\gcd(\nu, q_1) = 1$)로 치환하는 모든 대칭 변환들이 곧 갈루아 군을 이루며, 복소평면으로 들어가는 매장(무한 자리 $\Phi$)들과 1:1로 맞물려 돌아간다.
- **설명할 핵심 개념**:
  - [`00_bridge/01`단원](../00_bridge/01_complex_plane_and_euler.md)의 원시 단위근 $\mu_{q_1}^*$을 근으로 갖는 **$q_1$차 원분 다항식(Cyclotomic polynomial)** $\Phi_{q_1}(X) := \prod_{w \in \mu_{q_1}^*}(X - w) \in \mathbb{Z}[X]$ ($\deg \Phi_{q_1} = \varphi(q_1)$)
  - 완전 실수 체 $E^+$ 위의 순허수 이차 확장인 **CM 체(CM field)** $E := K(\zeta_{q_1})$ (모든 복소 매장에서 복소 켤레가 동일한 체 자기동형사상으로 작동하는 특별한 수체)
  - **갈루아 군(Galois group)** $\operatorname{Gal}(E/K)$와 **무한 자리(Infinite places)** 집합 $\Phi$, 축소 준동형사상 $\pi_{m_0} : \Phi \twoheadrightarrow (\mathbb{Z}/m_0\mathbb{Z})^\times$, 정수 $\nu$에 대응하는 자리 이동 연산 $\nu\sigma := u(\nu)\sigma$
- **다룰 정리 및 보조정리**:
  - 서로소 원분체의 선형독립성과 갈루아 동형: $\gcd(q_1, d) = 1$이고 $K \subset \mathbb{Q}(\zeta_d)$이면 $\mathbb{Q}(\zeta_{q_1}) \cap K = \mathbb{Q}$이므로 $\Phi_{q_1}(X)$는 $K$ 위에서도 기약이며, 표준 동형사상
    $$
    \Phi \xrightarrow{\sim} \operatorname{Gal}(E/K) \xrightarrow{\sim} (\mathbb{Z}/q_1\mathbb{Z})^\times, \qquad f := |\Phi| = \varphi(q_1) = \varphi(q_0)T(s)
    $$
    이 성립한다 (기준 $K$-매장 $E \hookrightarrow \mathbb{C}$를 고정했을 때 왜 각 무한 자리 $v \in \Phi$마다 $K$-매장 $\Phi_v$가 유일한지 — 두 켤레 매장은 허수 체 $K$ 위에서 부호가 달라지므로 둘 중 정확히 하나만 $K$-항등이 됨을 직접 증명)
  - 원분 다항식 거듭제곱 치환 항등식: $T(s)$의 모든 소인수($2, 3$)가 $q_0$를 나누므로 $\Phi_{q_1}(X) = \Phi_{q_0}(X^{T(s)})$이며, 상대 노름에 대해 $\prod_{v \in \Phi}\Phi_v(y) = N_{E/K}(y)$ 및 $N_{E/K}(\zeta_{q_1}) = 1$ ($q_1 > 2$)이 성립한다
- **이 절을 마치면 이해 가능한 `main_proof` 범위**:
  - [`main_proof` 제3장](../../main_proof/README.md) **3.1절(2)의 원분 CM 체 단락 전체**($\Phi \cong \operatorname{Gal}(E/K) \cong (\mathbb{Z}/q_1\mathbb{Z})^\times$, 단위근 노름, 축소 사상 $\pi_{m_0}$과 자리 작용 기호 $\nu\sigma$)를 한 줄도 빠짐없이 완벽하게 이해할 수 있다.
