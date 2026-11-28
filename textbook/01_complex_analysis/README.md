# 01. 복소해석학 입문 (`textbook/01_complex_analysis/`)

## 왜 이 파트를 배우는가?

실수 위에서 미분가능한 함수는 그래프가 꺾이지만 않으면 얼마든지 제멋대로 휘어질 수 있다. 그러나 복소평면의 모든 방향에서 미분가능한 **정칙함수(Holomorphic function)는** 놀라울 만큼 단단한 강성(Rigidity)을 지녀서, 작은 영역에서의 값만 알아도 정의역 너머 전체 평면으로 유일하게 확장된다.

더욱이 리만 가설이 묻는 "함수가 언제 $0$이 되는가(영점)"라는 질문은, 복소해석학의 **로그 도함수(Logarithmic derivative)** $f'(s)/f(s)$를 취하는 순간 "함수가 언제 무한대로 솟구치는가(단순극점)"로 바뀌며, 그 솟구치는 세기인 **유수(Residue)가** 정확히 영점의 개수(중복도)를 세어 준다. 주증명 1장과 2장의 모든 수식은 이 원리 위에서 작동한다.

---

## 연결 관계

- **선수 지식**: [`00_bridge/`](../00_bridge/README.md) ([`01`단원](../00_bridge/01_complex_plane_and_euler.md) 필수)
- **다음 단계**: [`02_analytic_number_theory/`](../02_analytic_number_theory/README.md)
- **직결되는 주증명**: [`main_proof` 제1장·제2장](../../main_proof/README.md)

---

## 세부 단원 목록 (초안 작성 완료 · 본문 집필 예정)

- [ ] [`01_holomorphic_and_meromorphic.md`](./01_holomorphic_and_meromorphic.md) — **복소미분, 정칙함수, 해석적 연속과 유리형 함수**
  - 복소미분의 엄격한 조건과 정칙함수(Holomorphic function)의 항등 정리(실수 직선 위에서 실수값을 가지면 주변 거동이 고정되는 원리 — 정리 2.1(2)에 직접 활용), 급수가 수렴하지 않는 영역 너머로 함수를 유일하게 이어 붙이는 해석적 연속(Analytic continuation), 고립된 극점(Pole)만을 허용하는 유리형 함수(Meromorphic function)와 제거가능 특이점(Removable singularity)을 설명한다.

- [ ] [`02_residues_and_log_derivative.md`](./02_residues_and_log_derivative.md) — **영점의 위수, 로그 도함수, 그리고 유수(Residue)**
  - 해석함수 $f(z)$가 점 $\rho$에서 위수(Order of vanishing) $m = \operatorname{ord}_\rho f$를 가질 때, 로그 도함수 $\frac{f'(z)}{f(z)}$가 왜 $\rho$에서 유수 $m$인 단순극점(Simple pole)을 갖는지 직관과 테일러 전개로 유도한다. 극한 공식 $\lim_{z \to \rho} (z - \rho)g(z)$로 영점의 존재 여부를 판독하는 정리 2.1(3)의 핵심 도구를 완전히 익힌다.

- [ ] [`03_gamma_and_laplace_mellin.md`](./03_gamma_and_laplace_mellin.md) — **감마함수와 라플라스·멜린 변환**
  - 팩토리얼 $n!$을 복소평면으로 확장한 감마함수(Gamma function) $\Gamma(s)$와 완비 인자 $\Gamma_{\mathbb{R}}(s) = \pi^{-s/2}\Gamma(s/2)$가 왜 영점을 갖지 않고 음의 짝수 정수에서만 극점을 갖는지(명제 1.3의 핵심) 살펴본다. 또한 실수 변수 함수 $f(v)$를 복소함수 $g(s) = \int_0^\infty f(v)e^{(1-s)v}\,dv$로 바꾸는 이동 라플라스 변환(Shifted Laplace transform) / 멜린 변환(Mellin transform)과 수렴횡좌표(Abscissa of convergence) $\sigma_c$의 의미를 다룬다.
