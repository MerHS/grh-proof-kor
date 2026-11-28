# 07. 이산 계열 표현, 대각합 공식, 그리고 대역 큰 체 (`textbook/07_spectral_and_large_sieve/`)

## 왜 이 파트를 배우는가?

이 파트는 **제6장(정리 B의 증명)이라는** 두 번째 기둥을 이해하기 위한 심화 교과서이다. 정리 A가 푸앵카레 사상 $\mathcal{P}_s$로 보낸 벡터 하나하나가 '짧고 적분적'임을 보장했다면, 정리 B는 **적은 개수의 군 원소 $s \in S \subset \mathfrak{G}$로 평행이동시킨 상(Image)들을 합치기만 해도 목표 공간 $V_Y$ 전체 차원 $d_T$의 $(1 - 4/b^2)$ 이상을 빈틈없이 채운다는** 사실을 보장한다.

만약 치역들이 한쪽 구석의 저차원 부분공간에만 겹쳐서 몰려 있다면 제4장의 행렬식 논법은 작동할 수 없다. 치역들이 골고루 퍼져 있음을 증명하기 위해 해석적 정수론과 보형 표현론의 강력한 무기인 **이차 모멘트(Second moment) 방법과** **대역 큰 체(Global Large Sieve)가** 동원된다. 평균 에너지(1차 모멘트)에 비해 겹침 에너지(2차 모멘트 $\sum_{s \in \mathfrak{G}} \|P^* s P\|_{\mathrm{HS}}^2$)가 최소 이론치에 가깝다는 것을 보이면, 코시-슈바르츠 부등식과 탐욕 알고리즘에 의해 벡터들이 공간 전체로 고르게 퍼져 나갈 수밖에 없기 때문이다.

---

## 연결 관계

- **선수 지식**: [`00_bridge/04`단원](../00_bridge/04_linear_algebra_and_hermitian_spaces.md), [`03_algebraic_number_theory/`](../03_algebraic_number_theory/README.md) ~ [`05_unitary_modular_forms_overview/`](../05_unitary_modular_forms_overview/README.md)
- **직결되는 주증명**: [`main_proof` 제6장 (정리 B의 증명)](../../main_proof/README.md)
- **연계 부록**: [`appendix/02_algebra_and_geometry_theorems/`](../../appendix/02_algebra_and_geometry_theorems/README.md), [`appendix/03_automorphic_and_theta_theorems/`](../../appendix/03_automorphic_and_theta_theorems/README.md)

---

## 세부 단원 목록 (초안 작성 완료 · 본문 집필 예정)

- [ ] [`01_trace_formula_and_multiplicity.md`](./01_trace_formula_and_multiplicity.md) — **그린 커스피달 지표와 단순 아서-셀베르그 대각합 공식**
  - 유한 일반선형군 $GL_r(\mathbb{F}_q)$의 그린(Green, 1955) 커스피달 지표가 만드는 좋은 형식 멱등원 $e_0$의 역할을 알아본다. 스펙트럼 쪽의 대각합(Trace)과 기하학 쪽의 궤도 적분을 등치시키는 **단순 아서-셀베르그 대각합 공식(Simple Arthur–Selberg trace formula)** ([`appendix/03`](../../appendix/03_automorphic_and_theta_theorems/README.md) 연계)을 통해, 부정부호 공간 $Y_0$ 위의 목표 공간 $V_Y$와 완전 정부호 공간 $W_m$ 위의 좋은 형식 공간이 정확히 같은 차원 $d_T \le |\mathfrak{G}|\cdot\mathrm{deg}\cdot\mathrm{mass}_r$을 가짐(명제 6.1)을 이해한다.

- [ ] [`02_discrete_series_and_bessel_periods.md`](./02_discrete_series_and_bessel_periods.md) — **이산 계열 표현의 비콤팩트 감쇠와 절단 베셀 커널**
  - 부정부호 실수 유니타리 군 $U(k+\varrho, \varrho+1)$ 위의 하루시-찬드라 / 플렌스테드-옌센 이산 계열(Discrete series, [`appendix/03`](../../appendix/03_automorphic_and_theta_theorems/README.md) 연계) 행렬 계수가 큰 스펙트럼 간극 $\Delta = 2r^8$ 덕분에 비콤팩트 방향에서 얼마나 빠르게 감쇠하는지 살펴본다. 이를 반경 $R_{\mathrm{cut}}$에서 매끄럽게 잘라내어 합동 푸앵카레 급수를 만드는 절단 베셀 커널(Truncated Bessel kernel, 명제 6.2)의 원리를 해설한다.

- [ ] [`03_petersson_siegel_and_large_sieve.md`](./03_petersson_siegel_and_large_sieve.md) — **페테르손 전개, 지겔 보조정리, 클루스터만-푸아송 대역 큰 체**
  - 이차 모멘트 $\|P^* s P\|_{\mathrm{HS}}^2$를 기하학적 행렬 원소 $\gamma$들의 진폭 합으로 펼치는 페테르손 전개(정리 6.3)에서 항들을 주대각선 격인 스칼라 베셀 핵($j=0$), 퇴화 세포($1 \le j \le \varrho$), 열린 세포($j = \varrho+1$)로 분류한다. 퇴화 세포는 수체 위의 봄비에리-발러 지겔 보조정리(Bombieri–Vaaler Siegel's lemma, [`appendix/02`](../../appendix/02_algebra_and_geometry_theorems/README.md) 연계)로 억제하고, 열린 세포는 유한 자리의 클루스터만 합(Kloosterman sum)과 무한 자리의 실수 체를 아다마르 곱과 푸아송 합 공식·바일-지겔 질량 공식으로 결합한 **대역 큰 체(정리 6.5)로** 정밀하게 제압한다.

- [ ] [`04_dispersion_and_submodular_greedy.md`](./04_dispersion_and_submodular_greedy.md) — **힐베르트-슈미트 분산 부등식과 열모듈러 탐욕 덮개 알고리즘**
  - 행렬의 내적인 힐베르트-슈미트 노름(Hilbert–Schmidt norm) $\|A\|_{\mathrm{HS}}^2 = \operatorname{Tr}(A^* A)$ 위에서 코시-슈바르츠 부등식을 적용하면 왜 기하 상수 $\mathrm{deg}\cdot\mathrm{mass}_r$이 깔끔하게 약분되고 분산 부등식(명제 6.6)이 나오는지 확인한다. 마지막으로 조합최적화의 고전인 볼시(Wolsey, 1982, [`appendix/02`](../../appendix/02_algebra_and_geometry_theorems/README.md) 연계)의 열모듈러 탐욕 알고리즘(Submodular greedy set cover)을 돌려 매 단계 여차원을 일정 비율씩 깎아내며 정리 B를 완성하는 과정을 따라간다.
