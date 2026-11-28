# 01. 복소평면, 오일러 공식, 복소지수함수 $n^{-s}$의 기하학

> **상태**: 초안 설계 (Draft Blueprint) — 추후 본문 집필 시 아래 절별 구성을 바탕으로 동기·직관적 비유·수식 전개를 완전히 서술한다.
> **상위 목차**: [`textbook/00_bridge/`](./README.md) | **다음 단원**: [`02_modular_arithmetic_and_primes.md`](./02_modular_arithmetic_and_primes.md)

## 단원 개요

고등학교에서 허수 $i = \sqrt{-1}$을 처음 배울 때는 대개 이차방정식의 근을 구하기 위한 형식적 기호로 다룬다. 그러나 리만 가설을 이해하려면 복소수를 **평면 위의 좌표이자 회전·확대 변환으로** 바라보는 기하학적 시각이 필수적이다. 본 단원에서는 복소평면과 오일러 공식을 거쳐, 제타 함수의 각 항을 이루는 복소지수함수 $n^{-s}$가 어떻게 진폭과 회전 주파수로 분리되는지 밝힌다.

---

## 1. 복소평면과 극형식: 덧셈은 평행이동, 곱셈은 회전과 확대

- **도입 동기 및 직관**: 수직선(1차원) 위에 살던 실수에서 복소평면(2차원)으로 시야를 넓히면, $i$를 곱하는 연산이 '시계 반대 방향 $90^\circ$ 회전'이라는 명확한 기하학적 동작으로 바뀐다는 직관으로 문을 연다.
- **설명할 핵심 개념**:
  - **복소평면(Complex plane)** $\mathbb{C}$와 실수부(Real part) $\operatorname{Re}(s)$, 허수부(Imaginary part) $\operatorname{Im}(s)$
  - 수직띠와 반평면의 기하학: 우반평면 $\operatorname{Re}(s) > \frac{1}{2}$, 임계띠(Critical strip) $0 < \operatorname{Re}(s) < 1$, 임계선(Critical line) $\operatorname{Re}(s) = \frac{1}{2}$, 그리고 대칭 반사 변환 $s \mapsto 1 - s$의 중심축이 왜 $\operatorname{Re}(s) = \frac{1}{2}$인지 시각화
  - **켤레복소수(Complex conjugate)** $\bar{z} = x - iy$, **절댓값(Modulus)** $|z| = \sqrt{z\bar{z}} = \sqrt{x^2 + y^2}$, 편각(Argument) $\theta$와 극형식 $z = r(\cos\theta + i\sin\theta)$
- **다룰 정리 및 보조정리**:
  - 복소수 곱셈의 크기·켤레 보존 법칙: $|zw| = |z||w|$, $\overline{z + w} = \bar{z} + \bar{w}$, $\overline{zw} = \bar{z}\bar{w}$ (직접 계산으로 유도)
  - 복소 삼각부등식과 역삼각부등식: $|z + w| \le |z| + |w|$ 및 $|1 - z| \ge 1 - |z|$ (평면 벡터의 길이 비교로 설명)
- **이 절을 마치면 이해 가능한 `main_proof` 범위**:
  - [`main_proof` 제1장](../../main_proof/README.md) 1.1절 정리 1.1(GRH)과 정리 1.2(RH)의 진술에 등장하는 복소 영역 조건($\operatorname{Re}(s) > \frac{1}{2}$, $0 < \operatorname{Re}(s) < 1$)과, 1.2절 명제 1.3 증명에서 $s \in (0, 1)$ 대칭 반사 $\operatorname{Re}(1 - s) = 1 - \operatorname{Re}(s)$를 통해 부등식 $\operatorname{Re}(s) \le \frac{1}{2}$과 $\operatorname{Re}(s) \ge \frac{1}{2}$을 합쳐 $\operatorname{Re}(s) = \frac{1}{2}$을 얻는 기하학적 논리를 이해할 수 있다.

---

## 2. 오일러 공식과 단위원 위의 주기 운동

- **도입 동기 및 직관**: 지수함수 $e^x$의 미분 성질($\frac{d}{d\theta} e^{i\theta} = i e^{i\theta}$, 즉 위치 벡터와 속도 벡터가 항상 수직)을 통해 점이 원점에서 멀어지지 않고 단위원 $|z| = 1$ 위를 등속 원운동할 수밖에 없음을 물리적 직관으로 설명한다.
- **설명할 핵심 개념**:
  - **오일러 공식(Euler's formula)**:
    $$
    e^{i\theta} = \cos\theta + i\sin\theta, \qquad |e^{i\theta}| = 1
    $$
  - 일반 복소지수함수 $e^{x + iy} = e^x(\cos y + i\sin y)$와 크기 공식 $|e^z| = e^{\operatorname{Re}(z)}$
  - **$q$차 단위근(Root of unity)** $\zeta_q := e^{2\pi i / q}$와 단위원을 $q$등분하는 정다각형 대칭, **원시 단위근(Primitive root of unity)** 집합 $\mu_q^*$ ($\gcd(k, q) = 1$인 $\zeta_q^k$들의 모임)
- **다룰 정리 및 보조정리**:
  - 복소지수의 무영점성: 모든 $z \in \mathbb{C}$에 대해 $|e^z| = e^{\operatorname{Re}(z)} > 0$이므로 $e^z \neq 0$이다 (직접 유도)
  - 단위근의 직교 합 항등식: 정수 $m$에 대하여 $\sum_{k=0}^{q-1} \zeta_q^{mk}$는 $q \mid m$일 때 $q$이고, $q \nmid m$일 때 등비급수 공식에 의해 $0$이 된다 (직접 유도 — 푸리에 필터링의 원형)
- **이 절을 마치면 이해 가능한 `main_proof` 범위**:
  - [`main_proof` 제3장](../../main_proof/README.md) 3.1절에 등장하는 단위근 $\zeta_{q_1}$과 원시 단위근 집합 $\mu_{q_0}^*$ 기호를 읽을 수 있으며, 모든 크기 추정에서 등장하는 $\exp(\cdot)$ 상계의 양수성과 단조성을 자유롭게 다룰 수 있다.

---

## 3. 복소지수함수 $n^{-s}$의 해부: 진폭 감쇠와 로그 주파수

- **도입 동기 및 직관**: $2^{-3}$은 $\frac{1}{8}$이지만 $2^{-(1/2 + 14.1347i)}$는 대체 무슨 뜻일까? 복소수 거듭제곱 $n^{-s}$를 '진폭 막대기'와 '시계 바늘 회전'으로 쪼개어 보면, 왜 무한급수 $\sum n^{-s}$가 수렴하려면 실수부 $\operatorname{Re}(s)$가 커야 하고 영점이 생기려면 허수부 $\operatorname{Im}(s)$에 의한 회전 상쇄가 일어나야 하는지 한눈에 보인다.
- **설명할 핵심 개념**:
  - 자연수 $n \ge 1$과 복소수 $s = \sigma + it$에 대한 **복소 거듭제곱(Complex power)** 정의:
    $$
    n^{-s} := e^{-s \log n} = n^{-\sigma} e^{-it \log n}
    $$
  - 실수부 $\sigma = \operatorname{Re}(s)$에 의한 크기 결정 $|n^{-s}| = n^{-\sigma}$ 및 허수부 $t = \operatorname{Im}(s)$에 의한 로그 위상 회전 $\theta_n = -t\log n$
- **다룰 정리 및 보조정리**:
  - 국소 오일러 인자의 무영점 부등식: $|\chi(p)| \le 1$이고 $\operatorname{Re}(\rho) > 0$, $p \ge 2$일 때, 역삼각부등식에 의해
    $$
    |1 - \chi(p)p^{-\rho}| \ge 1 - |\chi(p)|p^{-\operatorname{Re}(\rho)} \ge 1 - 2^{-\operatorname{Re}(\rho)} > 0
    $$
    이므로 $1 - \chi(p)p^{-\rho} \neq 0$이다 (직접 증명)
- **이 절을 마치면 이해 가능한 `main_proof` 범위**:
  - [`main_proof` 제1장](../../main_proof/README.md) 1.2절 명제 1.3 증명 첫머리에서 비원시 지표의 국소 오일러 인자 영점이 허수축 $\operatorname{Re}(s) = 0$ 위에만 놓이는 이유와, [`main_proof` 제4장](../../main_proof/README.md) 4.3절 최종 완결 증명 마지막 줄에서 유한 곱 $\prod_{p \mid q_0, p \nmid q}(1 - \chi(p)p^{-\rho})$가 절대 $0$이 되지 않아 $L(\rho, \tilde{\chi}) \neq 0 \implies L(\rho, \chi) \neq 0$이 도출되는 과정을 완전히 이해할 수 있다.
