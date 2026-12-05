# 04. $p$-진수, 아델 높이, 그리고 비틀린 격자 곱 공식 (`textbook/04_padic_and_adelic_heights/`)

## 왜 이 파트를 배우는가?

$0$이 아닌 정수 $n$은 절댓값 $|n| \ge 1$보다 작아질 수 없다. 이 기본 성질은 유리수체 $\mathbb{Q}^\times$에서 복소수 절댓값 $|\cdot|$과 모든 소수 $p$에서의 $p$-진 절댓값 $|\cdot|_p$를 묶는 **유리수 곱 공식(Product formula)**

$$
\log |q| + \sum_{p} \log |q|_p = 0
$$

으로 확장된다. 즉, $0$이 아닌 유리수 $q$가 여러 소수 $p$의 거듭제곱으로 나누어떨어져 $p$-진 크기 $|q|_p$들이 작아졌다면, 합이 $0$을 유지하기 위해 보통의 절댓값 $|q|$는 그만큼 커져야 한다.

주증명 [제3장 3.3절](../../main_proof/03_admissible_data_and_lattice_heights.md)은 이 원리를 복소 내적공간 $V$ 위의 **비틀린 격자($T$-twisted lattice)** 와 그람 행렬식 $\mathrm{Gram}(\xi)$으로 일반화하여 **비틀린 격자 곱 공식(정리 3.4)** 을 세운다. 이 파트를 마치면 주증명 제3장 3.3절의 모든 정의와 정리(명제 3.2, 명제 3.3, 정리 3.4)를 자력으로 완독할 수 있으며, 제7장 7.4절(정리 C 증명)의 마감 구조를 이해할 수 있다.

---

## 연결 관계

- **선수 지식**: [`00_bridge/`](../00_bridge/README.md) ([`03`단원](../00_bridge/03_sets_groups_rings_fields.md), [`04`단원](../00_bridge/04_linear_algebra_and_hermitian_spaces.md)), [`03_algebraic_number_theory/`](../03_algebraic_number_theory/README.md)
- **다음 단계**: [`05_unitary_modular_forms_overview/`](../05_unitary_modular_forms_overview/README.md)
- **직결되는 주증명**: [`main_proof` 제3장 (3.3절)](../../main_proof/03_admissible_data_and_lattice_heights.md)
- **연계 부록**: [`appendix/02_algebra_and_geometry_theorems/`](../../appendix/02_algebra_and_geometry_theorems/README.md) ([아다마르·피셔 부등식](../../appendix/02_algebra_and_geometry_theorems/hadamard_and_fischer_inequalities.md), [스미스 표준형·나카야마 보조정리](../../appendix/02_algebra_and_geometry_theorems/smith_normal_form_and_nakayama.md))

---

## 세부 단원 목록

- [x] [`01_padic_numbers_and_valuations.md`](./01_padic_numbers_and_valuations.md) — **수를 재는 새로운 자: $p$-진 부치, $\overline{\mathbb{Q}}_\ell$, 그리고 유리수 곱 공식**
  - 두 수의 차가 소수 $p$의 높은 거듭제곱으로 나누어떨어질수록 가깝게 재는 $p$-진 부치 $v_p(x)$와 $p$-진 절댓값 $|x|_p = p^{-v_p(x)}$, 덧셈에서 최댓값을 넘지 않는 초거리 삼각부등식 $\|x + y\|_\iota \le \max(\|x\|_\iota, \|y\|_\iota)$과 $\mathcal{O}_\iota$-성분 행렬식 상계, 그리고 르장드르의 팩토리얼 부치 공식 $v_p(m!) = \frac{m - s_p(m)}{p - 1}$을 유도한다. 이어서 체 동형사상 $\iota : \mathbb{C} \xrightarrow{\sim} \overline{\mathbb{Q}}_\ell$ 및 부치환 $\mathcal{O}_\iota$의 성질과 유리수 로그 곱 공식, 유계 $\iota$-노름 대수성 판정 및 체 노름 투영 부등식을 증명한다.

- [x] [`02_modules_colength_and_smith_form.md`](./02_modules_colength_and_smith_form.md) — **가군의 공길이(Colength) 미적분과 스미스 표준형**
  - 가환환 $O$ 위의 가군(Module) 개념을 소개하고, 부치 값들이 조밀한 $\mathcal{O}_\iota$ 위에서도 부분가군 $N \subseteq M$의 상대적 크기를 행렬식의 약수 관계로 측정하는 **공길이 가분성(Colength divisibility)** 과 연산 법칙(단조성, 추이성, 당김·밀어내기, 합성 덧셈성 — 명제 3.2(1)–(2))을 증명한다. 이어서 부치 정역 위의 최대 주 아이디얼 피벗 소거와 스미스 표준형([`appendix/02` 스미스 표준형 문서](../../appendix/02_algebra_and_geometry_theorems/smith_normal_form_and_nakayama.md) 연계)을 통해 이산부치환(DVR) 가군 길이 상계 $\ell_O(M/(M \cap N)) \le v(z)$(명제 3.2(3))를 유도한다.

- [x] [`03_adelic_heights_and_twisted_lattices.md`](./03_adelic_heights_and_twisted_lattices.md) — **아델 높이($\mathrm{ht}$), 공부피($\mathrm{cov}$), 그리고 비틀린 격자 곱 공식**
  - 복소수 가족 $\alpha = (\alpha_\iota)_{\iota \mid \ell}$를 공통 비영 승수 $\eta \in \mathbb{C}^\times$로 묶어 측정하는 아델 높이 $\mathrm{ht}(\alpha) \le H$의 정의, 음수 높이의 원리, 덧셈 법칙 및 곱 공식 하계(명제 3.3(1))를 다룬다. 이어서 자리마다 허용 비틀림 사상 $\Theta_{\xi_\iota}$를 적용하는 **$T$-비틀린 격자** 의 공리계와 아다마르·피셔 공부피 상계(명제 3.3(2))를 결합하여, **비틀린 격자 곱 공식** $0 \le c + 2\delta + n'(b_{\mathrm{short}} + b_{\mathrm{denom}}) + b_{\mathrm{vol}}$(정리 3.4)의 3단계 증명을 완성한다.
