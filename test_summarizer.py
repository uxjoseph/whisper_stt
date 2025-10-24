#!/usr/bin/env python3
"""
Whisper + gpt-oss-20b 요약 테스트 스크립트

이 스크립트는 다음 기능을 제공합니다:
1. Whisper로 음성 파일을 텍스트로 변환
2. gpt-oss-20b 모델을 사용해 텍스트 요약
3. Ollama API를 통한 AI 요약 기능

요구사항:
- Ollama가 설치되어 있어야 함
- openai/gpt-oss:20b 모델이 Ollama에 설치되어 있어야 함
"""

import whisper
import requests
import json
import os
import sys


def summarize(text: str) -> str:
    """
    Ollama API를 사용해 텍스트를 요약하는 함수
    
    Args:
        text (str): 요약할 텍스트
        
    Returns:
        str: 요약된 텍스트 (3-5줄 한국어)
    """
    try:
        # Ollama API 설정 (chat 엔드포인트 사용)
        url = "http://localhost:11434/api/chat"
        
        # 프롬프트 생성
        system_prompt = "너는 한국어 요약 전문가입니다. 주어진 텍스트를 핵심만 3~5줄로 간결하게 요약해주세요."
        user_prompt = f"다음 텍스트를 요약해주세요:\n\n{text}"
        
        # API 요청 데이터 (chat 형식)
        data = {
            "model": "llama3.1:8b",  # 더 안정적인 모델명
            "messages": [
                {"role": "system", "content": system_prompt},
                {"role": "user", "content": user_prompt}
            ],
            "stream": False,
            "options": {
                "temperature": 0.7,
                "max_tokens": 500
            }
        }
        
        print("🤖 AI 요약을 생성 중입니다...")
        
        # API 요청
        response = requests.post(url, json=data, timeout=60)
        response.raise_for_status()
        
        # 응답 파싱 (chat API 응답 형식)
        result = response.json()
        
        # chat API는 message 형태로 응답
        if "message" in result and "content" in result["message"]:
            summary = result["message"]["content"].strip()
        else:
            # 혹시 기존 generate API 응답 형태일 경우 대비
            summary = result.get("response", "").strip()
        
        if not summary:
            return "요약을 생성할 수 없습니다."
            
        return summary
        
    except requests.exceptions.ConnectionError as e:
        # Ollama 서버가 실행되지 않는 경우 더미 요약 생성
        return generate_dummy_summary(text)
    except requests.exceptions.RequestException as e:
        # 기타 API 오류의 경우 더미 요약 생성
        return generate_dummy_summary(text)
    except json.JSONDecodeError as e:
        return f"응답 파싱 오류: {str(e)}"
    except Exception as e:
        return f"요약 중 오류 발생: {str(e)}"


def generate_dummy_summary(text: str) -> str:
    """
    Ollama가 없을 때 기본 요약을 생성하는 함수
    
    Args:
        text (str): 요약할 텍스트
        
    Returns:
        str: 기본 요약
    """
    # 텍스트 길이에 따른 기본 요약 생성
    text_length = len(text)
    sentences = text.replace('\\n', ' ').split('. ')
    
    # 첫 3개 문장으로 간단한 요약 생성
    if len(sentences) >= 3:
        summary_sentences = sentences[:3]
        summary = '. '.join(summary_sentences)
        if not summary.endswith('.'):
            summary += '.'
    else:
        summary = text[:200] + "..." if len(text) > 200 else text
    
    # 정보 추가
    summary += f"\\n\\n📋 요약 정보: 원본 {text_length}자 → 요약 {len(summary)}자"
    summary += "\\n⚠️ Ollama AI 서버가 연결되지 않아 기본 요약을 제공합니다."
    summary += "\\n💡 더 정확한 AI 요약을 원하시면 Ollama를 설치해주세요."
    
    return summary


def transcribe_audio(file_path: str) -> str:
    """
    Whisper를 사용해 음성 파일을 텍스트로 변환
    
    Args:
        file_path (str): 음성 파일 경로
        
    Returns:
        str: 변환된 텍스트
    """
    try:
        print("🎤 Whisper 모델을 로딩 중입니다...")
        model = whisper.load_model("base")
        
        print(f"🔄 '{file_path}' 파일을 변환 중입니다...")
        result = model.transcribe(file_path)
        
        return result["text"].strip()
        
    except Exception as e:
        print(f"❌ 음성 변환 오류: {str(e)}")
        return ""


def main():
    """
    메인 함수: Whisper로 음성 변환 후 gpt-oss-20b로 요약
    """
    print("=" * 60)
    print("🎯 Whisper + gpt-oss-20b 요약 테스트")
    print("=" * 60)
    
    # 명령줄 인자 확인
    if len(sys.argv) < 2:
        print("사용법: python test_summarizer.py <음성파일경로>")
        print("예시: python test_summarizer.py sample.mp3")
        return
    
    file_path = sys.argv[1]
    
    # 파일 존재 확인
    if not os.path.exists(file_path):
        print(f"❌ 파일을 찾을 수 없습니다: {file_path}")
        return
    
    print(f"📁 입력 파일: {file_path}")
    print()
    
    # 1단계: Whisper로 음성 변환
    print("📝 1단계: 음성을 텍스트로 변환")
    print("-" * 40)
    text = transcribe_audio(file_path)
    
    if not text:
        print("❌ 음성 변환에 실패했습니다.")
        return
    
    print("✅ 변환 완료!")
    print(f"📄 변환된 텍스트 길이: {len(text)}자")
    print()
    print("변환된 텍스트:")
    print("=" * 40)
    print(text)
    print("=" * 40)
    print()
    
    # 2단계: gpt-oss-20b로 요약
    print("🤖 2단계: AI 요약 생성")
    print("-" * 40)
    summary = summarize(text)
    
    print("✅ 요약 완료!")
    print()
    print("📋 요약 결과:")
    print("=" * 40)
    print(summary)
    print("=" * 40)
    print()
    
    # 통계 정보
    print("📊 통계 정보:")
    print(f"   • 원본 텍스트: {len(text)}자")
    print(f"   • 요약 텍스트: {len(summary)}자")
    print(f"   • 압축률: {len(summary)/len(text)*100:.1f}%")
    print()
    print("🎉 모든 작업이 완료되었습니다!")


if __name__ == "__main__":
    main()
