# 부록 01. 해석학 및 해석적 정수론 고전 정리 (`appendix/01_analytic_theorems/`)

주증명 제1~3장과 `textbook/01~03`에서 인용되는 복소해석학·실해석학 및 고전 해석적 정수론의 기존 정리들을 출처와 함께 수록한다.

## 수록 정리 목록

- [x] [`cauchy_analyticity_and_gamma_function.md`](./cauchy_analyticity_and_gamma_function.md) — **코시 정칙함수 해석성 정리와 감마함수의 무영점성**
  - **출처**: A.-L. Cauchy (1831); B. Riemann (1851); L. Euler (1748); K. Weierstrass (1856)
  - **활용처**: [`01_complex_analysis/01`단원](../../textbook/01_complex_analysis/01_holomorphic_and_meromorphic.md), [`03`단원](../../textbook/01_complex_analysis/03_gamma_and_laplace_mellin.md), [제1장 명제 1.3](../../main_proof/01_introduction_and_main_results.md) ($\Gamma_{\mathbb{R}}(z)$의 무영점성 및 극점 판별), [제2장 정리 2.1·보조정리 2.2(2)](../../main_proof/02_analytic_reduction.md)

- [x] [`functional_equation_of_l_functions.md`](./functional_equation_of_l_functions.md) — **리만 $\zeta$-함수와 디리클레 $L$-함수의 해석적 연속 및 함수방정식**
  - **출처**: B. Riemann (1859); A. Hurwitz (1882); H. L. Montgomery & R. C. Vaughan, *Multiplicative Number Theory I* (2007)
  - **활용처**: [`02_analytic_number_theory/01`단원](../../textbook/02_analytic_number_theory/01_zeta_and_dirichlet_l_functions.md), [제1장 명제 1.3](../../main_proof/01_introduction_and_main_results.md) (우반평면 무영점성으로부터 임계선 정리 도출)

- [x] [`classical_zero_free_region.md`](./classical_zero_free_region.md) — **체비쇼프 상계, 고전적 무영점 영역 로그 도함수 경계, 정량적 타우버 정리**
  - **출처**: P. L. Chebyshev (1852); J. Hadamard (1896), C.-J. de la Vallée Poussin (1896); D. J. Newman (1980), J. Korevaar (2004); Montgomery & Vaughan (2007)
  - **활용처**: [`02_analytic_number_theory/02`단원](../../textbook/02_analytic_number_theory/02_von_mangoldt_and_abel_summation.md), [`03`단원](../../textbook/02_analytic_number_theory/03_zero_free_region_and_tauberian.md), [제2장 정리 2.1(2), 명제 2.4(1)~(2), 정리 2.5](../../main_proof/02_analytic_reduction.md), [제4장 4.3절 최종 완결 증명](../../main_proof/04_core_theorems_and_closure.md) ($L(1, \chi) \neq 0$)

- [x] [`quadratic_twist_zero_density.md`](./quadratic_twist_zero_density.md) — **이차 비틀림 $L$-함수 족에 대한 큰 체 영점 밀도 추정**
  - **출처**: M. Jutila (1981); D. R. Heath-Brown, *Acta Arith.* 72 (1995)
  - **활용처**: [`02_analytic_number_theory/04`단원](../../textbook/02_analytic_number_theory/04_landau_lemma_and_quadratic_twists.md), [제2장 보조정리 2.2(1)](../../main_proof/02_analytic_reduction.md) (유한 직사각형 영역 안에서 영점이 없는 소수 $d \equiv d_0 \pmod{q_0}$ 선택)

- [x] [`siegel_walfisz_theorem.md`](./siegel_walfisz_theorem.md) — **등차수열 속 소수에 대한 지겔-발피시 정리**
  - **출처**: C. L. Siegel (1935), A. Walfisz (1936); Montgomery & Vaughan (2007)
  - **활용처**: [제3장 정리 3.1(3)](../../main_proof/03_admissible_data_and_lattice_heights.md) (짧은 구간에서 $p \equiv 1 \pmod{q_2^2}$인 주레벨 소수 $p_0, p_1$과 레벨 소수 $N$ 존재성)

- [x] [`tonelli_and_stirling_bounds.md`](./tonelli_and_stirling_bounds.md) — **토넬리 적분-급수 교환 정리와 스털링 팩토리얼 부등식**
  - **출처**: L. Tonelli (1909); J. Stirling (1730) / H. Robbins (1955)
  - **활용처**: [`01_complex_analysis/03`단원](../../textbook/01_complex_analysis/03_gamma_and_laplace_mellin.md), [`02_analytic_number_theory/04`단원](../../textbook/02_analytic_number_theory/04_landau_lemma_and_quadratic_twists.md), [제2장 보조정리 2.2(2)](../../main_proof/02_analytic_reduction.md) (단측 란다우 보조정리 증명), 제5장 명제 5.6(2) ($\log(a!)$ 상계)
