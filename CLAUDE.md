# CLAUDE.md

This file provides guidance to Claude Code (claude.ai/code) when working with code in this repository.

## 프로젝트

"사내 규정 도우미": OpenAI 모델을 쓰는 FastAPI 백엔드와 Streamlit UI, 그리고 자체 평가 도구로 이루어져 있다. 장별로 쌓아 가는 학습용 저장소이기도 하다. 주석, docstring, 로그, 프롬프트, 사용자에게 보이는 문구는 한국어로 쓴다.

## 명령어

모두 저장소 루트에서 실행한다(`data/`, `evals/` 경로가 작업 디렉터리 기준이다). 린터, 포매터, 빌드 단계는 설정되어 있지 않다.

```bash
uv sync                                            # 설치 (Python 3.13)

uv run uvicorn app.main:app --reload               # API (127.0.0.1:8000)
uv run streamlit run ui.py                         # UI (API가 켜져 있어야 한다)

uv run pytest tests/test_graders.py                # 빠른 테스트 (LLM 호출·API 키 없음)
uv run pytest tests/test_graders.py::test_wrong_category_fails   # 테스트 하나만
uv run pytest                                      # test_eval.py도 실행된다: 실제 LLM 호출, 비용 발생
                                                   # (통과 기준: MIN_PASS_RATE, 기본 0.8)

uv run python -m evals.run_eval --runs 3 --label 이름   # 전체 평가 (비용 발생). --with-rules는 data/regulations.txt를 넣는다
uv run python -m evals.compare evals/results/A.json evals/results/B.json   # 1회차끼리만 비교

uv run python -m step03.split_articles             # 실습 스크립트: `app.` import를 위해 -m으로 실행
```

설정은 `.env`에서 읽는다(`.env.example` 참고, 기본값은 `app/config.py`). 쓰지 않는 변수는 빈 값으로 두지 말고 지운다. `MAX_OUTPUT_TOKENS=`나 `HISTORY_TOKEN_BUDGET=`가 비어 있으면 import 시점의 `int()`에서 실패한다.

## 구조

**채팅 요청 흐름** (`app/routers/chat.py`): 세션 대화 불러오기(`data/conversations/`에 `session_id`별 JSON) → 질문 추가 → `trim_by_tokens`로 `HISTORY_TOKEN_BUDGET`에 맞게 자르기 → `generate_answer` → 시스템 프롬프트가 유출된 답변이면 교체 → `check_answer` → 저장 → 응답. 인젝션 탐지와 `check_answer`는 경고 로그만 남기고 차단하지 않는다.

**하나의 구조화 출력 규격.** 모델은 `ChatAnswer`(`app/schemas.py`) 모양으로 답해야 한다. 이 `Field` 설명은 프롬프트의 일부라서 고치면 모델 동작이 달라진다. 같은 구조를 guards, 규칙 채점기, API 응답, UI가 함께 쓴다.

**LLM 호출**은 LangChain `ChatOpenAI`(Responses API)를 거친다. 답변은 `app/llm.py`, 채점은 `app/judge.py`(같은 모델, 더 높은 추론 강도)가 맡는다. SDK 오류는 `LLMError`로 바뀌고 API는 이를 503으로 돌려준다.

**프롬프트**는 `prompts/*.md`에 있고 `load_prompt`가 채운다. `{{키}}`가 남아 있으면 예외가 난다.

**평가** (`evals/`)는 `dataset.jsonl`의 문항마다 스키마 → 규칙 채점 → LLM 채점 순서로 진행하며, 처음 실패한 단계에서 멈춘다. 채팅 라우터를 거치지 않고 메시지를 직접 조립한다. 문항에 `context`가 있으면 `※`로 시작하는 줄을 지운 뒤 `prompts/grounded.md`로 넣는다. 답변 생성, 규칙 검사, 채점자는 반드시 같은 근거를 봐야 한다. `evals/graders.py`가 judge를 지연 import하는 것은 규칙 채점 테스트가 API 키 없이 돌게 하기 위해서다.

**RAG는 아직 연결되지 않았다.** `app/rag/`는 txt/pdf/docx/hwp를 읽고(`HWPLoader`는 직접 만든 것) `split_by_article`로 `제n조` 하나를 청크 하나로 만들지만, `step03/` 스크립트에서만 쓴다. 그래서 실행 중인 앱에는 규정 본문이 없어 대부분 "찾을 수 없습니다"라고 답한다.

## 주의할 점

- 모델 가격이 `evals/run_eval.py`와 `app/cost.py`에 중복되어 있다. `app/cost.py`는 import만 해도 출력이 나온다.
- `step01/`~`step03/`은 실습 코드로 애플리케이션의 일부가 아니다. `app/chat_utils.py`와 `app/routers/memos.py`(메모리 저장소)도 초기 실습이며 채팅 흐름과 별개다.
- 평가 결과는 `README.md`의 점수표에 기록한다.
