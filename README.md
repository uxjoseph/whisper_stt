# Whisper + gpt-oss-20b 음성 요약기

OpenAI Whisper와 gpt-oss-20b 모델을 사용한 음성 파일 텍스트 변환 및 AI 요약 프로그램입니다.

## 🎯 주요 기능

### 1. GUI 앱 (main.py)
- 🎤 **음성/영상 파일을 텍스트로 변환** (Whisper 사용)
- 🤖 **AI 요약 기능** (llama3.1:8b 모델 사용)
- 💾 **TXT/SRT 형식으로 저장**
- 🎨 **직관적인 GUI 인터페이스**

### 2. CLI 테스트 도구 (test_summarizer.py)
- 명령줄에서 간단하게 음성 변환 + 요약 테스트
- 통계 정보 제공 (압축률 등)

## 🔧 설치 및 설정

### 1. Python 환경 설정
```bash
# 가상환경 활성화
source .venv/bin/activate

# 의존성 설치
pip install -r requirements.txt
```

### 2. Ollama 설정 (요약 기능용)
```bash
# Ollama 설치 (macOS)
brew install ollama

# Ollama 서버 시작
ollama serve

# llama3.1 모델 설치 (더 안정적)
ollama pull llama3.1:8b
```

## 🚀 사용법

### 🎯 간편 실행 (권장)
```bash
# my_python_app 폴더에서 실행
./run.sh
```

### 🛠️ 수동 실행 (고급 사용자)
```bash
# 가상환경 활성화 후 실행
source .venv/bin/activate
python src/main.py
```

> **⚠️ 중요**: 반드시 가상환경을 사용해야 합니다. 시스템 Python으로 실행하면 패키지 충돌이 발생합니다.

#### 사용 순서:
1. **파일 선택**: "음성/영상 파일 선택하기" 버튼 클릭
2. **변환 시작**: "음성 텍스트 변환 시작" 버튼 클릭
3. **요약 생성**: 변환 완료 후 "요약하기" 버튼 클릭
4. **결과 저장**: "TXT로 저장" 또는 "SRT로 저장" 버튼 클릭

### CLI 테스트 도구
```bash
python test_summarizer.py <음성파일경로>

# 예시
python test_summarizer.py sample.mp3
```

## 📁 지원 파일 형식

### 음성/영상 파일
- **음성**: MP3, WAV, M4A, FLAC, AAC
- **영상**: MP4, AVI, MOV, MKV

### 출력 형식
- **TXT**: 순수 텍스트
- **SRT**: 타임스탬프 포함 자막 파일

## 🎨 UI 특징

- ✅ **깔끔한 디자인**: 하얀 배경, 검은 버튼
- ✅ **진행률 표시**: 실시간 변환 진행률
- ✅ **결과 구분**: 변환 결과와 요약 결과 분리 표시
- ✅ **색상 구분**: 요약 섹션은 녹색 테마

## 🔧 기술 스택

- **GUI 프레임워크**: CustomTkinter
- **음성 변환**: OpenAI Whisper (base 모델)
- **AI 요약**: llama3.1:8b (Ollama API)
- **비동기 처리**: Threading

## 📊 API 사양

### Ollama API 요청 형식
```json
{
  "model": "llama3.1:8b",
  "messages": [
    {"role": "system", "content": "너는 한국어 요약 전문가입니다."},
    {"role": "user", "content": "다음 텍스트를 요약해주세요:\n\n{본문}"}
  ],
  "stream": false,
  "options": {
    "temperature": 0.7,
    "max_tokens": 500
  }
}
```

### 응답 형식
```json
{
  "message": {
    "content": "요약된 텍스트 내용..."
  }
}
```

## 🐛 문제 해결

### Ollama 연결 오류
```bash
# Ollama 서버 상태 확인
ollama list

# 서버 재시작
ollama serve
```

### 모델 다운로드 오류
```bash
# 모델 수동 설치
ollama pull llama3.1:8b

# 설치된 모델 확인
ollama list
```

### 음성 변환 오류
- 파일 형식이 지원되는지 확인
- 파일이 손상되지 않았는지 확인
- 충분한 디스크 공간이 있는지 확인

## 📝 개발 정보

- **버전**: 1.0.0
- **개발자**: Assistant
- **라이선스**: MIT

## 🎯 향후 계획

- [ ] 다양한 AI 모델 지원
- [ ] 배치 처리 기능
- [ ] 클라우드 API 연동
- [ ] 다국어 지원 확대
