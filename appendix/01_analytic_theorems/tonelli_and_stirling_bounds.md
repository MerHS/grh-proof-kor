# 토넬리 적분-급수 교환 정리와 스털링 팩토리얼 부등식

> **상위 목차**: [`appendix/01_analytic_theorems/`](./README.md) | **연계 교과서**: [`textbook/01_complex_analysis/03`단원](../../textbook/01_complex_analysis/03_gamma_and_laplace_mellin.md), [`textbook/02_analytic_number_theory/04`단원](../../textbook/02_analytic_number_theory/04_landau_lemma_and_quadratic_twists.md)

## 출처 문헌 (References)

- **토넬리 정리**: Leonida Tonelli, *Sull'integrazione per parti*, Rend. Accad. Lincei (5) **18** (1909), 246–253.
- **스털링 근사 및 정량적 부등식**: James Stirling, *Methodus Differentialis* (1730); Herbert Robbins, *A remark on Stirling's formula*, Amer. Math. Monthly **62** (1955), 26–29.
- **표준 현대 교재**: Walter Rudin, *Real and Complex Analysis*, 3rd ed., McGraw-Hill (1987), Theorem 1.27 (Monotone Convergence Corollary) & Theorem 8.8 (Fubini–Tonelli).

---

## 1. 정리의 정확한 진술

**정리 A (음이 아닌 함수열에 대한 토넬리 적분-급수 교환 정리)**
측도공간 $(X, \mathcal{M}, \mu)$(본 프로젝트에서는 표준 르베그 측도를 갖춘 실수 반직선 $[v_0, \infty)$) 위에서 정의된 가측함수들의 열 $u_n : [v_0, \infty) \to [0, \infty]$ ($n = 0, 1, 2, \dots$)가 모든 $n \ge 0$과 $v \ge v_0$에 대하여 **음이 아닌 조건 $u_n(v) \ge 0$을** 만족한다고 하자. 그러면 적분값의 유한·무한 여부에 관계없이 확장된 실수 $[0, \infty]$에서 항상 다음 등식이 성립한다.

$$
\sum_{n=0}^{\infty} \int_{v_0}^{\infty} u_n(v)\,dv = \int_{v_0}^{\infty} \left(\sum_{n=0}^{\infty} u_n(v)\right)dv
$$

**정리 B (스털링 팩토리얼 로그 상계 부등식)**
모든 양의 정수 $a \ge 1$에 대하여 팩토리얼의 자연로그 $\log(a!) = \sum_{k=1}^a \log k$는 다음 정량적 상계를 만족한다.

$$
\log(a!) \le a\log a - a + 1 + \frac{1}{2}\log a
$$

(더 정밀한 스털링 점근 공식은 상수 $1$ 자리에 $\frac{1}{2}\log(2\pi) + \frac{1}{12a} \approx 0.9189 + \frac{1}{12a}$이 들어가는 형태이나, $\frac{1}{2}\log(2\pi) + \frac{1}{12} \approx 1.002$ 부근을 포괄하는 위 사다리꼴 상계는 모든 $a \ge 1$에서 초등적이고 깔끔하게 성립하며 주증명 제5장의 선형 주항 상쇄에 필요한 $-a$ 계수를 완벽히 제공한다.)

---

## 2. 핵심 증명 스케치 1: 단조수렴정리를 통한 토넬리 정리 유도

1. **유한 부분합의 선형성**: 자연수 $N \ge 0$에 대하여 제 $N$ 부분합 함수를 $S_N(v) := \sum_{n=0}^N u_n(v)$로 정의하고, 점별 극한 함수를 $S(v) := \sum_{n=0}^\infty u_n(v) \in [0, \infty]$라 놓자. 유한 개의 합에 대해서는 적분의 기본 선형성이 무조건 성립하므로
   $$
   \int_{v_0}^{\infty} S_N(v)\,dv = \sum_{n=0}^{N} \int_{v_0}^{\infty} u_n(v)\,dv
   $$
   이다.
2. **단조증가성 확인**: 모든 $n$과 $v$에서 $u_n(v) \ge 0$이므로, 항을 하나씩 더할 때마다 부분합은 절대 줄어들지 않는다.
   $$
   0 \le S_0(v) \le S_1(v) \le S_2(v) \le \cdots \uparrow S(v) \qquad (\forall v \ge v_0)
   $$
3. **르베그 단조수렴정리(Monotone convergence theorem) 적용**: 음이 아닌 가측함수열 $0 \le S_0 \le S_1 \le \cdots$이 점별로 $S$에 단조증가 수렴하면, 지배함수의 존재를 따로 확인할 필요 없이 항상 $\lim_{N \to \infty} \int_{v_0}^\infty S_N(v)\,dv = \int_{v_0}^\infty S(v)\,dv$가 성립한다. Step 1의 우변에 $N \to \infty$ 극한을 취하면 좌변은 무한급수 $\sum_{n=0}^\infty \int_{v_0}^\infty u_n(v)\,dv$가 되고 우변은 $\int_{v_0}^\infty \left(\sum_{n=0}^\infty u_n(v)\right)dv$가 되어 정리가 완성된다.

> **주의 (부호가 섞여 있을 때와의 차이)**: 만약 $u_n(v)$가 양수와 음수 값을 번갈아 가지면, 부분합 $S_N(v)$가 위아래로 출렁거려 단조수렴정리를 쓸 수 없고 절대합 $\sum_{n=0}^\infty \int |u_n(v)|\,dv < \infty$가 유한함을 먼저 증명해야 한다(푸비니 정리). 반면 단측 란다우 보조정리에서는 $h(v) \ge 0$과 $\sigma_1 - \sigma_2 > 0$ 덕분에 일반항 $u_n(v) = \frac{((\sigma_1 - \sigma_2)v)^n}{n!} h(v)e^{(1-\sigma_1)v} \ge 0$의 부호가 하나로 고정되므로, 수렴성을 미리 모르는 점 $\sigma_2 < \sigma_c$에서도 토넬리 정리를 즉시 적용해 모순을 이끌어 낼 수 있다.

---

## 3. 핵심 증명 스케치 2: 로그함수의 오목성과 사다리꼴 넓이를 통한 스털링 상계 증명

정리 B는 고등학교 미적분의 정적분과 함수의 오목성(위로 볼록)만으로 5줄 만에 완전히 초등적으로 증명된다.

1. $a = 1$일 때 좌변은 $\log(1!) = 0$이고 우변은 $1\cdot 0 - 1 + 1 + 0 = 0$이므로 등호로 성립한다. 이제 $a \ge 2$라 하자.
2. 구간 $t \in [1, \infty)$ 위에서 함수 $y = \log t$를 두 번 미분하면 $y' = \frac{1}{t}$, $y'' = -\frac{1}{t^2} < 0$이므로 곡선 $y = \log t$는 **위로 볼록(Concave)하다.**
3. 따라서 각 단위 구간 $[k, k + 1]$ ($k = 1, 2, \dots, a - 1$)에서 두 점 $(k, \log k)$와 $(k + 1, \log(k + 1))$을 직선으로 이은 현(선분)은 항상 곡선 $y = \log t$ 아래쪽에 놓인다. 선분 아래의 사다리꼴 넓이(밑변 $1$, 양 끝 높이 $\log k, \log(k + 1)$)와 곡선 아래의 정적분 넓이를 비교하면
   $$
   \frac{1}{2}\big(\log k + \log(k + 1)\big) \le \int_k^{k+1} \log t\,dt \qquad (k = 1, 2, \dots, a - 1)
   $$
   이다.
4. 이 부등식을 $k = 1$부터 $a - 1$까지 모두 더하자.
   - **좌변 합**: 양 끝점 $\log 1 = 0$과 $\log a$는 한 번씩만 더해지고, 안쪽 점 $\log 2, \dots, \log(a - 1)$은 왼쪽 구간과 오른쪽 구간에서 $\frac{1}{2} + \frac{1}{2} = 1$번씩 더해지므로
     $$
     \sum_{k=1}^{a-1} \frac{1}{2}\big(\log k + \log(k + 1)\big) = \frac{1}{2}\log 1 + \sum_{k=2}^{a-1} \log k + \frac{1}{2}\log a = \log(a!) - \frac{1}{2}\log a
     $$
     이다.
   - **우변 합**: 적분 구간이 $[1, a]$로 이어지므로 부정적분 $\int \log t\,dt = t\log t - t + C$를 대입하면
     $$
     \sum_{k=1}^{a-1} \int_k^{k+1} \log t\,dt = \int_1^a \log t\,dt = \Big[t\log t - t\Big]_1^a = a\log a - a + 1
     $$
     이다.
5. 좌변의 $-\frac{1}{2}\log a$를 우변으로 이항하면 즉시 $\log(a!) \le a\log a - a + 1 + \frac{1}{2}\log a$가 증명된다.

---

## 4. 주증명(`main_proof/`)에서의 활용 위치

1. **[제2장 2.2절 보조정리 2.2(2) (단측 란다우 보조정리 증명)](../../main_proof/02_analytic_reduction.md)**: 정리 A(토넬리 정리)를 $u_n(v) = \frac{((\sigma_1 - \sigma_2)v)^n}{n!}h(v)e^{(1-\sigma_1)v} \ge 0$에 적용하여, 만약 수렴횡좌표 $s = \sigma_c$에 특이점이 없다면 테일러 합 $H(\sigma_2) < \infty$가 곧바로 $\int_{v_0}^\infty h(v)e^{(1-\sigma_2)v}\,dv < \infty$ ($\sigma_2 < \sigma_c$)를 뜻하게 되어 $\sigma_c$의 정의에 모순됨을 증명한다.
2. **제5장 5.4절 명제 5.6(2) (단일 단계 제트 로그 크기 $s_\infty(a)$와 주항 $s_{\mathrm{main}}$의 선형 항 상쇄)**: 테일러 제트 노름에서 발생하는 $s_\infty(a) = \log(a!) + a\log(M/\Omega)$에 정리 B의 스털링 상계 $\log(a!) \le a\log a - a + 1 + \frac{1}{2}\log a$와 차울라-셀베르그 주기 관계식 $\log\Omega = -1 - c_1 + \log(2\pi/\mathrm{rd}_E)$를 대입하면, 스털링 공식의 **$-a$ 항과** $-\log\Omega$에서 나온 **$+a$ 항이 정확히 상쇄되어** 남는 주항이 레벨 소수 하한 $N \ge N_-$에 의해 흡수된다.
