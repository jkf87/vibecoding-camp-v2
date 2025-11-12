#!/usr/bin/env python3
"""날씨 조회 테스트 스크립트"""
import asyncio
import sys
import os

# server.py가 있는 디렉토리를 경로에 추가
sys.path.insert(0, os.path.dirname(__file__))

# server 모듈에서 함수 import
from server import get_weather, list_cities


async def main():
    print("=" * 50)
    print("🌤️  날씨 조회 서비스")
    print("=" * 50)
    print()

    # 사용 가능한 도시 목록 출력
    cities_info = await list_cities()
    print(cities_info)
    print()

    # 여러 도시의 날씨 조회
    cities_to_check = ["서울", "부산", "제주"]

    for city in cities_to_check:
        print(f"\n{'=' * 50}")
        weather_info = await get_weather(city)
        print(weather_info)
        print()

    print("=" * 50)


if __name__ == "__main__":
    asyncio.run(main())
