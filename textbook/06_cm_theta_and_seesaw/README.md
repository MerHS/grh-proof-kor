# 06. CM 형식군, 시소 쌍대성, 헤케 초등인자 (`textbook/06_cm_theta_and_seesaw/`)

## 왜 이 파트를 배우는가?

이 파트는 **제5장(정리 A의 증명)이라는** 첫 번째 거대 기둥을 정복하기 위한 심화 교과서이다. 정리 A는 원천 공간 $V_X^{\mathrm{ram}}$의 짧고 적분적인 형식들을 푸앵카레 사상 $\mathcal{P}_s$로 보내면, 목표 비틀린 격자에 거의 적분적으로 안착하면서도 복소수 노름이 $\exp(\mathcal{M} - m\cdot\mathrm{rem} + \mathcal{L})$ 이하로 아주 작아진다는 놀라운 상계를 주장한다.

어떻게 보형 형식의 변환에서 갑자기 **소수 거듭제곱 합** $\Lambda_K(p^e)$가 튀어나와 노름을 깎아 주는 것일까? 비밀은 복소곱셈(CM)을 갖는 타원곡선의 세타 함수 $\theta(z)$가 비분해 소수 $p$에서 만족하는 **프로베니우스 합동** $\theta(\pi_p z) \equiv \theta(z)^{q_p} \pmod{\pi_p}$에 있다. 이 합동식 때문에 고계 미분(테일러 제트) 계수들이 높은 거듭제곱의 $p$로 저절로 나누어떨어지며($p$-진 이득 $\gamma_p$), 역이득 인자 $c_B = \prod \ell^{-g_\ell}$를 곱해 그 가분성을 퍼내면 복소수 크기가 정확히 $-m\cdot\mathrm{rem}$만큼 줄어드는 것이다.

---

## 연결 관계

- **선수 지식**: [`03_algebraic_number_theory/`](../03_algebraic_number_theory/README.md) ~ [`05_unitary_modular_forms_overview/`](../05_unitary_modular_forms_overview/README.md)
- **직결되는 주증명**: [`main_proof` 제5장 (정리 A의 증명)](../../main_proof/README.md)
- **연계 부록**: [`appendix/02_algebra_and_geometry_theorems/`](../../appendix/02_algebra_and_geometry_theorems/README.md), [`appendix/03_automorphic_and_theta_theorems/`](../../appendix/03_automorphic_and_theta_theorems/README.md)

---

## 세부 단원 목록 (초안 작성 완료 · 본문 집필 예정)

- [ ] [`01_cm_elliptic_curves_and_formal_groups.md`](./01_cm_elliptic_curves_and_formal_groups.md) — **CM 타원곡선, 형식군 프로베니우스 합동, 차울라-셀베르그 주기 $\Omega$**
  - 복소평면을 격자로 접어 만든 도넛인 타원곡선(Elliptic curve)과 바이어슈트라스 $\wp$ 함수, 허수 이차체 $K$에 의한 복소곱셈(Complex Multiplication, CM)과 원점 근처의 테일러 급수 군 법칙인 형식군(Formal group)을 소개한다. 비활성·분기 소수에서 프로베니우스 사상이 만드는 세타 함수 합동과 카츠(Katz) 미분 가분성 원리, 차울라-셀베르그 주기 공식(Chowla–Selberg formula, [`appendix/03`](../../appendix/03_automorphic_and_theta_theorems/README.md) 연계)이 왜 해석적 상수 $\gamma - \operatorname{Re}\frac{L'}{L}(1, \chi_K)$를 주기 $\Omega$ 속에 정확히 심어 놓는지 밝힌다.

- [ ] [`02_weil_representation_and_seesaw.md`](./02_weil_representation_and_seesaw.md) — **바일 표현과 쿠들라의 반복 시소 항등식(Iterated Seesaw Identity)**
  - 슈뢰딩거-바일 표현(Weil representation)과 세타 커널의 기본 작동 원리를 다룬다. 다루기 까다로운 부정부호 사슬 위의 리프트 $\Theta_\vartheta(\mathcal{P}\varphi)$를, 쌍대군 적분의 순서를 시소처럼 맞바꾸는 쿠들라의 **시소 쌍대성(Seesaw duality, 1984)을** $m$번 반복 적용하여 순수하게 유한 합으로 계산 가능한 완전 정부호 사슬 리프트 $\widetilde{\Theta}_{\vartheta,\Psi}(\varphi)$로 바꾸는 정리 5.3의 기하학을 해설한다.

- [ ] [`03_hecke_operators_and_stepanov_schur.md`](./03_hecke_operators_and_stepanov_schur.md) — **유한체 슈어-바일 쌍대성, 스테파노프 보조정리, 헤케 연산자 초등인자**
  - 작은 예외적 소수(Exceptional primes)에서 발생하는 자리 충돌 손실을 메우기 위해 도입되는 척도화된 헤케 연산자(Scaled Hecke operator) $Y$를 이해한다. 영 다이어그램(Young diagram)과 슈어 대수(Schur algebra), 유한체 곡선 위의 점 개수를 다항식 차수로 제한하는 **스테파노프 보조정리(Stepanov's lemma)** ([`appendix/02`](../../appendix/02_algebra_and_geometry_theorems/README.md) 연계), 피에리 원뿔(Pieri cone) 부피 계산과 나카야마 보조정리가 어떻게 $Y^m$의 공길이 손실을 $\mathcal{E}$ 안으로 묶어 두는지(정리 5.4~5.5) 따라간다.
