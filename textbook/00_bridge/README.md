# 00. 고교 수학에서 대학 수학으로 (`textbook/00_bridge/`)

## 왜 이 파트를 배우는가?

고등학교 이과 수학에서는 실수 함수의 미적분, 평면·공간 벡터, 기초적인 복소수 사칙연산을 다룬다. 반면 리만 가설의 무대는 **복소평면 전체에서 움직이는 지수함수** $n^{-s}$, **나머지 연산이 지배하는 유한 세계**($\mathbb{Z}/q\mathbb{Z}$), 그리고 **$n$차원 복소 공간에서의 부피(행렬식)** 위에서 펼쳐진다.

이 파트는 고등학교 수학의 익숙한 감각을 발판 삼아, 본격적인 순수수학(복소해석학·정수론·추상대수)으로 건너가기 위한 네 개의 튼튼한 징검다리를 놓는다. 이공계 학부 기초(미적분학·선형대수학)를 이미 접한 독자라면 [`02`단원](./02_modular_arithmetic_and_primes.md)(합동식과 르장드르 기호)과 [`04`단원](./04_linear_algebra_and_hermitian_spaces.md) 후반부(에르미트 형식과 아다마르·피셔 부등식)만 빠르게 훑고 [`01_complex_analysis/`](../01_complex_analysis/README.md)로 넘어가도 좋다.

---

## 연결 관계

- **선수 지식**: 대한민국 이과 고등학교 수학 (지수·로그, 삼각함수, 미적분 기초, 벡터 내적, 복소수 $a + bi$)
- **다음 단계**: [`01_complex_analysis/`](../01_complex_analysis/README.md)
- **직결되는 주증명**: 전 장([`main_proof` 1장~7장](../../main_proof/README.md))의 기초 연산과 기호 체계

---

## 세부 단원 목록

- [x] [`01_complex_plane_and_euler.md`](./01_complex_plane_and_euler.md) — **복소평면, 오일러 공식, 복소지수함수 $n^{-s}$의 기하학**
  - 복소수를 평면 위의 점과 회전·확대 연산으로 바라보는 관점, 오일러 공식(Euler's formula) $e^{i\theta} = \cos\theta + i\sin\theta$, 복소수 거듭제곱 $n^{-s} = n^{-\sigma} e^{-it\log n}$에서 실수부 $\sigma = \operatorname{Re}(s)$가 **크기(진폭 감쇠)를**, 허수부 $t = \operatorname{Im}(s)$가 **회전 주파수(위상)를** 담당하는 원리와 국소 오일러 인자의 무영점 부등식을 설명한다.

- [x] [`02_modular_arithmetic_and_primes.md`](./02_modular_arithmetic_and_primes.md) — **합동식, 기약잉여계, 르장드르 기호와 이차상호법칙**
  - 시계 산술로서의 합동식 $a \equiv b \pmod q$, 최대공약수와 베주 항등식, 중국인의 나머지 정리, 곱셈 역원을 갖는 수들의 모임 $(\mathbb{Z}/q\mathbb{Z})^\times$와 오일러 피 함수(Euler's totient function) $\varphi(q)$, 소수 거듭제곱 위수 리프팅, 제곱수 나머지를 판별하는 르장드르 기호(Legendre symbol) $\chi_K(n) = \left(\frac{n}{d}\right)$와 가우스의 이차상호법칙(Quadratic reciprocity, 증명 해설은 [`appendix/02` 이차상호법칙 문서](../../appendix/02_algebra_and_geometry_theorems/quadratic_reciprocity_and_two_squares.md) 연계)을 다룬다.

- [x] [`03_sets_groups_rings_fields.md`](./03_sets_groups_rings_fields.md) — **현대대수 최소 생존 키트: 군, 환, 체, 준동형사상**
  - 추상대수학의 용어 장벽을 허물기 위해 대칭성과 연산 규칙을 추상화한 군(Group), 덧셈과 곱셈이 있는 환(Ring)과 아이디얼(Ideal), 나눗셈까지 자유로운 체(Field)와 복소 자기동형군 $\operatorname{Aut}(\mathbb{C})$, 군환의 중심 멱등원(Central idempotent) $e_0$를 구체적인 예시로 소개한다. 아울러 준동형사상(Homomorphism)과 비둘기집 원리(Pigeonhole principle), 그리고 진법 전개를 이용한 구면 베렌트(Behrend) 희소 집합 구성을 함께 익힌다.

- [x] [`04_linear_algebra_and_hermitian_spaces.md`](./04_linear_algebra_and_hermitian_spaces.md) — **선형대수학 핵심과 복소 에르미트 공간·행렬식 부등식**
  - 기저(Basis)와 차원($\dim$), 선형독립과 생성($\operatorname{span}$), 여차원과 연산자 곱의 핵 차원 부등식, 평행육면체 부피로서의 행렬식($\det$)을 복습한다. 이어서 복소 벡터공간의 내적인 에르미트 형식(Hermitian form) $\langle u, v \rangle = u^* G v$, 정부호(Definite)와 부정부호(Indefinite) 공간의 차이, 그람 행렬식(Gram determinant) $\det(\langle w_i, w_k \rangle)$, 그리고 주증명 3~4장에서 결정적으로 쓰이는 아다마르 부등식(Hadamard's inequality)과 피셔 블록 부등식(Fischer's inequality, [`appendix/02` 아다마르·피셔 부등식 문서](../../appendix/02_algebra_and_geometry_theorems/hadamard_and_fischer_inequalities.md) 연계)을 다룬다.
