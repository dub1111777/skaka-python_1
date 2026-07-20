"""
[DAY1 종합실습]
- 실무형 수집·검증·품질 파이프라인

작성자 : 광주캠퍼스_4반_황가영
작성일 : 2026-07-20

프로그램 설명
1) 환경 준비
- venv 생성 및 활성화 후 필요한 패키지를 requirements.txt로 관리하여 설치
2) 비동기 수집
- asyncio + httpx를 사용해 위 3개 API를 동시에 수집하는 파이프라인 작성
(asyncio.gather() 활용)
3) 스키마 검증
- 수집한 JSON에서 필요한 필드를 추출하여 Pydantic v2 모델로 타입·범위 검증
4) 저장 및 성능 비교
- 검증 통과한 데이터를 CSV와 Parquet 두 형식으로 저장하고 읽기/쓰기 시간 측정·비교
5) 테스트 및 Git 커밋
- pytest로 스키마 검증 테스트 작성, ruff로 코드 스타일 검사 결과 정리
"""

#----------------------
#비동기 수집
#----------------------
import asyncio
import httpx

#----------------------
#검증 추가
from schema import Weather, Country, IPInfo
#----------------------
from pydantic import ValidationError

import pandas as pd
import time
import os

API_URLS = [
    "https://api.open-meteo.com/v1/forecast?latitude=37.5665&longitude=126.9780&hourly=temperature_2m,precipitation_probability&forecast_days=3&timezone=Asia/Seoul",
    "https://countries.dev/alpha/KOR",
    "http://ip-api.com/json/8.8.8.8"
]

async def fetch(client, url):

    response = await client.get(url)

    response.raise_for_status()

    return response.json()

async def collect_data():

    async with httpx.AsyncClient() as client:

        tasks = [
            fetch(client, url)
            for url in API_URLS
        ]


        results = await asyncio.gather(
            *tasks
        )


    return results

if __name__ == "__main__":

    data = asyncio.run(
        collect_data()
    )

    try:
        weather_data = Weather(**data[0])
        country_data = Country(**data[1])
        ip_data = IPInfo(**data[2])

        print(weather_data)
        print(country_data)
        print(ip_data)

        # ---------------------
        # 딕셔너리 형태로 변경
        # ---------------------

        save_data = [
            weather_data.model_dump(),
            country_data.model_dump(),
            ip_data.model_dump()
        ]

        print(save_data)

        # ---------------------
        # CSV 저장
        # ---------------------

        os.makedirs(
            "data",
            exist_ok=True
        )

        df = pd.DataFrame(
            save_data
        )

        start = time.time()

        df.to_csv(
            "data/result.csv",
            index=False
        )

        csv_write_time = time.time() - start

        print(
            f"CSV 저장 시간 : {csv_write_time:.5f}초"
        )

        # ---------------------
        # Parquet 저장
        # ---------------------

        start = time.time()

        df.to_parquet(
            "data/result.parquet",
            index=False
        )

        parquet_write_time = time.time() - start

        print(
            f"Parquet 저장 시간 : {parquet_write_time:.5f}초"
        )

        # ---------------------
        # 읽기 시간 측정
        # ---------------------

        start = time.time()

        pd.read_csv(
            "data/result.csv"
        )

        csv_read_time = time.time() - start


        start = time.time()

        pd.read_parquet(
            "data/result.parquet"
        )

        parquet_read_time = time.time() - start


        print(
            f"CSV 읽기 시간 : {csv_read_time:.5f}초"
        )

        print(
            f"Parquet 읽기 시간 : {parquet_read_time:.5f}초"
        )

        # ---------------------
        # 파일 크기 측정
        # ---------------------

        csv_size = os.path.getsize(
            "data/result.csv"
        )

        parquet_size = os.path.getsize(
            "data/result.parquet"
        )


        print("\n성능 비교 결과")
        print("-" * 50)
        print(
            f"{'저장 형식':<10}{'쓰기(초)':<15}{'읽기(초)':<15}{'크기(bytes)':<15}"
        )
        print("-" * 50)


        print(
            f"{'CSV':<10}{csv_write_time:<15.5f}{csv_read_time:<15.5f}{csv_size:<15}"
        )

        print(
            f"{'Parquet':<10}{parquet_write_time:<15.5f}{parquet_read_time:<15.5f}{parquet_size:<15}"
        )


    except httpx.HTTPError as e:
        print("API 요청 실패")
        print(e)


    except ValidationError as e:
        print("스키마 검증 실패")
        print(e)
        exit()