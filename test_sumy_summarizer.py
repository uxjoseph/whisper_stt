#!/usr/bin/env python3
"""
Sumy 요약 기능 테스트 스크립트
"""

import sys
import os

# 프로젝트 루트를 Python 경로에 추가
sys.path.insert(0, os.path.join(os.path.dirname(__file__), 'src'))

# 필요한 라이브러리 import 테스트
print("=" * 60)
print("1. 라이브러리 Import 테스트")
print("=" * 60)

try:
    from sumy.parsers.plaintext import PlaintextParser
    from sumy.nlp.tokenizers import Tokenizer
    from sumy.summarizers.lsa import LsaSummarizer
    from sumy.summarizers.luhn import LuhnSummarizer
    from sumy.summarizers.text_rank import TextRankSummarizer
    from sumy.nlp.stemmers import Stemmer
    from sumy.utils import get_stop_words
    import nltk
    print("✅ Sumy 라이브러리 import 성공")
except ImportError as e:
    print(f"❌ Import 실패: {e}")
    print("\n다음 명령어로 라이브러리를 설치해주세요:")
    print("pip install sumy nltk")
    sys.exit(1)

# NLTK 데이터 다운로드
print("\n" + "=" * 60)
print("2. NLTK 데이터 다운로드")
print("=" * 60)

try:
    nltk.data.find('tokenizers/punkt')
    print("✅ punkt 토크나이저가 이미 설치되어 있습니다")
except LookupError:
    print("📥 punkt 토크나이저 다운로드 중...")
    nltk.download('punkt', quiet=True)
    print("✅ punkt 토크나이저 다운로드 완료")

try:
    nltk.data.find('corpora/stopwords')
    print("✅ stopwords가 이미 설치되어 있습니다")
except LookupError:
    print("📥 stopwords 다운로드 중...")
    nltk.download('stopwords', quiet=True)
    print("✅ stopwords 다운로드 완료")

# 테스트 텍스트 준비
print("\n" + "=" * 60)
print("3. 테스트 텍스트 준비")
print("=" * 60)

# 한국어 테스트 텍스트
korean_text = """
인공지능은 현대 기술의 핵심 분야로 자리잡고 있습니다. 
기계학습과 딥러닝 기술의 발전으로 인공지능은 이미지 인식, 자연어 처리, 음성 인식 등 다양한 분야에서 
놀라운 성과를 보이고 있습니다. 특히 최근에는 대규모 언어 모델이 등장하면서 인공지능의 능력이 
더욱 향상되었습니다. 이러한 기술은 의료, 교육, 금융, 제조업 등 여러 산업에 적용되어 
생산성 향상과 혁신을 이끌고 있습니다. 그러나 인공지능의 발전과 함께 윤리적 문제와 
일자리 대체에 대한 우려도 커지고 있습니다. 따라서 인공지능 기술의 책임있는 개발과 
활용이 중요한 과제로 떠오르고 있습니다. 앞으로 인공지능은 인간과 협력하여 
더 나은 미래를 만들어갈 것으로 기대됩니다.
"""

# 영어 테스트 텍스트
english_text = """
Artificial intelligence has become a core technology in modern times. With advances in machine learning 
and deep learning, AI is showing remarkable results in various fields such as image recognition, 
natural language processing, and speech recognition. Recently, large language models have emerged, 
further enhancing AI capabilities. These technologies are being applied to various industries such as 
healthcare, education, finance, and manufacturing, driving productivity improvements and innovation. 
However, along with the development of AI, concerns about ethical issues and job displacement are also growing. 
Therefore, responsible development and use of AI technology has become an important challenge. 
In the future, AI is expected to collaborate with humans to create a better future.
"""

print(f"✅ 한국어 텍스트: {len(korean_text)}자")
print(f"✅ 영어 텍스트: {len(english_text)}자")

# 요약 함수 정의 및 테스트
print("\n" + "=" * 60)
print("4. 요약 함수 테스트")
print("=" * 60)

def test_summarize(text: str, language: str, sentences_count: int = 3, method: str = 'lsa'):
    """
    테스트용 요약 함수
    """
    try:
        parser = PlaintextParser.from_string(text, Tokenizer(language))
        stemmer = Stemmer(language)
        
        if method == 'lsa':
            summarizer = LsaSummarizer(stemmer)
        elif method == 'luhn':
            summarizer = LuhnSummarizer(stemmer)
        elif method == 'text_rank':
            summarizer = TextRankSummarizer(stemmer)
        else:
            summarizer = LsaSummarizer(stemmer)
        
        try:
            summarizer.stop_words = get_stop_words(language)
        except:
            pass
        
        summary_sentences = summarizer(parser.document, sentences_count)
        summary_text = " ".join([str(sentence) for sentence in summary_sentences])
        
        return summary_text
    except Exception as e:
        return f"오류 발생: {str(e)}"

# 테스트 1: 한국어 LSA 요약
print("\n[테스트 1] 한국어 텍스트 - LSA 알고리즘")
print("-" * 60)
korean_summary_lsa = test_summarize(korean_text, "korean", sentences_count=3, method="lsa")
print(f"원본 길이: {len(korean_text)}자")
print(f"요약 길이: {len(korean_summary_lsa)}자")
print(f"압축률: {(1 - len(korean_summary_lsa)/len(korean_text)) * 100:.1f}%")
print(f"\n요약 결과:\n{korean_summary_lsa}")

# 테스트 2: 한국어 TextRank 요약
print("\n[테스트 2] 한국어 텍스트 - TextRank 알고리즘")
print("-" * 60)
korean_summary_tr = test_summarize(korean_text, "korean", sentences_count=3, method="text_rank")
print(f"원본 길이: {len(korean_text)}자")
print(f"요약 길이: {len(korean_summary_tr)}자")
print(f"압축률: {(1 - len(korean_summary_tr)/len(korean_text)) * 100:.1f}%")
print(f"\n요약 결과:\n{korean_summary_tr}")

# 테스트 3: 영어 LSA 요약
print("\n[테스트 3] 영어 텍스트 - LSA 알고리즘")
print("-" * 60)
english_summary_lsa = test_summarize(english_text, "english", sentences_count=3, method="lsa")
print(f"원본 길이: {len(english_text)}자")
print(f"요약 길이: {len(english_summary_lsa)}자")
print(f"압축률: {(1 - len(english_summary_lsa)/len(english_text)) * 100:.1f}%")
print(f"\n요약 결과:\n{english_summary_lsa}")

# 테스트 4: 영어 Luhn 요약
print("\n[테스트 4] 영어 텍스트 - Luhn 알고리즘")
print("-" * 60)
english_summary_luhn = test_summarize(english_text, "english", sentences_count=3, method="luhn")
print(f"원본 길이: {len(english_text)}자")
print(f"요약 길이: {len(english_summary_luhn)}자")
print(f"압축률: {(1 - len(english_summary_luhn)/len(english_text)) * 100:.1f}%")
print(f"\n요약 결과:\n{english_summary_luhn}")

# 테스트 5: 짧은 텍스트 처리
print("\n[테스트 5] 짧은 텍스트 처리")
print("-" * 60)
short_text = "이것은 매우 짧은 텍스트입니다."
short_summary = test_summarize(short_text, "korean", sentences_count=3, method="lsa")
print(f"원본: {short_text}")
print(f"결과: {short_summary}")

# 최종 결과
print("\n" + "=" * 60)
print("5. 테스트 결과 요약")
print("=" * 60)

success_count = 0
test_results = [
    ("한국어 LSA", korean_summary_lsa),
    ("한국어 TextRank", korean_summary_tr),
    ("영어 LSA", english_summary_lsa),
    ("영어 Luhn", english_summary_luhn),
    ("짧은 텍스트", short_summary)
]

for test_name, result in test_results:
    if result and "오류" not in result and len(result) > 0:
        print(f"✅ {test_name}: 성공")
        success_count += 1
    else:
        print(f"❌ {test_name}: 실패")

print(f"\n총 {len(test_results)}개 테스트 중 {success_count}개 성공")

if success_count == len(test_results):
    print("\n🎉 모든 테스트가 성공적으로 완료되었습니다!")
    print("✅ Sumy 요약 기능이 정상적으로 작동합니다.")
    print("\n이제 main.py를 실행하여 GUI 앱에서 요약 기능을 사용할 수 있습니다:")
    print("  python3 main.py")
else:
    print("\n⚠️ 일부 테스트가 실패했습니다.")
    print("문제가 있는 경우 다음을 확인해주세요:")
    print("  1. sumy와 nltk가 제대로 설치되었는지")
    print("  2. NLTK 데이터가 다운로드되었는지")
    print("  3. 인터넷 연결이 정상인지")

print("\n" + "=" * 60)


