# 부록 02. 대수학, 선형대수, 수의 기하학, 조합론 정리 (`appendix/02_algebra_and_geometry_theorems/`)

주증명 제3, 5, 6, 7장과 교과서 전반에서 사용되는 대수학·행렬 부등식·수의 기하학·조합최적화 분야의 기존 정리들을 출처와 함께 수록한다.

## 수록 예정 정리 목록

- [x] [`quadratic_reciprocity_and_two_squares.md`](./quadratic_reciprocity_and_two_squares.md) — **가우스의 이차상호법칙과 페르마의 두 제곱수 합 정리**
  - **출처**: P. de Fermat / L. Euler (1754); C. F. Gauss, *Disquisitiones Arithmeticae* (1801); G. Eisenstein (1844)
  - **활용처**: [`00_bridge/02`단원](../../textbook/00_bridge/02_modular_arithmetic_and_primes.md), [`03_algebraic_number_theory/02`단원](../../textbook/03_algebraic_number_theory/02_ideals_splitting_and_class_group.md), [제3장 3.1절](../../main_proof/03_admissible_data_and_lattice_heights.md) ($q_1$의 소인수들이 $K$에서 완전분해됨을 확인), [정리 3.1(3)](../../main_proof/03_admissible_data_and_lattice_heights.md) ($N = a_0^2 + b_0^2 = \pi_N \bar{\pi}_N$)

- [x] [`dedekind_domains_and_class_group_finiteness.md`](./dedekind_domains_and_class_group_finiteness.md) — **원분 다항식의 기약성, 데데킨트 정역의 소수 분해, 아이디얼 유군의 유한성**
  - **출처**: C. F. Gauss (1801), L. Kronecker (1854), R. Dedekind (1857, 1871, 1878); H. Minkowski, *Geometrie der Zahlen* (1896)
  - **활용처**: [`03_algebraic_number_theory/01`~`02`단원](../../textbook/03_algebraic_number_theory/README.md), [제3장 3.1절(2)](../../main_proof/03_admissible_data_and_lattice_heights.md) ($\Phi_{q_1}$의 기약성 및 $\mathrm{rd}_E$), [정리 3.1(3)](../../main_proof/03_admissible_data_and_lattice_heights.md) ($\mathrm{Cl}(\mathcal{O}_K)$ 유군 비둘기집 구성), 제5장 5.1절 ($\mathfrak{D}_{E/K} = (\Phi'_{q_1}(\zeta_{q_1}))$)

- [x] [`hadamard_and_fischer_inequalities.md`](./hadamard_and_fischer_inequalities.md) — **아다마르 행렬식 부등식, 피셔 블록 부등식, 외거듭제곱 코시-슈바르츠**
  - **출처**: J. Hadamard (1893); E. Fischer (1908)
  - **활용처**: [`00_bridge/04`단원](../../textbook/00_bridge/04_linear_algebra_and_hermitian_spaces.md), [제3장 명제 3.3(2), 정리 3.4](../../main_proof/03_admissible_data_and_lattice_heights.md), [제4장 정리 4.2(4)](../../main_proof/04_core_theorems_and_closure.md) (짧은 벡터들의 공부피 상계)

- [x] [`smith_normal_form_and_nakayama.md`](./smith_normal_form_and_nakayama.md) — **부치환 위의 스미스 표준형, 나카야마 보조정리, 아미츠르 항등식과 피팅 아이디얼**
  - **출처**: H. J. S. Smith (1861); T. Nakayama (1951); H. Fitting (1936); S. A. Amitsur (1980)
  - **활용처**: [제3장 명제 3.2(3)](../../main_proof/03_admissible_data_and_lattice_heights.md), 제5장 정리 5.4(1), 제7장 정리 7.4(1)

- [x] [`behrend_ap_free_construction.md`](./behrend_ap_free_construction.md) — **베렌트의 3항 등차수열 회피 구면 집합 구성**
  - **출처**: F. A. Behrend, *Proc. Nat. Acad. Sci. U.S.A.* 32 (1946), 331–332
  - **활용처**: [제3장 정리 3.1(1)](../../main_proof/03_admissible_data_and_lattice_heights.md) (희소 부분집합 $\Phi_b$ 구성, 이후 제5장 12-복사본 평가와 제7장 키신 가군 결함 제어에 재사용)

- [ ] `stepanov_lemma_and_schur_weyl.md` — **유한체 곡선에 대한 스테파노프 보조정리와 표수 $p$ 슈어-바일 쌍대성**
  - **출처**: S. A. Stepanov (1969), E. Bombieri, *Sém. Bourbaki* Exp. 430 (1973); J. A. Green (1980), D. Benson & S. Doty (2009)
  - **활용처**: 제5장 정리 5.4(1) (가장자리 헤케 연산자의 초등인자 경계)

- [ ] `bombieri_vaaler_siegel_lemma.md` — **수체 위의 정량적 봄비에리-발러 지겔 보조정리**
  - **출처**: E. Bombieri & J. Vaaler, *Invent. Math.* 73 (1983), 11–32
  - **활용처**: 제6장 명제 6.4(2) (비-열린 세포 퇴화 나머지항의 기하학적 억제)

- [ ] `wolsey_submodular_greedy.md` — **열모듈러 집합 덮개 문제에 대한 볼시의 탐욕 알고리즘 분석**
  - **출처**: L. A. Wolsey, *Combinatorica* 2 (1982), 385–393
  - **활용처**: 제6.5절 정리 B의 완결 증명 (소수의 평행이동 집합 $S \subset \mathfrak{G}$ 선택)
