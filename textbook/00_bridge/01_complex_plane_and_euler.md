# 01. 복소평면, 오일러 공식, 복소지수함수 $n^{-s}$의 기하학

> **상위 목차**: [`textbook/00_bridge/`](./README.md) | **다음 단원**: [`02_modular_arithmetic_and_primes.md`](./02_modular_arithmetic_and_primes.md)

## 단원 개요

고등학교 수학에서 허수 단위 $i = \sqrt{-1}$을 처음 만날 때는 대개 $x^2 + 1 = 0$처럼 실수 해가 없는 이차방정식의 근을 표기하기 위한 대수적 기호로 다룬다. $i^2 = -1$이라는 규칙만 기억하면 복소수의 사칙연산을 기계적으로 수행할 수 있기 때문이다.

그러나 리만 가설의 세계로 들어서려면 복소수를 단순한 기호가 아니라 **2차원 평면 위의 좌표이자 회전과 확대를 동시에 수행하는 기하학적 연산으로** 바라보아야 한다. 리만 제타 함수 $\zeta(s) = \sum_{n=1}^{\infty} n^{-s}$와 디리클레 $L$-함수 $L(s, \chi) = \sum_{n=1}^{\infty} \chi(n)n^{-s}$의 변수 $s = \sigma + it$에서 가로 좌표인 실수부 $\sigma$는 항의 **크기(진폭 감쇠)를** 조절하고, 세로 좌표인 허수부 $t$는 항이 빙글빙글 도는 **회전 주파수(위상)를** 조절한다. 본 단원에서는 복소평면의 기하학에서 출발하여 오일러 공식을 거쳐, 복소지수함수 $n^{-s}$가 어떻게 진폭과 위상으로 분해되어 영점 문제를 만들어 내는지 바닥부터 살펴본다.

---

## 1. 복소평면과 극형식: 덧셈은 평행이동, 곱셈은 회전과 확대

### 1.1 수직선에서 복소평면으로: 왜 $i$를 곱하면 $90^\circ$ 회전하는가?

실수(Real number) 전체의 집합 $\mathbb{R}$은 좌우로 무한히 뻗은 1차원 수직선 위에 빈틈없이 놓인다. 수직선 위에서 어떤 실수 $x$에 $-1$을 곱해 $-x$를 만드는 연산을 기하학적으로 해석해 보자. $1$은 $-1$로 가고 $-2$는 $2$로 가므로, **$-1$을 곱하는 연산은 원점을 중심으로 반시계 방향으로 $180^\circ$($\pi$ 라디안) 회전시키는 변환과** 같다.

그렇다면 제곱해서 $-1$이 되는 수 $i$ ($i^2 = -1$)를 곱하는 연산은 무엇이어야 할까? 똑같은 동작을 두 번 연속 수행해서 $180^\circ$ 회전이 되려면, **한 번 수행할 때는 반시계 방향으로 정확히 절반인 $90^\circ$($\frac{\pi}{2}$ 라디안)만큼 회전시켜야** 자연스럽다. 수직선 위의 점 $1$을 원점 기준으로 $90^\circ$ 회전시키면 수직선 바깥인 위쪽 세로축 위의 점으로 이동하게 된다. 이렇게 가로축(실수축)과 세로축(허수축)을 직교하게 세워 만든 2차원 평면을 **복소평면(Complex plane)** $\mathbb{C}$라 부른다.

임의의 복소수 $z = x + iy$ (단, $x, y \in \mathbb{R}$)는 복소평면 위의 점 $(x, y)$, 혹은 원점에서 $(x, y)$를 가리키는 평면 벡터에 일대일로 대응한다. 이때 가로 좌표 $x$를 $z$의 **실수부(Real part)**, 세로 좌표 $y$를 $z$의 **허수부(Imaginary part)라** 부르고 기호로 다음과 같이 쓴다.

$$
\operatorname{Re}(x + iy) = x, \qquad \operatorname{Im}(x + iy) = y
$$

허수부 $\operatorname{Im}(z)$는 $iy$가 아니라 $i$ 앞에 붙은 **실수 계수 $y$ 자체임에** 주의하자. 실제로 점 $(x, y)$에 대응하는 복소수 $x + iy$에 $i$를 곱해 보면

$$
i(x + iy) = ix + i^2 y = -y + ix
$$

가 되어 새로운 좌표 $(-y, x)$로 이동한다. 고등학교 기하와 벡터에서 배운 두 평면 벡터 $(x, y)$와 $(-y, x)$의 내적을 계산하면 $x(-y) + y(x) = 0$이므로 두 벡터는 정확히 수직이며, 원점으로부터의 거리도 $\sqrt{(-y)^2 + x^2} = \sqrt{x^2 + y^2}$로 동일하다. 즉, 대수적 규칙 $i^2 = -1$은 2차원 평면의 $90^\circ$ 회전 기하학과 한 치의 오차도 없이 일치한다.

> **기호 관례 안내 ($z = x + iy$ 와 $s = \sigma + it$)**: 일반 복소해석학에서는 복소수 변수를 주로 $z = x + iy$로 쓰지만, 해석적 정수론에서는 1859년 베른하르트 리만의 원전 논문 이래로 제타 함수와 $L$-함수의 복소수 변수를 $s = \sigma + it$ (단, $\sigma = \operatorname{Re}(s) \in \mathbb{R}$, $t = \operatorname{Im}(s) \in \mathbb{R}$)로 표기하는 전통을 따른다. 본 교재와 [`main_proof/`](../../main_proof/README.md) 역시 이 표준 기호를 사용한다.

### 1.2 리만 가설의 지리학: 우반평면, 임계띠, 임계선, 그리고 거울 대칭 $s \mapsto 1 - s$

복소평면에서 실수부 $\sigma = \operatorname{Re}(s)$에 부등식이나 등식 조건을 걸면 세로 방향으로 끝없이 뻗은 직선이나 영역이 만들어진다. 리만 가설 증명의 무대가 되는 네 가지 핵심 구역을 익혀 두자.

1. **절대수렴 반평면($\operatorname{Re}(s) > 1$)**: 세로 직선 $\sigma = 1$의 오른쪽 영역이다. 이곳에서는 무한급수 $\sum_{n=1}^{\infty} n^{-s}$가 안전하게 수렴하며 영점이 전혀 존재하지 않는다.
2. **임계띠(Critical strip, $0 < \operatorname{Re}(s) < 1$)**: 허수축 $\sigma = 0$과 직선 $\sigma = 1$ 사이에 끼어 있는 폭 $1$짜리 무한 수직 띠 영역이다. 디리클레 $L$-함수의 모든 비자명 영점(Nontrivial zero)들이 서식하는 핵심 지대이다.
3. **임계선(Critical line, $\operatorname{Re}(s) = \frac{1}{2}$)**: 임계띠의 정중앙을 세로로 가르는 직선이다. 일반화 리만 가설은 임계띠 안의 모든 영점이 예외 없이 이 가느다란 직선 위에 정렬되어 있다고 주장한다.
4. **우반평면(Right half-plane, $\operatorname{Re}(s) > \frac{1}{2}$)**: 임계선 $\sigma = \frac{1}{2}$의 오른쪽 절반 전체 영역이다.

```mermaid
flowchart LR
    L["왼쪽 영역<br>Re(s) &lt; 0"] --- Axis0["허수축<br>Re(s) = 0"]
    Axis0 --- StripL["임계띠 왼쪽 절반<br>0 &lt; Re(s) &lt; 1/2"]
    StripL --- Crit["임계선 (거울 중심축)<br>Re(s) = 1/2"]
    Crit --- StripR["임계띠 오른쪽 절반<br>1/2 &lt; Re(s) &lt; 1"]
    StripR --- Axis1["경계선<br>Re(s) = 1"]
    Axis1 --- Conv["절대수렴 영역<br>Re(s) &gt; 1"]
```

왜 하필 $\operatorname{Re}(s) = \frac{1}{2}$이 대칭의 중심이 될까? 주증명 제1장에서 완비된 $L$-함수는 변수 $s$를 $1 - s$로 바꾸어도 함수의 영점 여부가 보존되는 함수방정식 대칭성을 갖는다. $s = \sigma + it$를 변환 $s \mapsto 1 - s$에 대입해 보자.

$$
1 - s = 1 - (\sigma + it) = (1 - \sigma) + i(-t)
$$

따라서 실수부는 다음과 같은 반사 공식을 만족한다.

$$
\operatorname{Re}(1 - s) = 1 - \operatorname{Re}(s)
$$

예를 들어 임계띠 왼쪽에 있는 점 $\sigma = 0.2$는 $1 - 0.2 = 0.8$로 보내지고, 오른쪽에 있는 점 $\sigma = 0.7$은 $1 - 0.7 = 0.3$으로 보내진다. 변환 전후에 가로 위치가 바뀌지 않는 중심축은 $\sigma = 1 - \sigma$, 즉 정확히 **임계선** $\sigma = \frac{1}{2}$이다.

이 단순한 산술에서 주증명 제1장 명제 1.3의 핵심 부등식 논리가 바로 나온다. 만약 어떤 점 $s$와 그 대칭점 $1 - s$가 둘 다 우반평면 $\operatorname{Re}(z) > \frac{1}{2}$에 놓일 수 없다면, 두 부등식

$$
\operatorname{Re}(s) \le \frac{1}{2}, \qquad \operatorname{Re}(1 - s) = 1 - \operatorname{Re}(s) \le \frac{1}{2}
$$

이 동시에 성립해야 한다. 두 번째 부등식을 이항하면 $\operatorname{Re}(s) \ge \frac{1}{2}$이므로, $\frac{1}{2} \le \operatorname{Re}(s) \le \frac{1}{2}$에 의해 $\operatorname{Re}(s) = \frac{1}{2}$이 필연적으로 강제된다.

### 1.3 켤레복소수, 절댓값, 극형식

복소수 $z = x + iy$ ($x, y \in \mathbb{R}$)에 대하여 허수부의 부호만 반대로 바꾼 복소수를 **켤레복소수(Complex conjugate)라** 하며 $\bar{z}$로 표기한다. 기하학적으로 $\bar{z}$는 점 $(x, y)$를 가로축(실수축)에 대해 상하 대칭이동한 점 $(x, -y)$이다.

$$
\bar{z} := x - iy, \qquad \operatorname{Re}(z) = \frac{z + \bar{z}}{2}, \qquad \operatorname{Im}(z) = \frac{z - \bar{z}}{2i}
$$

특히 어떤 복소수 $z$가 실수일 필요충분조건은 $\operatorname{Im}(z) = 0$, 즉 $z = \bar{z}$이다.

원점 $(0, 0)$에서 점 $(x, y)$까지의 피타고라스 거리를 복소수 $z$의 **절댓값(Modulus 또는 Absolute value)** 또는 크기라 부르고 $|z|$로 쓴다. $z$와 $\bar{z}$를 곱하면 합차 공식에 의해 허수부가 깔끔하게 사라지면서 거리 제곱이 튀어나온다.

$$
z\bar{z} = (x + iy)(x - iy) = x^2 - i^2 y^2 = x^2 + y^2 = |z|^2, \qquad |z| = \sqrt{z\bar{z}} = \sqrt{x^2 + y^2} \ge 0
$$

이제 $0$이 아닌 복소수 $z = x + iy$를 원점으로부터의 거리 $r = |z| > 0$와 양의 실수축으로부터 반시계 방향으로 잰 각도인 **편각(Argument)** $\theta \in \mathbb{R}$로 나타내면 $x = r\cos\theta$, $y = r\sin\theta$이므로 **극형식(Polar form)을** 얻는다.

$$
z = r(\cos\theta + i\sin\theta)
$$

극형식으로 쓴 두 복소수 $z_1 = r_1(\cos\theta_1 + i\sin\theta_1)$과 $z_2 = r_2(\cos\theta_2 + i\sin\theta_2)$를 곱한 뒤 고등학교 미적분의 삼각함수 덧셈정리를 적용해 보자.

$$
\begin{aligned}
z_1 z_2 &= r_1 r_2 \big((\cos\theta_1\cos\theta_2 - \sin\theta_1\sin\theta_2) + i(\sin\theta_1\cos\theta_2 + \cos\theta_1\sin\theta_2)\big) \\
&= r_1 r_2 \big(\cos(\theta_1 + \theta_2) + i\sin(\theta_1 + \theta_2)\big)
\end{aligned}
$$

이로써 복소수 연산의 기하학적 본질이 완전히 드러난다.
- **복소수의 덧셈** $(x_1 + iy_1) + (x_2 + iy_2) = (x_1 + x_2) + i(y_1 + y_2)$는 평면 벡터의 **평행이동(합성)이다.**
- **복소수의 곱셈** $z_1 z_2$는 원점으로부터의 **길이는 서로 곱하고($r_1 r_2$), 각도는 서로 더하는($\theta_1 + \theta_2$) 확대·회전 변환이다.**

### 1.4 복소수의 대수 법칙과 삼각부등식·역삼각부등식

주증명 전반의 크기 추정에서 숨 쉬듯 사용되는 기본 항등식과 부등식을 정리하고 직접 확인해 보자.

**정리 1.1 (켤레복소수와 절댓값의 곱셈 보존 법칙)**
임의의 복소수 $z, w \in \mathbb{C}$에 대하여 다음이 성립한다.
1. $\overline{z + w} = \bar{z} + \bar{w}$ 및 $\overline{zw} = \bar{z}\bar{w}$
2. $|zw| = |z||w|$ (또한 $w \neq 0$일 때 $\left|\frac{z}{w}\right| = \frac{|z|}{|w|}$)

**증명.**
$z = x_1 + iy_1$, $w = x_2 + iy_2$ ($x_1, y_1, x_2, y_2 \in \mathbb{R}$)로 놓자.
(1) 덧셈에 대해서는 $\overline{(x_1 + x_2) + i(y_1 + y_2)} = (x_1 + x_2) - i(y_1 + y_2) = \bar{z} + \bar{w}$이다. 곱셈에 대해서는
$$
\overline{zw} = \overline{(x_1 x_2 - y_1 y_2) + i(x_1 y_2 + y_1 x_2)} = (x_1 x_2 - y_1 y_2) - i(x_1 y_2 + y_1 x_2)
$$
이고, 우변 역시 $\bar{z}\bar{w} = (x_1 - iy_1)(x_2 - iy_2) = (x_1 x_2 - y_1 y_2) - i(x_1 y_2 + y_1 x_2)$로 일치한다.
(2) $|zw|^2 = (zw)\overline{(zw)}$에 (1)의 결과를 대입하면
$$
|zw|^2 = z w \bar{z} \bar{w} = (z\bar{z})(w\bar{w}) = |z|^2 |w|^2
$$
이다. $|zw| \ge 0$이고 $|z||w| \ge 0$이므로 양변에 음이 아닌 제곱근을 취하면 $|zw| = |z||w|$를 얻는다. $w \neq 0$일 때 $\left|\frac{z}{w}\right| |w| = \left|\frac{z}{w} \cdot w\right| = |z|$의 양변을 $|w| > 0$로 나누면 나눗셈 공식도 즉시 따라 나온다. $\square$

**정리 1.2 (복소 삼각부등식과 역삼각부등식)**
임의의 복소수 $z, w \in \mathbb{C}$에 대하여 다음 부등식이 성립한다.
1. **삼각부등식(Triangle inequality)**: $|z + w| \le |z| + |w|$
2. **역삼각부등식(Reverse triangle inequality)**: $|z - w| \ge \big||z| - |w|\big|$, 특히 $w = 1$을 택하면
   $$
   |1 - z| \ge 1 - |z|
   $$

**증명.**
(1) 기하학적으로 원점에서 $z$를 거쳐 $z + w$로 가는 삼각형에서 한 변의 길이 $|z + w|$는 나머지 두 변의 길이 합 $|z| + |w|$를 넘을 수 없다. 대수적으로도 임의의 복소수 $\alpha$에 대해 $\operatorname{Re}(\alpha) \le \sqrt{(\operatorname{Re}\alpha)^2 + (\operatorname{Im}\alpha)^2} = |\alpha|$임을 이용하면 깔끔하게 증명된다.
$$
\begin{aligned}
|z + w|^2 &= (z + w)(\bar{z} + \bar{w}) = z\bar{z} + (z\bar{w} + \overline{z\bar{w}}) + w\bar{w} \\
&= |z|^2 + 2\operatorname{Re}(z\bar{w}) + |w|^2 \\
&\le |z|^2 + 2|z\bar{w}| + |w|^2 = |z|^2 + 2|z||w| + |w|^2 = \big(|z| + |w|\big)^2
\end{aligned}
$$
양변이 모두 $0$ 이상이므로 제곱근을 취하면 $|z + w| \le |z| + |w|$이다.
(2) 항등식 $z = (z - w) + w$에 (1)의 삼각부등식을 적용하면 $|z| \le |z - w| + |w|$, 즉 $|z - w| \ge |z| - |w|$이다. $z$와 $w$의 역할을 바꾸면 $|w - z| = |z - w| \ge |w| - |z|$도 성립하므로 $|z - w| \ge \big||z| - |w|\big|$를 얻는다. 여기서 $1 = (1 - z) + z$에 삼각부등식을 적용하면 $1 \le |1 - z| + |z|$이므로 $|1 - z| \ge 1 - |z|$가 성립한다. $\square$

역삼각부등식 $|1 - z| \ge 1 - |z|$의 기하학적 의미는 직관적이다. 만약 복소수 $z$가 반지름 $1$인 단위원 안쪽($|z| < 1$)에 갇혀 있다면, 원점으로부터 거리 $1$만큼 떨어진 점 $1$에 절대 닿을 수 없으며 점 $1$까지의 거리는 최소한 반지름 여유분인 $1 - |z| > 0$ 이상 벌어져 있어야 한다.

---

## 2. 오일러 공식과 단위원 위의 주기 운동

### 2.1 왜 $e^{i\theta}$는 단위원 위를 도는가? — 미적분과 등속 원운동의 직관

고등학교 미적분에서 자연상수 $e \approx 2.71828$을 밑으로 하는 지수함수 $e^{kx}$는 미분해도 자기 자신의 형태가 유지되는 독보적인 성질 $\frac{d}{dx} e^{kx} = k e^{kx}$를 갖는다. 이제 상수 $k$ 자리에 허수 단위 $i$를 넣고 실수 시간 변수 $\theta \in \mathbb{R}$에 따라 복소평면 위를 움직이는 점의 위치 $f(\theta) = e^{i\theta}$를 상상해 보자. 형식적으로 같은 미분 규칙이 유지된다면 시각 $\theta$에서의 속도 벡터 $f'(\theta)$는 다음과 같아야 한다.

$$
f'(\theta) = \frac{d}{d\theta} e^{i\theta} = i e^{i\theta} = i f(\theta)
$$

1.1절에서 확인했듯이 복소수에 $i$를 곱하는 것은 **반시계 방향으로 $90^\circ$ 회전시키는 연산이다.** 즉, 점 $f(\theta)$는 매 순간 원점으로부터의 위치 벡터 $f(\theta)$에 정확히 **수직인 방향으로만** 움직인다. 물리학에서 실에 매달린 공이 원점과 항상 수직인 방향으로만 속도를 가지면 원점에서 멀어지지도 가까워지지도 않은 채 반지름이 일정한 원을 그리게 된다. 출발점 $\theta = 0$에서의 위치가 $f(0) = e^0 = 1$ (즉 좌표 $(1, 0)$)이고 출발 속력이 $|i f(0)| = 1$이므로, 시각 $\theta$만큼 흘렀을 때 이 점은 반지름 $1$인 **단위원(Unit circle)** $|z| = 1$ 위를 호의 길이 $\theta$만큼 반시계 방향으로 돌아 정확히 각도 $\theta$인 지점 $(\cos\theta, \sin\theta)$에 도착한다.

이 물리적 직관은 고등학교 삼각함수 미분법($(\cos\theta)' = -\sin\theta$, $(\sin\theta)' = \cos\theta$)으로도 단번에 검증된다. $g(\theta) := \cos\theta + i\sin\theta$를 $\theta$에 대해 미분하면

$$
g'(\theta) = -\sin\theta + i\cos\theta = i^2\sin\theta + i\cos\theta = i(\cos\theta + i\sin\theta) = i g(\theta)
$$

이며 $g(0) = \cos 0 + i\sin 0 = 1$이다. 또한 맥로린 급수(테일러 급수) $e^z = \sum_{k=0}^{\infty} \frac{z^k}{k!}$에 $z = i\theta$를 대입하여 실수부($k$가 짝수인 항)와 허수부($k$가 홀수인 항)를 모으면 $\cos\theta$와 $\sin\theta$의 급수와 정확히 일치한다. 이로부터 수학 전체에서 가장 아름다운 다리로 꼽히는 **오일러 공식(Euler's formula)**(Leonhard Euler, 1748)을 얻는다.

$$
e^{i\theta} = \cos\theta + i\sin\theta \qquad (\theta \in \mathbb{R})
$$

특히 모든 실수 $\theta$에 대하여 피타고라스 삼각항등식 $\cos^2\theta + \sin^2\theta = 1$에 의해

$$
|e^{i\theta}| = \sqrt{\cos^2\theta + \sin^2\theta} = 1
$$

이며, $\theta = \pi$를 대입하면 $e^{i\pi} = -1$, $\theta = 2\pi$를 대입하면 한 바퀴를 완전히 돌아 $e^{2\pi i} = 1$이 된다.

### 2.2 일반 복소지수함수와 무영점성

일반적인 복소수 $z = x + iy$ ($x, y \in \mathbb{R}$)에 대하여 **복소지수함수(Complex exponential function)** $\exp(z) = e^z$는 지수법칙 $e^{x + iy} = e^x e^{iy}$와 오일러 공식을 결합하여 다음과 같이 정의한다.

$$
e^z = e^{x + iy} := e^x(\cos y + i\sin y)
$$

이 정의는 두 복소수 $z_1, z_2 \in \mathbb{C}$에 대해 지수법칙 $e^{z_1 + z_2} = e^{z_1} e^{z_2}$를 완벽히 보존한다(실수부는 $e^{x_1} e^{x_2} = e^{x_1 + x_2}$로 곱해지고, 허수부는 1.3절의 삼각함수 덧셈정리에 의해 각도 $y_1 + y_2$로 더해지기 때문이다).

**정리 1.3 (복소지수함수의 크기와 무영점성)**
모든 복소수 $z \in \mathbb{C}$에 대하여 다음이 성립한다.

$$
|e^z| = e^{\operatorname{Re}(z)} > 0
$$

따라서 복소평면 전체에서 $e^z \neq 0$이다(복소지수함수는 영점을 단 하나도 갖지 않는다).

**증명.**
$z = x + iy$ ($x = \operatorname{Re}(z), y = \operatorname{Im}(z) \in \mathbb{R}$)로 놓자. 실수 지수함수는 항상 양수($e^x > 0$)이므로 정리 1.1(2)와 $|e^{iy}| = 1$에 의해
$$
|e^z| = |e^x \cdot e^{iy}| = |e^x| \cdot |e^{iy}| = e^x \cdot 1 = e^{\operatorname{Re}(z)} > 0
$$
이다. 절댓값이 $0$보다 엄격히 크므로 $e^z$는 절대 $0$이 될 수 없다. $\square$

> **주증명 독해 팁 ($\exp(\cdot)$ 표기와 단조성)**: 주증명 제3장부터 제7장까지는 지수 자리에 복잡한 수식이 들어가므로 $e^{A}$ 대신 $\exp(A)$라는 표기를 자주 쓴다. 실수 변수 $A \in \mathbb{R}$에 대해 $\exp(A)$는 엄격한 단조증가 함수이므로, 양수 크기 $W > 0$에 대한 부등식 $W \le \exp(A)$는 양변에 자연로그를 취한 $\log W \le A$와 완전히 동치이며, $A \le B \iff \exp(A) \le \exp(B)$를 자유자재로 오갈 수 있다.

### 2.3 $q$차 단위근 $\zeta_q$와 직교 필터링 항등식

양의 정수 $q \ge 1$에 대하여 단위원 한 바퀴($2\pi$ 라디안)를 정확히 $q$등분하는 첫 번째 회전 복소수를 **$q$차 단위근(Root of unity)이라** 부르고 $\zeta_q$로 표기한다.

$$
\zeta_q := e^{2\pi i / q} = \cos\left(\frac{2\pi}{q}\right) + i\sin\left(\frac{2\pi}{q}\right)
$$

$\zeta_q$의 거듭제곱들 $1, \zeta_q, \zeta_q^2, \dots, \zeta_q^{q-1}$은 단위원 $|z| = 1$에 내접하는 정$q$각형의 꼭짓점들을 이루며, 모두 $(\zeta_q^k)^q = (e^{2\pi i / q})^{qk} = e^{2\pi i k} = 1$을 만족하므로 다항방정식 $X^q - 1 = 0$의 서로 다른 $q$개의 복소수 근이 된다.

이 $q$개의 단위근 중에는 거듭제곱했을 때 $q$번보다 더 일찍 $1$로 돌아와 버리는 것들이 있다. 예를 들어 $q = 6$일 때 $\zeta_6^2 = e^{2\pi i / 3}$은 $3$제곱만 해도 $1$이 되고, $\zeta_6^3 = -1$은 제곱만 해도 $1$이 된다. 반면 $\zeta_6^1$과 $\zeta_6^5$는 $1, 2, 3, 4, 5$제곱이 모두 $1$이 아니며 $6$제곱에서야 비로소 처음으로 $1$이 되어 자신의 거듭제곱만으로 정육각형의 $6$개 꼭짓점 전체를 빠짐없이 생성한다. 이처럼 $1 \le j < q$에 대해 $w^j \neq 1$이고 $w^q = 1$인 단위근 $w$를 **원시 $q$차 단위근(Primitive $q$-th root of unity)이라** 부른다.

$\zeta_q^k = e^{2\pi i k / q}$가 원시 $q$차 단위근이 되려면 $1 \le j < q$일 때 $\frac{kj}{q}$가 정수가 아니어야 하므로, 다음 단원([`02`단원](./02_modular_arithmetic_and_primes.md))에서 다룰 최대공약수 기호로 쓰면 정확히 $k$와 $q$가 서로소($\gcd(k, q) = 1$)일 때이다. 주증명 제3.1절에서는 원시 $q$차 단위근 전체의 집합을 다음과 같이 표기한다.

$$
\mu_q^* := \big\{\zeta_q^k : 0 \le k < q,\; \gcd(k, q) = 1\big\}
$$

예를 들어 $\mu_4^* = \{i, -i\}$이고, $\mu_6^* = \{e^{2\pi i / 6}, e^{10\pi i / 6}\}$이다.

이제 정$q$각형의 꼭짓점들을 모두 더하면 무슨 일이 일어날까? 원점을 중심으로 완벽한 회전 대칭을 이루는 정다각형 꼭짓점들의 무게중심은 당연히 원점 $0$이어야 한다. 이 대칭성을 등비급수로 정리하면 정수론의 강력한 필터링 도구가 탄생한다.

**정리 1.4 (단위근의 직교 합 항등식)**
양의 정수 $q \ge 1$과 임의의 정수 $m \in \mathbb{Z}$에 대하여 다음이 성립한다.

$$
\sum_{k=0}^{q-1} \zeta_q^{mk} = \begin{cases} q, & q \mid m, \\ 0, & q \nmid m. \end{cases}
$$

**증명.**
공비를 $r := \zeta_q^m = e^{2\pi i m / q}$로 놓으면 주어진 합은 첫째항이 $1$이고 항수가 $q$개인 등비수열의 합 $\sum_{k=0}^{q-1} r^k$이다.
1. 만약 $m$이 $q$의 배수($m = q c$, $c \in \mathbb{Z}$)라면, $r = e^{2\pi i c} = \cos(2\pi c) + i\sin(2\pi c) = 1$이다. 따라서 합은 $1$을 $q$번 더한 $\sum_{k=0}^{q-1} 1 = q$가 된다.
2. 만약 $m$이 $q$의 배수가 아니라면, $\frac{m}{q}$는 정수가 아니므로 각도 $\frac{2\pi m}{q}$는 $2\pi$의 정수배가 될 수 없다. 따라서 공비 $r = e^{2\pi i m / q} \neq 1$이다. 고등학교 수학의 등비수열 합 공식을 적용하면 분모 $1 - r \neq 0$이고, 분자에서 $r^q = (e^{2\pi i m / q})^q = e^{2\pi i m} = 1$이므로
   $$
   \sum_{k=0}^{q-1} r^k = \frac{1 - r^q}{1 - r} = \frac{1 - 1}{1 - r} = 0
   $$
   이 되어 모든 항이 완벽히 상쇄된다. $\square$

양변을 $q$로 나누면 $\frac{1}{q}\sum_{k=0}^{q-1} \zeta_q^{mk}$는 $m$이 $q$의 배수일 때만 $1$을 출력하고 나머지 경우에는 $0$을 출력하는 대수적 스위치(지시함수 $\mathbf{1}_{q \mid m}$)가 된다. 수많은 자연수 중에서 원하는 나머지 조건만 족집게처럼 골라내는 푸리에 해석과 디리클레 지표 직교성([`02_analytic_number_theory`](../02_analytic_number_theory/README.md) 및 주증명 제2.1절)은 모두 이 등비급수 상쇄 원리의 변주이다.

---

## 3. 복소지수함수 $n^{-s}$의 해부: 진폭 감쇠와 로그 주파수

### 3.1 $2^{-(1/2 + 14.1347i)}$는 무엇을 뜻하는가?

고등학교에서는 $2^{-3} = \frac{1}{8}$이나 $9^{-1/2} = \frac{1}{3}$처럼 지수가 실수인 거듭제곱만 다루었다. 그렇다면 리만 제타 함수 $\zeta(s) = \sum_{n=1}^{\infty} n^{-s}$에 등장하는 $2^{-(1/2 + 14.1347i)}$처럼 **지수가 복소수인 거듭제곱은** 어떻게 정의할까?

> **자연로그 기호 안내 ($\log x$)**: 고등학교 교과서에서는 상용로그를 $\log x$, 자연로그를 $\ln x$로 구분해 쓰지만, 대학 이상의 순수수학과 본 프로젝트 전체에서는 밑이 $e$인 **자연로그(Natural logarithm)를 항상 $\log x$로 표기한다**($e^{\log n} = n$). 다른 밑이 필요할 때만 $\log_3 s$, $\log_p B$처럼 밑을 명시한다.

임의의 자연수 $n \ge 1$은 $n = e^{\log n}$으로 쓸 수 있으므로, 복소수 $s = \sigma + it$ ($\sigma, t \in \mathbb{R}$)에 대한 **복소 거듭제곱(Complex power)** $n^{-s}$를 2.2절의 복소지수함수를 통해 다음과 같이 정의한다.

$$
n^{-s} := e^{-s \log n} = e^{-(\sigma + it)\log n} = e^{-\sigma \log n} \cdot e^{-it \log n}
$$

여기서 첫 번째 인자 $A(n, \sigma) := e^{-\sigma \log n} = (e^{\log n})^{-\sigma} = n^{-\sigma}$는 양의 실수(진폭 크기)이고, 두 번째 인자 $U(n, t) := e^{-it \log n}$은 오일러 공식에 의해 단위원 위의 회전 인자(위상 방향)이다. 즉,

$$
n^{-s} = n^{-\sigma} \cdot \big(\cos(t\log n) - i\sin(t\log n)\big)
$$

이다. 이 분해식 하나에 제타 함수와 $L$-함수를 움직이는 두 가지 물리적 역할이 고스란히 담겨 있다.

1. **실수부 $\sigma = \operatorname{Re}(s)$는 막대기의 길이(진폭 감쇠)만 결정한다**:
   $|e^{-it\log n}| = 1$이므로 $n^{-s}$의 절댓값은 허수부 $t$와 완전히 무관하게 오직 실수부 $\sigma$만으로 결정된다.
   $$
   |n^{-s}| = n^{-\sigma} = \frac{1}{n^{\operatorname{Re}(s)}}
   $$
   예를 들어 $s = \frac{1}{2} + 14.1347i$일 때 $|2^{-s}| = 2^{-1/2} = \frac{1}{\sqrt{2}} \approx 0.7071$이다. 또한 무한급수 $\sum_{n=1}^{\infty} |n^{-s}| = \sum_{n=1}^{\infty} \frac{1}{n^\sigma}$는 고등학교 미적분의 적분판정법($\int_1^\infty x^{-\sigma}\,dx$가 $\sigma > 1$일 때만 유한값 $\frac{1}{\sigma - 1}$로 수렴함)에 의해 **$\operatorname{Re}(s) > 1$일 때 절대수렴한다.**
2. **허수부 $t = \operatorname{Im}(s)$는 로그 주파수 $\log n$으로 막대기를 회전시킨다**:
   $t = 0$(실수축)일 때는 모든 항 $n^{-\sigma} > 0$가 양의 실수축 오른쪽 한 방향으로만 나란히 더해지므로 합이 절대 $0$이 될 수 없다. 반면 허수부 $t$를 키우면 각 항 $n^{-s}$는 원점 주위를 각속도 $\log n$으로 시계 방향으로 회전한다($n = 1$은 $\log 1 = 0$이라 $1$에 고정되고, $n = 2, 3, 4, \dots$는 점점 빠른 속도로 돈다). 해석적 연속으로 확장된 임계선 $\sigma = \frac{1}{2}$ 위에서 특별한 높이 $t$(예: 첫 번째 영점 $t_1 \approx 14.134725\dots$)를 맞추면, 이 무수한 회전 화살표들이 기적적인 평형을 이루어 원점 $0$에서 정확히 상쇄된다. 그것이 바로 제타 함수와 $L$-함수의 **영점(Zero)이다.**

### 3.2 국소 오일러 인자 $1 - \chi(p)p^{-\rho}$의 무영점 부등식

머리말에서 보았듯 디리클레 $L$-함수는 각 소수 $p$마다 하나씩 대응하는 **국소 오일러 인자(Local Euler factor)** $(1 - \chi(p)p^{-s})^{-1}$들의 곱과 연결된다. 주증명에서는 유한 개의 소수들에 대한 인자 $(1 - \chi(p)p^{-\rho})$를 떼어 내거나 붙일 때, 이 인자가 우리가 관심 있는 영역에서 절대 $0$이 되지 않음을 확인해야 한다. 지금까지 배운 역삼각부등식(정리 1.2)과 복소 거듭제곱의 크기 공식을 결합하면 이 사실을 아주 초등적으로 증명할 수 있다.

**정리 1.5 (국소 오일러 인자의 우반평면 무영점성)**
소수 $p \ge 2$와 절댓값이 $1$ 이하인 복소수 $\alpha \in \mathbb{C}$ ($|\alpha| \le 1$, 예: 디리클레 지표 값 $\alpha = \chi(p)$)를 고정하자.
1. 실수부가 양수인 모든 복소수 $\rho \in \mathbb{C}$ ($\operatorname{Re}(\rho) > 0$)에 대하여 다음 부등식이 성립한다.
   $$
   |1 - \alpha p^{-\rho}| \ge 1 - |\alpha| p^{-\operatorname{Re}(\rho)} \ge 1 - 2^{-\operatorname{Re}(\rho)} > 0
   $$
   따라서 반평면 $\operatorname{Re}(\rho) > 0$ 전체에서 $1 - \alpha p^{-\rho} \neq 0$이다.
2. 나아가 $|\alpha| \le 1$일 때 만약 $1 - \alpha p^{-s} = 0$이 되는 점 $s \in \mathbb{C}$가 존재한다면, 반드시 $|\alpha| = 1$이고 $\operatorname{Re}(s) = 0$이어야 한다(즉, 영점은 오직 허수축 위에만 놓일 수 있다).

**증명.**
(1) 복소수 $z := \alpha p^{-\rho}$의 크기를 계산하자. 정리 1.1(2)와 3.1절의 크기 공식에 의해
$$
|z| = |\alpha| \cdot |p^{-\rho}| = |\alpha| p^{-\operatorname{Re}(\rho)}
$$
이다. 가정에서 $|\alpha| \le 1$, $p \ge 2$, $\operatorname{Re}(\rho) > 0$이므로 지수·거듭제곱의 단조성에 의해 $p^{\operatorname{Re}(\rho)} \ge 2^{\operatorname{Re}(\rho)} > 2^0 = 1$이다. 역수를 취하면 $0 < p^{-\operatorname{Re}(\rho)} \le 2^{-\operatorname{Re}(\rho)} < 1$이므로
$$
|z| = |\alpha| p^{-\operatorname{Re}(\rho)} \le 1 \cdot 2^{-\operatorname{Re}(\rho)} < 1
$$
을 얻는다. 이제 정리 1.2(2)의 역삼각부등식 $|1 - z| \ge 1 - |z|$를 적용하면
$$
|1 - \alpha p^{-\rho}| \ge 1 - |\alpha| p^{-\operatorname{Re}(\rho)} \ge 1 - 2^{-\operatorname{Re}(\rho)} > 0
$$
이므로 $1 - \alpha p^{-\rho} \neq 0$이다.
(2) 만약 $1 - \alpha p^{-s} = 0$이면 $\alpha p^{-s} = 1$이므로 양변의 절댓값을 취하면 $|\alpha| p^{-\operatorname{Re}(s)} = 1$이다. 만약 $\alpha = 0$이면 좌변이 $0 \neq 1$이라 모순이므로 $0 < |\alpha| \le 1$이다. 따라서 $p^{\operatorname{Re}(s)} = |\alpha| \le 1$로부터 $\operatorname{Re}(s) \le 0$이어야 한다. 그런데 만약 $|\alpha| < 1$이라면 디리클레 지표에서는 $\alpha = \chi(p) = 0$뿐이고(일반적인 $|\alpha| \le 1$에서도 $|\alpha| = 1$인 단위근인 경우를 기준으로 보면), 특히 디리클레 지표 값 $\chi(p)$는 항상 $0$이거나 단위근($|\chi(p)| = 1$)이므로 $|\chi(p)| = 1$이 강제되어 $p^{-\operatorname{Re}(s)} = 1$, 즉 $-\operatorname{Re}(s)\log p = 0$에서($\log p \ge \log 2 > 0$) $\operatorname{Re}(s) = 0$을 얻는다. $\square$

---

## 4. 이 단원을 마치면 바로 읽을 수 있는 주증명(`main_proof/`) 대목

방금 다진 기초만으로도 [`main_proof/`](../../main_proof/README.md)의 시작과 끝을 장식하는 두 핵심 대목의 기하학적·대수적 논리를 직접 읽어 낼 수 있다.

1. **제1장 1.2절 명제 1.3 증명 (우반평면 무영점성 $\implies$ 임계선 정리)**:
   - 임계띠 조건 $0 < \operatorname{Re}(s) < 1$이 주어지면 왜 자동으로 "비원시 지표의 국소 오일러 인자 영점들이 제외되는가"? 정리 1.5(2)에서 증명했듯이 국소 오일러 인자 $1 - \chi(p)p^{-s}$의 영점은 오직 허수축 $\operatorname{Re}(s) = 0$ 위에만 생길 수 있는데, $0 < \operatorname{Re}(s) < 1$이면 $\operatorname{Re}(s) \neq 0$이므로 임계띠 내부에는 그런 부수적 영점이 절대 침범하지 못한다.
   - 이어서 함수방정식으로 $L(1 - s, \chi^{-1}) = 0$을 얻은 뒤, 우반평면 무영점 가정을 $s$와 $1 - s$에 각각 적용해 $\operatorname{Re}(s) \le \frac{1}{2}$과 $1 - \operatorname{Re}(s) = \operatorname{Re}(1 - s) \le \frac{1}{2}$을 이끌어 내고 $\operatorname{Re}(s) = \frac{1}{2}$로 조이는 과정은 1.2절에서 살펴본 거울 대칭 산술 그대로이다.
2. **제4장 4.3절 주정리 1.1·1.2의 최종 완결 증명 (Final Closure Proof)**:
   - 증명의 대단원에서 법 $q$의 지표 $\chi$를 배수 법 $q_0 = 18480 q$의 유도 지표 $\tilde{\chi}$로 올려 $\operatorname{Re}(\rho) > \frac{1}{2}$에서 $L(\rho, \tilde{\chi}) \neq 0$을 먼저 얻는다. 이때 두 $L$-함수 사이에는 유한 개의 소수 인자 차이인
     $$
     L(\rho, \tilde{\chi}) = L(\rho, \chi) \prod_{\substack{p \mid q_0 \\ p \nmid q}} \big(1 - \chi(p)p^{-\rho}\big)
     $$
     가 성립한다. $\operatorname{Re}(\rho) > \frac{1}{2} > 0$이므로 정리 1.5(1)에 의해 유한 곱의 각 인자 $1 - \chi(p)p^{-\rho}$는 절대 $0$이 아니다. 곱해서 $0$이 아닌데 오른쪽 유한 곱이 $0$이 아니므로, 즉시 원래 함수도 $L(\rho, \chi) \neq 0$이라는 최종 결론이 도출된다.

다음 단원인 [`02_modular_arithmetic_and_primes.md`](./02_modular_arithmetic_and_primes.md)에서는 방금 등장한 $q_0 = 18480 q$와 나머지 조건들이 작동하는 무대인 가우스의 합동식과 르장드르 기호를 살펴본다.
