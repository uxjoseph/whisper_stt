#!/bin/bash

# Whisper 음성 텍스트 변환기 실행 스크립트
# 항상 가상환경을 사용하여 실행합니다

echo "🎤 Whisper 음성 텍스트 변환기 시작 중..."
echo ""

# 현재 디렉토리를 스크립트 위치로 변경
cd "$(dirname "$0")"

# 가상환경이 있는지 확인
if [ ! -d ".venv" ]; then
    echo "❌ 가상환경이 없습니다. 가상환경을 생성 중..."
    python3 -m venv .venv
    echo "✅ 가상환경 생성 완료"
fi

# 가상환경 활성화
echo "🔄 가상환경 활성화 중..."
source .venv/bin/activate

# 필요한 패키지 설치 확인
if ! python -c "import customtkinter" 2>/dev/null; then
    echo "📦 필요한 패키지를 설치 중..."
    pip install -r requirements.txt
fi

# Python 버전과 환경 확인
echo "🐍 Python 경로: $(which python)"
echo "📍 현재 디렉토리: $(pwd)"
echo ""

# 앱 실행
echo "🚀 앱 실행 중..."
python src/main.py

echo ""
echo "👋 앱이 종료되었습니다."


