# skala-pythonn

1. venv 활성화 상태에서 requirements.txt로 설치 완료
￼
2. 3개 API 모두 asyncio.gather()로 동시 수집, 응답 정상 확인

[중간과정] 현재 API 3개는 데이터 구조가 완전히 다르므로 Pydantic 모델 하나로 만들면 안 되기 때문에 schema.py 파일을 열고 API별 모델 3개를 만들었습니다.
￼
3. CSV·Parquet 모두 저장, 성능 측정 결과 출력

4. 타입 오류 시 예외 처리 포함

5. Pydantic v2 모델 정의
￼
6. pytest 1건 이상 통과, ruff check 오류 없음

7. 코드를 추가하여 가독성 좋게 수정하고 비교