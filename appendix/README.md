# 부록: 고전 정리 출처 및 심화 해설 (`appendix/`)

이 디렉토리는 [`textbook/`](../textbook/README.md)과 [`main_proof/`](../main_proof/README.md)에서 논리의 큰 줄기를 해치지 않기 위해 **"언제 누구에 의해 증명된 정리인지"** 밝히고 넘어간 기존의 수학 정리들과 핵심 배경 용어들을 주제별로 모아 출처와 함께 해설하는 공간이다.

---

## 작성 및 활용 원칙

1. **명확한 출처 표기**: 각 문서는 해당 정리를 최초로 확립하거나 본 증명(`GRH_Proof_EN.tex`)이 직접 인용하는 원전 논문·표준 교과서 출처(저자, 연도, 문헌명)를 상단에 명시한다.
2. **확장 가능한 계층적 증명 해설**: 수백 페이지에 달하는 현대 수학 정리(예: 아서-셀베르그 대각합 공식, 해리스-테일러 갈루아 표현 구성 등)를 공리부터 바닥까지 전부 재증명하지 않는다. 대신 **정리의 정확한 가정과 결론**, **왜 이 정리가 성립하는지에 대한 핵심 증명 스케치와 직관**, **주증명에서 어떤 매개변수로 대입되는지를** 또렷한 단계로 서술하여, 독자가 특정 단계를 더 깊이 파고들고 싶을 때 AI에게 해당 줄을 바로 질문해 설명을 무한히 확장할 수 있도록 구성한다.
3. **점진적 구축**: 처음부터 모든 부록 파일을 미리 채워 넣지 않고, `textbook/`과 `main_proof/`의 각 단원을 작성해 나갈 때 실제로 참조 링크가 걸리는 정리부터 하나씩 추가한다.

---

## 하위 디렉토리 구성

| 디렉토리 | 수록 범위 | 주요 연결 파트 |
| :--- | :--- | :--- |
| [`01_analytic_theorems/`](./01_analytic_theorems/README.md) | 해석학 및 고전 해석적 정수론 정리 | `textbook/01~03`, `main_proof` 1~3장 |
| [`02_algebra_and_geometry_theorems/`](./02_algebra_and_geometry_theorems/README.md) | 대수학, 선형대수, 수의 기하학, 조합론·최적화 정리 | `textbook/00, 03, 04, 06, 07`, `main_proof` 3, 5, 6장 |
| [`03_automorphic_and_theta_theorems/`](./03_automorphic_and_theta_theorems/README.md) | 타원곡선 CM 이론, 세타 대응, 보형 표현론, 대각합 공식 | `textbook/05~08`, `main_proof` 5~7장 |
| [`04_galois_and_padic_hodge_theorems/`](./04_galois_and_padic_hodge_theorems/README.md) | 갈루아 표현, 이와사와·셀머 이론, $p$-진 호지 이론 | `textbook/08`, `main_proof` 7장 |
| [`05_glossary_and_symbols/`](./05_glossary_and_symbols/README.md) | 전역 기호 사전(Table 3.1 확장) 및 한-영 수학 용어 대조표 | 전 장 공통 참조 |

---

> 전체 프로젝트 조감도와 독서 가이드는 루트 [`README.md`](../README.md)를 참고한다.
