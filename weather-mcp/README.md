# Weather MCP Server

간단한 날씨 확인용 MCP 서버입니다.

## 기능

- `get_weather(city)`: 특정 도시의 현재 날씨 정보 조회
- `list_cities()`: 조회 가능한 도시 목록 확인

## 지원 도시

서울, 부산, 인천, 대구, 대전, 광주, 울산, 제주

## 설치 방법

### Claude Code에 설치 (권장)

#### 방법 1: 프로젝트에 .mcp.json 추가 (팀 공유용)

이 프로젝트에는 이미 `.mcp.json` 파일이 포함되어 있습니다. 다음 명령어로 의존성만 설치하면 됩니다:

```bash
pip install -r requirements.txt
```

Claude Code를 프로젝트 디렉토리에서 실행하면 자동으로 weather-server가 인식됩니다.

#### 방법 2: 명령어로 추가

```bash
# 프로젝트 스코프 (현재 프로젝트에만)
claude mcp add --scope project weather-server python3 -m mcp.server.fastmcp run $(pwd)/server.py

# 또는 사용자 스코프 (모든 프로젝트에서 사용)
claude mcp add --scope user weather-server python3 -m mcp.server.fastmcp run /Users/conanssam-m4/mcp-1112-2/weather-mcp/server.py
```

### Claude Desktop에 설치

#### 1. 의존성 설치

```bash
pip install -r requirements.txt
```

#### 2. Claude Desktop에 MCP 서버 추가

Claude Desktop의 설정 파일을 수정하세요:

**macOS**: `~/Library/Application Support/Claude/claude_desktop_config.json`
**Windows**: `%APPDATA%\Claude\claude_desktop_config.json`

설정 파일에 다음 내용을 추가:

```json
{
  "mcpServers": {
    "weather-server": {
      "command": "/Library/Frameworks/Python.framework/Versions/3.13/bin/python3",
      "args": [
        "-m",
        "mcp.server.fastmcp",
        "run",
        "/Users/conanssam-m4/mcp-1112-2/weather-mcp/server.py"
      ],
      "env": {}
    }
  }
}
```

**⚠️ 주의사항**:
- `command`의 Python 경로를 본인의 시스템에 맞게 수정하세요
- `args`의 마지막 경로를 server.py의 실제 절대 경로로 수정하세요

### 3. Python 경로 확인

터미널에서 다음 명령어로 Python 경로를 확인하세요:

```bash
which python3
```

### 4. Claude Desktop 재시작

설정 파일을 저장한 후 Claude Desktop을 재시작하면 날씨 서버를 사용할 수 있습니다.

## 직접 테스트

MCP 서버를 직접 테스트하려면:

```bash
python3 test_weather.py
```

## 사용 예시

Claude Desktop에서:

```
서울 날씨 알려줘
```

또는

```
부산과 제주의 날씨를 비교해줘
```

## API

이 서버는 [Open-Meteo API](https://open-meteo.com/)를 사용합니다 (무료, API 키 불필요).
