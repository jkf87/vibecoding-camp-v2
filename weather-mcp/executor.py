#!/usr/bin/env python3
"""
Weather Executor Module
날씨 데이터 조회 및 처리를 담당하는 실행 모듈
"""

import httpx
from datetime import datetime
from typing import Dict, Tuple, Optional
from dataclasses import dataclass


@dataclass
class WeatherData:
    """날씨 데이터를 담는 데이터 클래스"""
    city: str
    temperature: float
    humidity: int
    wind_speed: float
    weather_code: int
    weather_description: str
    timestamp: str

    def to_formatted_string(self) -> str:
        """날씨 데이터를 보기 좋은 문자열로 포맷"""
        return f"""
🌤️ {self.city} 날씨 정보
━━━━━━━━━━━━━━━━━━━━
🌡️  온도: {self.temperature}°C
💧 습도: {self.humidity}%
💨 풍속: {self.wind_speed} km/h
☁️  날씨: {self.weather_description}
━━━━━━━━━━━━━━━━━━━━
📅 조회 시간: {self.timestamp}
        """.strip()


class WeatherExecutor:
    """날씨 데이터를 조회하고 처리하는 실행 클래스"""

    # 주요 도시 좌표 (위도, 경도)
    CITIES: Dict[str, Tuple[float, float]] = {
        "서울": (37.5665, 126.9780),
        "부산": (35.1796, 129.0756),
        "인천": (37.4563, 126.7052),
        "대구": (35.8714, 128.6014),
        "대전": (36.3504, 127.3845),
        "광주": (35.1595, 126.8526),
        "울산": (35.5384, 129.3114),
        "제주": (33.4996, 126.5312),
    }

    # WMO 날씨 코드 매핑
    WEATHER_CODES: Dict[int, str] = {
        0: "맑음",
        1: "대체로 맑음",
        2: "부분적으로 흐림",
        3: "흐림",
        45: "안개",
        48: "서리 안개",
        51: "가벼운 이슬비",
        53: "보통 이슬비",
        55: "강한 이슬비",
        61: "약한 비",
        63: "보통 비",
        65: "강한 비",
        71: "약한 눈",
        73: "보통 눈",
        75: "강한 눈",
        77: "진눈깨비",
        80: "약한 소나기",
        81: "보통 소나기",
        82: "강한 소나기",
        85: "약한 눈 소나기",
        86: "강한 눈 소나기",
        95: "뇌우",
        96: "약한 우박을 동반한 뇌우",
        99: "강한 우박을 동반한 뇌우",
    }

    def __init__(self, api_url: str = "https://api.open-meteo.com/v1/forecast"):
        """
        WeatherExecutor 초기화

        Args:
            api_url: Open-Meteo API URL
        """
        self.api_url = api_url
        self.timezone = "Asia/Seoul"

    def is_city_supported(self, city: str) -> bool:
        """
        도시가 지원되는지 확인

        Args:
            city: 도시 이름

        Returns:
            지원 여부
        """
        return city in self.CITIES

    def get_available_cities(self) -> list[str]:
        """
        사용 가능한 도시 목록 반환

        Returns:
            도시 이름 리스트
        """
        return list(self.CITIES.keys())

    def get_weather_description(self, code: int) -> str:
        """
        WMO 날씨 코드를 한글 설명으로 변환

        Args:
            code: WMO 날씨 코드

        Returns:
            날씨 설명
        """
        return self.WEATHER_CODES.get(code, f"알 수 없는 날씨 (코드: {code})")

    async def fetch_weather(self, city: str) -> Optional[WeatherData]:
        """
        특정 도시의 날씨 정보를 API에서 조회

        Args:
            city: 도시 이름

        Returns:
            WeatherData 객체 또는 None (오류 시)
        """
        if not self.is_city_supported(city):
            raise ValueError(f"'{city}'은(는) 지원하지 않는 도시입니다.")

        lat, lon = self.CITIES[city]

        params = {
            "latitude": lat,
            "longitude": lon,
            "current": "temperature_2m,relative_humidity_2m,weather_code,wind_speed_10m",
            "timezone": self.timezone
        }

        try:
            async with httpx.AsyncClient(timeout=10.0) as client:
                response = await client.get(self.api_url, params=params)
                response.raise_for_status()
                data = response.json()

            current = data["current"]
            weather_code = current["weather_code"]

            return WeatherData(
                city=city,
                temperature=current["temperature_2m"],
                humidity=current["relative_humidity_2m"],
                wind_speed=current["wind_speed_10m"],
                weather_code=weather_code,
                weather_description=self.get_weather_description(weather_code),
                timestamp=datetime.now().strftime('%Y-%m-%d %H:%M:%S')
            )

        except httpx.TimeoutException:
            raise Exception(f"날씨 API 요청 시간 초과: {city}")
        except httpx.HTTPStatusError as e:
            raise Exception(f"날씨 API HTTP 오류: {e.response.status_code}")
        except Exception as e:
            raise Exception(f"날씨 정보를 가져오는 중 오류 발생: {str(e)}")

    async def get_weather(self, city: str) -> str:
        """
        특정 도시의 날씨 정보를 문자열로 반환

        Args:
            city: 도시 이름

        Returns:
            포맷된 날씨 정보 문자열
        """
        try:
            weather_data = await self.fetch_weather(city)
            return weather_data.to_formatted_string()
        except ValueError as e:
            available_cities = ", ".join(self.get_available_cities())
            return f"❌ {str(e)} 사용 가능한 도시: {available_cities}"
        except Exception as e:
            return f"❌ {str(e)}"

    async def compare_weather(self, city1: str, city2: str) -> str:
        """
        두 도시의 날씨를 비교

        Args:
            city1: 첫 번째 도시
            city2: 두 번째 도시

        Returns:
            비교 결과 문자열
        """
        try:
            weather1 = await self.fetch_weather(city1)
            weather2 = await self.fetch_weather(city2)

            temp_diff = abs(weather1.temperature - weather2.temperature)
            warmer_city = city1 if weather1.temperature > weather2.temperature else city2

            return f"""
🌍 도시별 날씨 비교
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━

📍 {city1}
   🌡️  온도: {weather1.temperature}°C
   💧 습도: {weather1.humidity}%
   ☁️  날씨: {weather1.weather_description}

📍 {city2}
   🌡️  온도: {weather2.temperature}°C
   💧 습도: {weather2.humidity}%
   ☁️  날씨: {weather2.weather_description}

━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
📊 비교 결과:
   • {warmer_city}이(가) {temp_diff:.1f}°C 더 따뜻합니다
   • 습도 차이: {abs(weather1.humidity - weather2.humidity)}%

📅 조회 시간: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}
            """.strip()

        except Exception as e:
            return f"❌ 날씨 비교 중 오류 발생: {str(e)}"

    def format_city_list(self) -> str:
        """
        사용 가능한 도시 목록을 포맷

        Returns:
            포맷된 도시 목록 문자열
        """
        cities_list = "\n".join([f"• {city}" for city in self.get_available_cities()])
        return f"""
📍 날씨 조회 가능한 도시 목록:
━━━━━━━━━━━━━━━━━━━━
{cities_list}
━━━━━━━━━━━━━━━━━━━━
사용 방법: get_weather(city="도시이름")
        """.strip()


# 싱글톤 인스턴스
_executor_instance: Optional[WeatherExecutor] = None


def get_executor() -> WeatherExecutor:
    """
    WeatherExecutor 싱글톤 인스턴스를 반환

    Returns:
        WeatherExecutor 인스턴스
    """
    global _executor_instance
    if _executor_instance is None:
        _executor_instance = WeatherExecutor()
    return _executor_instance
