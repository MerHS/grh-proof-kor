# 02. 합동식, 기약잉여계, 르장드르 기호와 이차상호법칙

> **상태**: 초안 설계 (Draft Blueprint) — 추후 본문 집필 시 아래 절별 구성을 바탕으로 동기·직관적 비유·수식 전개를 완전히 서술한다.
> **상위 목차**: [`textbook/00_bridge/`](./README.md) | **이전 단원**: [`01_complex_plane_and_euler.md`](./01_complex_plane_and_euler.md) | **다음 단원**: [`03_sets_groups_rings_fields.md`](./03_sets_groups_rings_fields.md)

## 단원 개요

일반화 리만 가설은 단순히 모든 소수를 한데 뭉뚱그려 세는 것을 넘어, "$q$로 나누어 $1$이 남는 소수들은 얼마나 고르게 분포하는가?"를 묻는다. 이를 다루기 위한 기본 언어가 가우스의 합동식과 기약잉여계, 그리고 제곱수 나머지를 판별하는 르장드르 기호이다. 본 단원에서는 주증명 2장과 3장 전반에 흐르는 법 산술(Modular arithmetic)을 다진다.

---

## 1. 합동식과 최대공약수, 베주 항등식

- **도입 동기 및 직관**: $12$시간마다 제자리로 돌아오는 시계 바늘처럼, 무한히 뻗은 정수들을 양의 정수 $q$로 나눈 나머지라는 유한 개의 방으로 접어 넣으면 복잡한 나눗셈 성질이 유한한 표 계산으로 바뀐다는 직관을 제시한다.
- **설명할 핵심 개념**:
  - 약수·배수 기호 $a \mid b$ ($a$가 $b$를 나눈다), $a \nmid b$, **합동식(Congruence)** $a \equiv b \pmod q$
  - **최대공약수(Greatest common divisor)** $\gcd(a, q)$와 서로소(Coprime, $\gcd(a, q) = 1$)
  - 법 $q$에 대한 곱셈 역원(Multiplicative inverse) $a^{-1} \bmod q$의 의미
- **다룰 정리 및 보조정리**:
  - **베주 항등식(Bézout's identity)**: 유클리드 호제법을 통해 $ax + qy = \gcd(a, q)$인 정수 $x, y$가 존재하며, 특히 $\gcd(a, q) = 1 \iff ax \equiv 1 \pmod q$인 역원 $x$가 유일하게 존재한다 (직접 유도)
  - **중국인의 나머지 정리(Chinese remainder theorem)**: 서로소인 법 $m, n$에 대한 연립합동식이 법 $mn$에서 유일한 해를 갖는다 (직접 유도)
- **이 절을 마치면 이해 가능한 `main_proof` 범위**:
  - [`main_proof` 제3장](../../main_proof/README.md) 3.1절의 고정 매개변수 조건 $18480 \mid q_0$, $q_0 \mid 2(d + 1)$, $q_0 \nmid (d + 1)$로부터 $d \equiv 7 \pmod 8$을 얻는 계산과, [`main_proof` 제4장](../../main_proof/README.md) 4.3절 최종 증명에서 $q_0 = 18480 q$, $d_0 = 9240 q - 1$로 잡았을 때 왜 $8 \mid q_0$, $d_0 \equiv 7 \pmod 8$, $\gcd(d_0, q_0) = 1$이 동시에 성립하는지 직접 검산할 수 있다.

---

## 2. 기약잉여계 $(\mathbb{Z}/q\mathbb{Z})^\times$와 오일러 피 함수 $\varphi(q)$

- **도입 동기 및 직관**: 법 $q$의 나머지들 중에는 $q$와 공약수를 가져서 곱셈을 하면 $0$으로 빠져 버리는 수들이 있고, 끝까지 역원을 유지하며 곱셈 세계를 지키는 정예 원소들이 있다. 이 정예 원소들의 개수 $\varphi(q)$가 곧 등차수열의 방 개수이자 원분체의 차원이 된다.
- **설명할 핵심 개념**:
  - **기약잉여계(Reduced residue system)** $(\mathbb{Z}/q\mathbb{Z})^\times := \{a \bmod q : \gcd(a, q) = 1\}$
  - **오일러 피 함수(Euler's totient function)** $\varphi(q) := |(\mathbb{Z}/q\mathbb{Z})^\times|$ 및 소인수분해 공식 $\varphi(q) = q \prod_{p \mid q}\left(1 - \frac{1}{p}\right)$
  - 원소의 **곱셈 위수(Multiplicative order)** 및 $2$-진 리프팅(Lifting the exponent) 감각
- **다룰 정리 및 보조정리**:
  - 오일러 정리(Euler's theorem): $\gcd(a, q) = 1$이면 $a^{\varphi(q)} \equiv 1 \pmod q$이다 (기약잉여계 전체에 $a$를 곱해 재배열하는 고전 증명으로 유도)
  - 소인수 공유 배수 공식: $q_0$의 소인수 집합이 $T$의 모든 소인수를 포함하면 $\varphi(q_0 T) = \varphi(q_0) T$이다 (직접 유도)
  - $2$-진 거듭제곱 위수 보조정리: $v \ge 2$이고 $2 \nmid u$일 때 $1 + 2^v u$를 $2^s$번 거듭제곱하는 이항전개를 통해 법 $2^{s+v}$에서의 위수가 정확히 $2^s$임을 확인한다
- **이 절을 마치면 이해 가능한 `main_proof` 범위**:
  - [`main_proof` 제3장](../../main_proof/README.md) 3.1절(2)에서 $2, 3 \mid q_0$이고 $T(s) = 3^{\lfloor \log_3 s \rfloor + 5} 2^s$일 때 왜 $f = \varphi(q_1) = \varphi(q_0) T(s)$가 성립하는지, 그리고 3.2절 정리 3.1 증명(1)에서 $g_{\mathrm{int}} = 1 + 2^v(3l_0(s)u_0)$가 법 $2^{s+v}$에서 위수 $2^s$를 갖고 $4$가 법 $3^{\lfloor \log_3 s \rfloor + 5}$에서 위수 $l_0(s)$를 갖는 이유를 완전히 이해할 수 있다.

---

## 3. 이차잉여, 르장드르 기호, 가우스의 이차상호법칙

- **도입 동기 및 직관**: 실수에서는 양수만 제곱근을 갖지만, 시계 산술(법 $d$)에서는 어떤 수가 제곱수가 되고 어떤 수가 제곱수가 되지 못할까? 더 놀라운 점은 "$p$가 법 $d$에서 제곱수인가?"라는 질문과 "$d$가 법 $p$에서 제곱수인가?"라는 두 질문이 거울처럼 연결되어 있다는 가우스의 황금 정리이다.
- **설명할 핵심 개념**:
  - 홀수 소수 $d$에 대한 **이차잉여(Quadratic residue)** 및 **르장드르 기호(Legendre symbol)** 정의($d \nmid n$일 때 법 $d$에서 제곱수와 합동이면 $+1$, 아니면 $-1$):
    $$
    \chi_K(n) := \left(\frac{n}{d}\right) = \begin{cases} 1, & d \nmid n,\; \exists x \in \mathbb{Z} \text{ s.t. } n \equiv x^2 \pmod d, \\ -1, & d \nmid n,\; \forall x \in \mathbb{Z},\; n \not\equiv x^2 \pmod d, \\ 0, & d \mid n. \end{cases}
    $$
  - 필터 연산자 $1 - \chi_K(n)$의 역할: $\chi_K(n) = 1$인 소수는 $0$으로 지워 버리고, $\chi_K(n) = -1$인 소수에는 가중치 $2$를 부여하는 선택 스위치
- **다룰 정리 및 보조정리**:
  - 오일러 판정법과 완전 곱셈성: $\left(\frac{ab}{d}\right) = \left(\frac{a}{d}\right)\left(\frac{b}{d}\right)$ (원시근 또는 오일러 판정법으로 설명)
  - **가우스의 이차상호법칙(Law of quadratic reciprocity)** (Gauss, 1801 — 증명은 [`appendix/02`](../../appendix/02_algebra_and_geometry_theorems/README.md) 연계): 서로 다른 홀수 소수 $p, d$에 대하여
    $$
    \left(\frac{p}{d}\right)\left(\frac{d}{p}\right) = (-1)^{\frac{p-1}{2}\frac{d-1}{2}}, \qquad \left(\frac{-1}{d}\right) = (-1)^{\frac{d-1}{2}}, \qquad \left(\frac{2}{d}\right) = (-1)^{\frac{d^2-1}{8}}
    $$
    및 야코비 기호(Jacobi symbol)로의 확장
- **이 절을 마치면 이해 가능한 `main_proof` 범위**:
  - [`main_proof` 제2장](../../main_proof/README.md) 2.1절의 핵심 가중치 $\lambda_{d,q}(n) = \Lambda(n)(1 - \chi_K(n))\mathbf{1}_{n \equiv 1 \pmod q}$ 정의와, [`main_proof` 제3장](../../main_proof/README.md) 3.1절(1)에서 $d \equiv 7 \pmod 8$ 및 $4p \mid d + 1$로부터 이차상호법칙을 적용해 $q_1$의 모든 소인수 $p$가 $\chi_K(p) = 1$을 만족함(따라서 $\chi_K(p) \neq 1$인 소수는 $p \ge 13$ 이상임)을 보이는 증명 줄을 완벽히 이해할 수 있다.
