# 시각 자료 생성 스크립트 (`src/`)

이 디렉토리는 [`textbook/`](../textbook/README.md) 및 [`main_proof/`](../main_proof/README.md) 본문 이해를 돕기 위해 `img/` 아래에 삽입되는 그래프와 기하 도표를 생성하는 파이썬 코드를 관리한다.

## 구조

- [`plot_style.py`](./plot_style.py): 한국어 폰트, Computer Modern 수식 폰트, 공통 색상 팔레트 및 축 스타일을 정의하는 공용 모듈이다.
- [`00_bridge/generate_figures.py`](./00_bridge/generate_figures.py): [`textbook/00_bridge/`](../textbook/00_bridge/README.md) 4개 단원의 시각 자료 7종을 `img/00_bridge/`에 렌더링한다.
- [`01_complex_analysis/generate_figures.py`](./01_complex_analysis/generate_figures.py): [`textbook/01_complex_analysis/`](../textbook/01_complex_analysis/README.md) 3개 단원의 시각 자료 4종을 `img/01_complex_analysis/`에 렌더링한다.
- [`02_analytic_number_theory/generate_figures.py`](./02_analytic_number_theory/generate_figures.py): [`textbook/02_analytic_number_theory/`](../textbook/02_analytic_number_theory/README.md) 4개 단원의 시각 자료 4종을 `img/02_analytic_number_theory/`에 렌더링한다.
- [`03_algebraic_number_theory/generate_figures.py`](./03_algebraic_number_theory/generate_figures.py): [`textbook/03_algebraic_number_theory/`](../textbook/03_algebraic_number_theory/README.md) 3개 단원의 시각 자료 4종을 `img/03_algebraic_number_theory/`에 렌더링한다.
- [`04_padic_and_adelic_heights/generate_figures.py`](./04_padic_and_adelic_heights/generate_figures.py): [`textbook/04_padic_and_adelic_heights/`](../textbook/04_padic_and_adelic_heights/README.md) 3개 단원의 시각 자료 3종을 `img/04_padic_and_adelic_heights/`에 렌더링한다.
- [`main_proof/generate_figures.py`](./main_proof/generate_figures.py): [`main_proof/`](../main_proof/README.md) 1부([제1장](../main_proof/01_introduction_and_main_results.md)·[제2장](../main_proof/02_analytic_reduction.md)) 및 2부([제3장](../main_proof/03_admissible_data_and_lattice_heights.md)·[제4장](../main_proof/04_core_theorems_and_closure.md))의 시각 자료 7종을 `img/main_proof/`에 렌더링한다.

## 실행 방법

각 스크립트 상단에는 PEP 723 인라인 의존성 메타데이터(`matplotlib`, `numpy`)가 선언되어 있으므로 `uv`로 바로 실행하거나, 패키지가 설치된 파이썬 환경에서 직접 실행할 수 있다.

```bash
uv run src/00_bridge/generate_figures.py
```

또는 가상환경 파이썬으로 직접 실행한다.

```bash
python src/00_bridge/generate_figures.py
```
