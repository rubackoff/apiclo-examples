# Pi와 Oh My Pi(OMP) 사용자 지정 API 설정

ApiClo에서 Claude 5.6, DeepSeek, GLM 모델을 사용하는 설정 예시입니다. 두 클라이언트의 구성 파일 형식과 API 키 환경 변수 표기가 다릅니다.

## 1. 설정 파일

| 클라이언트 | 기본 파일 위치 | 예시 |
|---|---|---|
| Pi | ~/.pi/agent/models.json | [JSON 설정](../pi.models.json) |
| Oh My Pi (OMP) | ~/.omp/agent/models.yml | [YAML 설정](../omp.models.yml) |

기존 providers 항목에 apiclo 공급자만 추가하세요. API 주소는 https://apiclo.com/v1, 프로토콜은 openai-completions입니다. Pi에서는 apiKey 값에 $APICLO_API_KEY를, OMP에서는 APICLO_API_KEY라는 변수 이름을 입력합니다.

터미널에서 환경 변수를 설정하세요. 다음 값은 예시이며 실제 키를 저장소에 올리지 마세요.

```bash
export APICLO_API_KEY="YOUR_APICLO_KEY"
```

Pi에서는 /model을 열고 apiclo/claude-sonnet-5-6을 선택합니다. OMP에는 다음 명령으로 모델 목록을 확인한 뒤 /model을 사용하세요.

```bash
omp models find apiclo
```

기존 세션이 다른 모델을 유지하는지 확인하고, 새 세션에서 짧은 텍스트 요청부터 테스트하세요.

## 2. 토큰 및 프롬프트 캐시 요금

2026년 12월 23일 기준 공개 요금 (USD/100만 토큰).

| 모델 ID | 입력 | 출력 | 캐시 읽기 | 5분 쓰기 | 1시간 쓰기 |
|---|---:|---:|---:|---:|---:|
| claude-sonnet-5-6 | 0.80 | 2.50 | 0.08 | 1.00 | 1.60 |
| claude-opus-5-6 | 1.20 | 3.00 | 0.15 | 1.50 | 2.40 |
| deepseek-v4.1-flash-1214 | 0.09 | 0.34 | 0.02 | — | — |
| glm-5.4 | 0.12 | 0.38 | 0.065 | — | — |

요금은 변경될 수 있으며 실제 계정의 요금은 다를 수 있습니다. dash(—)는 공개 데이터에 별도 쓰기 요금이 없다는 뜻입니다. [실시간 가격표](https://apiclo.com/pricing.json)를 읽는 계산 스크립트는 API 키 없이 실행할 수 있으며 모델 요청은 보내지 않습니다.

```bash
python cost.py claude-sonnet-5-6 --input 4000 --read 16000 --output 2000
```

위 예시의 공개 요금 기준 예상 비용은 $0.00948입니다. 클라이언트의 예상 비용과 실제 청구 금액은 다를 수 있으므로 계정의 사용 내역을 확인하세요.

## 3. 확인한 범위

Pi 설정은 공식 JSON 스키마로 검증했고 OMP YAML은 파싱 후 공개 공급자 문서와 대조했습니다. 네 정확한 모델 ID와 요금을 배포된 공개 카탈로그에서 확인했습니다. 이번 검증에 인증된 모델 호출은 포함되지 않았습니다. 도구나 이미지 입력, 캐시 적중 여부는 실제 요청에서 따로 확인해야 합니다.

- [Pi 공급자 문서](https://github.com/earendil-works/pi/blob/main/packages/coding-agent/docs/models.md)
- [OMP 공급자 문서](https://github.com/can1357/oh-my-pi/blob/main/docs/models.md)
- [ApiClo OMP 한국어 안내](https://apiclo.com/knowledge/oh-my-pi-api?lang=ko)
- [ApiClo Claude API 및 Claude Code 비용 계산기](https://apiclo.com/knowledge/claude-api-pricing?lang=ko#claude-cost-calculator)
- [코딩 모델 7종의 승인 작업당 실시간 비용 비교](https://apiclo.com/knowledge/agent-task-cost?lang=ko)
- [비용 계산 명령 및 측정 기록 양식](accepted-task-cost.md)

이 저장소는 독립 API 게이트웨이인 ApiClo 프로젝트에서 관리합니다.
