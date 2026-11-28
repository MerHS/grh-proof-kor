# 04. $p$-진수, 아델 높이, 그리고 비틀린 격자 곱 공식 (`textbook/04_padic_and_adelic_heights/`)

## 왜 이 파트를 배우는가?

$0$이 아닌 정수 $n$은 절댓값 $|n| \ge 1$보다 작아질 수 없다. 이 지극히 당연해 보이는 사실 하나가 유리수 $\mathbb{Q}^\times$에서는 **곱 공식(Product formula)**

$$
\log |q| + \sum_{p} \log |q|_p = 0
$$

으로 정교화된다. 즉, 어떤 $0$이 아닌 수 $q$가 수많은 소수 $p$들로 거듭 나누어떨어져 $p$-진 크기 $|q|_p$들이 작아졌다면, 그 대가로 보통의 복소수 크기 $|q|$는 반드시 그만큼 커져야만 한다.

본 증명의 제3.3절은 이 단순하고도 절대적인 법칙을 복소 내적공간 $V$ 위의 **비틀린 격자(Twisted lattice)와** 그람 행렬식 $\operatorname{Gram}(\xi)$으로 확장하여 **비틀린 격자 곱 공식(정리 3.4)을** 세운다. 이것이 바로 제4장에서 소수 오차항의 성장을 가로막는 디오판토스 장벽의 본체이다.

---

## 연결 관계

- **선수 지식**: [`00_bridge/`](../00_bridge/README.md) ([`03`단원](../00_bridge/03_sets_groups_rings_fields.md), [`04`단원](../00_bridge/04_linear_algebra_and_hermitian_spaces.md)), [`03_algebraic_number_theory/`](../03_algebraic_number_theory/README.md)
- **다음 단계**: [`05_unitary_modular_forms_overview/`](../05_unitary_modular_forms_overview/README.md)
- **직결되는 주증명**: [`main_proof` 제3장 (3.3절)](../../main_proof/README.md)
- **연계 부록**: [`appendix/02_algebra_and_geometry_theorems/`](../../appendix/02_algebra_and_geometry_theorems/README.md)

---

## 세부 단원 목록 (초안 작성 완료 · 본문 집필 예정)

- [ ] [`01_padic_numbers_and_valuations.md`](./01_padic_numbers_and_valuations.md) — **수를 재는 새로운 자: $p$-진 부치, $\overline{\mathbb{Q}}_\ell$, 그리고 유리수 곱 공식**
  - 두 수의 차가 소수 $p$의 높은 거듭제곱으로 나누어떨어질수록 '가깝다'고 재는 $p$-진 부치(Valuation) $v_p(x)$와 $p$-진 절댓값 $|x|_p = p^{-v_p(x)}$, 덧셈이 최댓값을 넘지 않는 초거리 삼각부등식(Ultrametric triangle inequality) $\|x + y\|_\iota \le \max(\|x\|_\iota, \|y\|_\iota)$을 직관적으로 소개한다. 복소수체 $\mathbb{C}$와 대수적 폐포 $\overline{\mathbb{Q}}_\ell$ 사이의 체 동형사상 $\iota : \mathbb{C} \xrightarrow{\sim} \overline{\mathbb{Q}}_\ell$ 및 부치환 $\mathcal{O}_\iota$의 역할과 유리수 곱 공식을 다룬다.

- [ ] [`02_modules_colength_and_smith_form.md`](./02_modules_colength_and_smith_form.md) — **가군의 공길이(Colength) 미적분과 스미스 표준형**
  - 체(Field) 대신 환(Ring) $O$를 스칼라로 쓰는 가군(Module)과 격자(Lattice)의 개념, 부분가군 $N \subseteq M$이 얼마나 작은지 행렬식의 약수 관계로 측정하는 **공길이 가분성(Colength divisibility)** 정의(명제 3.2)를 해설한다. 이산부치환(DVR) 위에서 행렬을 대각화하는 스미스 표준형(Smith normal form, [`appendix/02`](../../appendix/02_algebra_and_geometry_theorems/README.md) 연계)이 왜 공길이와 가군 길이를 연결하는지 살펴본다.

- [ ] [`03_adelic_heights_and_twisted_lattices.md`](./03_adelic_heights_and_twisted_lattices.md) — **아델 높이($\mathrm{ht}$), 공부피($\mathrm{cov}$), 비틀린 격자 곱 공식**
  - 모든 $\ell$-진 자리 $\iota \mid \ell$와 복소 자기동형사상 $\sigma \in \operatorname{Aut}(\mathbb{C})$를 공통 승수 $\eta \in \mathbb{C}^\times$로 묶어 측정하는 아델 높이(Adelic height) $\mathrm{ht}(\alpha) \le H$의 정의와 덧셈 법칙(명제 3.3)을 차근차근 뜯어본다. 이어서 왜 하나의 고정된 격자 대신 소수 $\ell$마다 허용 가능한 비틀림 사상 $\Theta_\xi$를 갈아끼우는 **비틀린 격자($T$-twisted lattice)를** 도입하는지, 그리고 공부피 $\mathrm{cov}(y)$, 지표 $\mathrm{ind}(y)$, 부피 비 $Z(1)/Z(\xi_\iota)$가 어떻게 $0 \le c + 2\delta + n'(b_{\mathrm{short}} + b_{\mathrm{denom}}) + b_{\mathrm{vol}}$이라는 하나의 부등식(정리 3.4)으로 합쳐지는지 완벽히 이해한다.
