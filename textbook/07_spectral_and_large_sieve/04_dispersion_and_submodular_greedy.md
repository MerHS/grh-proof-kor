# 04. 힐베르트-슈미트 분산 부등식과 열모듈러 탐욕 덮개 알고리즘

> **상태**: 초안 설계 (Draft Blueprint) — 추후 본문 집필 시 아래 절별 구성을 바탕으로 동기·직관적 비유·수식 전개를 완전히 서술한다.
> **상위 목차**: [`textbook/07_spectral_and_large_sieve/`](./README.md) | **이전 단원**: [`03_petersson_siegel_and_large_sieve.md`](./03_petersson_siegel_and_large_sieve.md) | **다음 파트**: [`08_rallis_galois_and_selmer/`](../08_rallis_galois_and_selmer/README.md)

## 단원 개요

이 단원은 제6장의 모든 스펙트럼·기하 추정을 단 두 페이지의 깔끔한 선형대수와 조합 알고리즘으로 수확하여 **정리 B를 최종 완결한다.** 코시-슈바르츠 부등식에서 기하 상수 $\mathrm{deg}\cdot\mathrm{mass}_r$가 통째로 약분되는 쾌감과, 볼시(Wolsey)의 탐욕 알고리즘이 매 걸음 남은 빈 공간을 일정 비율씩 깎아 들어가는 과정을 따라간다.

---

## 1. 힐베르트-슈미트 근사 등거리성, 기하 상수 약분, 분산 부등식(명제 6.6)

- **도입 동기 및 직관**: 양수 확률변수 $X$의 평균 $\mathbb{E}[X]$가 큰데 제곱 평균 $\mathbb{E}[X^2]$이 $(\mathbb{E}[X])^2$과 거의 같다면(분산이 거의 $0$이라면), $X$는 한두 군데에 몰빵될 수 없고 모든 곳에서 고르게 퍼져 있어야 한다(팔리-지그문트 / 코시-슈바르츠 원리). 이를 행렬들의 힐베르트-슈미트 내적 공간에 그대로 적용하면, 아직 덮이지 않은 부분공간 바깥으로 새 차원을 개척해 주는 군 원소 $s \in \mathfrak{G}$가 반드시 존재함이 증명된다.
- **설명할 핵심 개념**:
  - 선형 연산자 $A$의 **힐베르트-슈미트 노름(Hilbert–Schmidt norm)** $\|A\|_{\mathrm{HS}}^2 := \operatorname{Tr}(A^* A)$와 내적 $\langle A, B \rangle_{\mathrm{HS}} = \operatorname{Tr}(A^* B)$ (정규직교 사영 $\operatorname{pr}_{W_0}$에 대해 $\|\operatorname{pr}_{W_0}\|_{\mathrm{HS}}^2 = \dim_{\mathbb{C}} W_0$)
  - 부분공간 $W_0 \le V_Y$의 차원 점유율 $\alpha := \dim_{\mathbb{C}} W_0 / d_T \in [0, 1]$
- **다룰 정리 및 보조정리**:
  - **근사 등거리성(명제 6.6(1))**: 단일 잉여류에서 $r_\psi(1) = \mathrm{id}$와 [`01`단원](./01_trace_formula_and_multiplicity.md)의 나쁜 타입 희귀성 $\|1 - e_{p_i}\|$ 경계를 합쳐 모든 부분공간 $U \le V_X$ 위에서 $\|e_0 P \operatorname{pr}_U\|_{\mathrm{HS}}^2 \ge \dim_{\mathbb{C}} U - \frac{5}{b^4}D_X$를 확보한다.
  - **기하 상수 소거 및 코시-슈바르츠 역상 차원 상계(명제 6.6(2)–(3))**:
    1. 명제 6.1의 $d_T \le |\mathfrak{G}|\cdot\mathrm{deg}\cdot\mathrm{mass}_r$와 정리 6.5(2)의 $\sum_s \|P^* s P\|_{\mathrm{HS}}^2 \le (1 + 9b^{-4})\frac{D_X^2}{\mathrm{deg}\cdot\mathrm{mass}_r}$을 곱하면 분모·분자의 $\mathrm{deg}\cdot\mathrm{mass}_r$가 **정확히 약분되어** $d_T\sum_s \|P^* s P\|_{\mathrm{HS}}^2 \le |\mathfrak{G}|(1 + \varepsilon_0)D_X^2$ ($\varepsilon_0 = \frac{1}{8b^2}$)만 남는다.
    2. $\operatorname{pr}_{W_0}$와 $\sum_s s P P^* s^{-1}$ 사이에 힐베르트-슈미트 코시-슈바르츠 부등식과 산술-기하 평균 $\sqrt{\alpha(1+\varepsilon_0)} \le \frac{\alpha + 1 + \varepsilon_0}{2}$를 쓰면, 비둘기집 평균 원리에 의해 어떤 $s \in \mathfrak{G}$에 대해 역상 $W' = (\mathcal{P}_s^{(0)})^{-1}(W_0)$의 차원이 $\left(\frac{1+\alpha}{2} + \frac{3}{2}\varepsilon_0\right)D_X$ 이하로 눌린다.
- **이 절을 마치면 이해 가능한 `main_proof` 범위**:
  - [`main_proof` 제6장](../../main_proof/README.md) **6.5절 명제 6.6(1)~(3) 전체 증명을** 한 줄도 빠짐없이 직접 계산하며 이해할 수 있다.

---

## 2. 볼시(Wolsey)의 열모듈러 탐욕 덮개와 정리 B의 완결

- **도입 동기 및 직관**: 선형사상 $\mathcal{P}_s^{(0)} : V_X \to V_Y$에서 이미 덮인 공간 $F$ 안으로 떨어지는 역상 $W'$의 차원이 작다는 말은, 차원 정리($\dim V_X - \dim W'$)에 의해 **$F$ 바깥으로 새롭게 뻗어 나가는 치역 차원이 최소 $\frac{2}{5}(1 - \alpha)D_X$만큼 크다는** 뜻이다. 매 걸음 가장 많이 넓혀 주는 $s$를 하나씩 골라 담으면(탐욕 알고리즘), 남은 빈 공간의 비율 $1 - \alpha$가 등비수열로 빠르게 쪼그라든다.
- **설명할 핵심 개념**:
  - 차원 정리 변환: $\dim(F \vee \operatorname{range}\mathcal{P}_s^{(0)}) - \dim F = D_X - \dim((\mathcal{P}_s^{(0)})^{-1}(F)) \ge \left(\frac{1-\alpha}{2} - \frac{3}{2}\varepsilon_0\right)D_X$
  - **열모듈러 집합 덮개 탐욕 알고리즘(Submodular greedy covering)** (Wolsey 1982 — [`appendix/02`](../../appendix/02_algebra_and_geometry_theorems/README.md) 연계)의 등비 수축 원리
- **다룰 정리 및 보조정리**:
  - **정리 B의 완결 증명**: 여차원 비율 $1 - \alpha > 16\varepsilon_0 = \frac{2}{b^2}$인 동안 매 단계 여차원이 $\left(1 - \frac{2D_X}{5d_T}\right) \le \exp\left(-\frac{2D_X}{5d_T}\right)$배 이하로 줄어드므로, $l = \left\lceil \frac{5d_T}{2D_X}\log\frac{b^2}{2}\right\rceil$번만 뽑으면 $|S|D_X \le 5d_T\log(1 + 2b^2)$와 차원 $\ge \left(1 - \frac{2}{b^2}\right)d_T$를 동시에 얻는다. 마지막으로 [`06_cm_theta_and_seesaw/03`단원](../06_cm_theta_and_seesaw/03_hecke_operators_and_stepanov_schur.md) 명제 5.6(1)의 분기 여차원 상계 $D_X - \dim V_X^{\mathrm{ram}} \le b^{-8}D_X$를 곱해 주면 $|S|$개 평행이동 전체에서 빠지는 차원이 기껏해야 $\frac{2}{b^2}d_T$ 이하이므로 최종 하계 $\left(1 - \frac{4}{b^2}\right)d_T$가 완성된다.
- **이 절을 마치면 이해 가능한 `main_proof` 범위**:
  - **🏛️ 두 번째 기둥(정리 B) 완전 정복** [`main_proof` 제6장 전체(`06_proof_of_theorem_B.md`: 명제 6.1 ~ 정리 B 완결 증명까지 전 과정)](../../main_proof/README.md)을 완벽히 읽고 이해할 수 있다.
