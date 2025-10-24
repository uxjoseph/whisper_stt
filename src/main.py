import customtkinter
import tkinter as tk
from tkinter import filedialog, messagebox
import os
import whisper
import threading
from datetime import timedelta
import re
from sumy.parsers.plaintext import PlaintextParser
from sumy.nlp.tokenizers import Tokenizer
from sumy.summarizers.lsa import LsaSummarizer
from sumy.summarizers.luhn import LuhnSummarizer
from sumy.summarizers.text_rank import TextRankSummarizer
from sumy.nlp.stemmers import Stemmer
from sumy.utils import get_stop_words
import nltk

# CustomTkinter 설정
customtkinter.set_appearance_mode("light")
customtkinter.set_default_color_theme("blue")

# NLTK 데이터 다운로드 (최초 실행 시)
try:
    nltk.data.find('tokenizers/punkt')
except LookupError:
    nltk.download('punkt', quiet=True)
    
try:
    nltk.data.find('corpora/stopwords')
except LookupError:
    nltk.download('stopwords', quiet=True)

class WhisperTranscriberApp(customtkinter.CTk):
    def __init__(self):
        super().__init__()
        
        # 윈도우 설정
        self.title("Whisper 음성 텍스트 변환기")
        self.geometry("900x800")
        self.minsize(800, 700)
        self.configure(fg_color="white")  # 배경을 완전히 흰색으로 설정
        
        # 변수 초기화
        self.selected_files = []
        self.is_transcribing = False
        self.whisper_model = None
        self.transcription_results = []  # 변환 결과 저장
        self.summary_results = []  # 요약 결과 저장
        
        # UI 생성
        self.create_widgets()
        
    def create_widgets(self):
        # 메인 컨테이너
        self.main_container = customtkinter.CTkScrollableFrame(
            self, 
            corner_radius=0,
            fg_color="white"  # 스크롤 프레임도 흰색 배경
        )
        self.main_container.pack(fill="both", expand=True, padx=20, pady=20)
        
        # 헤더 섹션
        self.create_header()
        
        # 메인 카드
        self.main_card = customtkinter.CTkFrame(
            self.main_container, 
            corner_radius=15,
            border_width=2,
            border_color="#e0e0e0",  # 연한 회색 테두리
            fg_color="white"
        )
        self.main_card.pack(fill="both", expand=True, pady=(20, 0))
        
        # 카드 내부 패딩을 위한 프레임
        self.card_content = customtkinter.CTkFrame(self.main_card, fg_color="transparent")
        self.card_content.pack(fill="both", expand=True, padx=30, pady=30)
        
        # 각 섹션 생성
        self.create_file_section()
        self.create_separator()
        self.create_settings_section()
        self.create_separator()
        self.create_start_button()
        self.create_progress_section()
        self.create_results_section()
        
    def create_header(self):
        """헤더 섹션 생성"""
        header_frame = customtkinter.CTkFrame(self.main_container, fg_color="transparent")
        header_frame.pack(fill="x", pady=(0, 20))
        
        title_frame = customtkinter.CTkFrame(header_frame, fg_color="transparent")
        title_frame.pack(anchor="center")
        
        title_label = customtkinter.CTkLabel(
            title_frame,
            text="Whisper 음성 텍스트 변환기",
            font=customtkinter.CTkFont(size=32, weight="bold")
        )
        title_label.pack(pady=10)
        
        desc_label = customtkinter.CTkLabel(
            title_frame,
            text="OpenAI Whisper를 사용한 로컬 음성/영상 파일 텍스트 변환 도구",
            font=customtkinter.CTkFont(size=14),
            text_color="gray"
        )
        desc_label.pack()
        
    def create_file_section(self):
        """파일 선택 섹션 생성"""
        file_title = customtkinter.CTkLabel(
            self.card_content,
            text="파일 선택",
            font=customtkinter.CTkFont(size=18, weight="bold")
        )
        file_title.pack(anchor="w", pady=(0, 15))
        
        # 파일 업로드 존
        self.upload_frame = customtkinter.CTkFrame(
            self.card_content, 
            height=200,
            corner_radius=15,
            border_width=2,
            border_color="#d1d5db",  # 더 명확한 회색 테두리
            fg_color="#f9fafb"  # 매우 연한 회색 배경
        )
        self.upload_frame.pack(fill="x", pady=(0, 15))
        self.upload_frame.pack_propagate(False)
        
        # 업로드 존 클릭 이벤트 바인딩
        self.upload_frame.bind("<Button-1>", lambda e: self.select_files())
        
        upload_content = customtkinter.CTkFrame(self.upload_frame, fg_color="transparent")
        upload_content.pack(expand=True, fill="both")
        
        # 상단 여백
        top_spacer = customtkinter.CTkFrame(upload_content, height=20, fg_color="transparent")
        top_spacer.pack(pady=(10, 0))
        
        upload_icon = customtkinter.CTkLabel(
            upload_content,
            text="[ 파일 선택 ]",
            font=customtkinter.CTkFont(size=18, weight="bold"),
            text_color="#6b7280"
        )
        upload_icon.pack(pady=(10, 10))
        
        self.upload_button = customtkinter.CTkButton(
            upload_content,
            text="음성/영상 파일 선택하기",
            font=customtkinter.CTkFont(size=16, weight="bold"),
            height=40,
            command=self.select_files,
            fg_color="#1f2937",  # 검은색 배경
            hover_color="#374151",  # 호버 시 더 밝은 검은색
            text_color="white",  # 하얀 글자
            border_width=1,
            border_color="#6b7280"
        )
        self.upload_button.pack(pady=(0, 10))
        
        support_info = customtkinter.CTkLabel(
            upload_content,
            text="지원 형식: MP3, WAV, M4A, MP4, AVI, MOV 등\n최대 파일 크기: 2GB",
            font=customtkinter.CTkFont(size=12),
            text_color="gray",
            justify="center"
        )
        support_info.pack(pady=(0, 20))
        
        # 선택된 파일 목록 프레임
        self.files_list_frame = customtkinter.CTkFrame(
            self.card_content, 
            corner_radius=10,
            border_width=1,
            border_color="#e5e7eb",
            fg_color="white"
        )
        
        self.files_title = customtkinter.CTkLabel(
            self.files_list_frame,
            text="선택된 파일 (0개)",
            font=customtkinter.CTkFont(size=14, weight="bold")
        )
        self.files_title.pack(anchor="w", padx=20, pady=(15, 10))
        
        self.files_scroll = customtkinter.CTkScrollableFrame(
            self.files_list_frame,
            height=150,
            corner_radius=5
        )
        self.files_scroll.pack(fill="x", padx=20, pady=(0, 15))
        
    def create_separator(self):
        """구분선 생성"""
        separator = customtkinter.CTkFrame(
            self.card_content, 
            height=1, 
            fg_color="#e5e7eb"  # 더 연한 구분선 색상
        )
        separator.pack(fill="x", pady=20)
        
    def create_settings_section(self):
        """설정 섹션 생성"""
        settings_title = customtkinter.CTkLabel(
            self.card_content,
            text="변환 설정",
            font=customtkinter.CTkFont(size=18, weight="bold")
        )
        settings_title.pack(anchor="w", pady=(20, 15))
        
        settings_grid = customtkinter.CTkFrame(self.card_content, fg_color="transparent")
        settings_grid.pack(fill="x", pady=(0, 15))
        
        # 좌측: 언어 및 출력 설정
        left_settings = customtkinter.CTkFrame(
            settings_grid, 
            corner_radius=10,
            border_width=1,
            border_color="#e5e7eb",
            fg_color="white"
        )
        left_settings.pack(side="left", fill="both", expand=True, padx=(0, 10))
        
        # 언어 설정
        lang_label = customtkinter.CTkLabel(
            left_settings,
            text="언어 설정",
            font=customtkinter.CTkFont(size=14, weight="bold")
        )
        lang_label.pack(anchor="w", padx=20, pady=(20, 10))
        
        self.language_combo = customtkinter.CTkComboBox(
            left_settings,
            values=[
                "자동 감지", "한국어", "영어", "일본어", "중국어", 
                "스페인어", "프랑스어", "독일어", "이탈리아어", 
                "포르투갈어", "러시아어", "아랍어", "힌디어"
            ],
            command=self.update_info
        )
        self.language_combo.pack(fill="x", padx=20, pady=(0, 20))
        
        # 출력 형식
        format_label = customtkinter.CTkLabel(
            left_settings,
            text="출력 형식",
            font=customtkinter.CTkFont(size=14, weight="bold")
        )
        format_label.pack(anchor="w", padx=20, pady=(0, 10))
        
        self.txt_var = customtkinter.BooleanVar(value=True)
        self.txt_checkbox = customtkinter.CTkCheckBox(
            left_settings,
            text="텍스트 파일 (.txt)",
            variable=self.txt_var,
            command=self.update_start_button
        )
        self.txt_checkbox.pack(anchor="w", padx=20, pady=(0, 10))
        
        self.srt_var = customtkinter.BooleanVar(value=True)
        self.srt_checkbox = customtkinter.CTkCheckBox(
            left_settings,
            text="자막 파일 (.srt)",
            variable=self.srt_var,
            command=self.update_start_button
        )
        self.srt_checkbox.pack(anchor="w", padx=20, pady=(0, 20))
        
        # 우측: 변환 정보 카드
        self.create_info_card(settings_grid)
        
    def create_info_card(self, parent):
        """정보 카드 생성"""
        self.info_card = customtkinter.CTkFrame(
            parent, 
            corner_radius=10,
            border_width=1,
            border_color="#e5e7eb",
            fg_color="white"
        )
        self.info_card.pack(side="right", fill="both", expand=True, padx=(10, 0))
        
        info_title = customtkinter.CTkLabel(
            self.info_card,
            text="변환 정보",
            font=customtkinter.CTkFont(size=14, weight="bold")
        )
        info_title.pack(pady=(20, 15))
        
        info_frame = customtkinter.CTkFrame(self.info_card, fg_color="transparent")
        info_frame.pack(fill="x", padx=20, pady=(0, 20))
        
        # 정보 행들
        self.file_count_label = self.create_info_row(info_frame, "선택된 파일:", "0개")
        self.language_label = self.create_info_row(info_frame, "언어:", "자동 감지")
        self.format_label = self.create_info_row(info_frame, "출력 형식:", "TXT, SRT")
        
        separator = customtkinter.CTkFrame(self.info_card, height=1, fg_color="#e5e7eb")
        separator.pack(fill="x", padx=20, pady=10)
        
        additional_info = customtkinter.CTkLabel(
            self.info_card,
            text="• 지원 형식: MP3, WAV, M4A, MP4, AVI, MOV\n• 최대 파일 크기: 2GB\n• 완전 로컬 처리",
            font=customtkinter.CTkFont(size=11),
            text_color="gray",
            justify="left"
        )
        additional_info.pack(padx=20, pady=(0, 20))
        
    def create_info_row(self, parent, label, value):
        """정보 행 생성"""
        row_frame = customtkinter.CTkFrame(parent, fg_color="transparent")
        row_frame.pack(fill="x", pady=2)
        
        label_widget = customtkinter.CTkLabel(
            row_frame,
            text=label,
            font=customtkinter.CTkFont(size=12)
        )
        label_widget.pack(side="left")
        
        value_widget = customtkinter.CTkLabel(
            row_frame,
            text=value,
            font=customtkinter.CTkFont(size=12),
            text_color="gray"
        )
        value_widget.pack(side="right")
        
        return value_widget
        
    def create_start_button(self):
        """시작 버튼 생성"""
        button_frame = customtkinter.CTkFrame(self.card_content, fg_color="transparent")
        button_frame.pack(pady=(20, 0))
        
        self.start_button = customtkinter.CTkButton(
            button_frame,
            text="음성 텍스트 변환 시작",
            font=customtkinter.CTkFont(size=16, weight="bold"),
            height=50,
            width=300,
            command=self.start_transcription,
            state="disabled",
            corner_radius=10,
            fg_color="#1f2937",  # 검은색 배경
            hover_color="#374151",  # 호버 시 더 밝은 검은색
            text_color="white",  # 하얀 글자
            border_width=1,
            border_color="#6b7280",
            text_color_disabled="white"  # 비활성화 시에도 하얀 글자
        )
        self.start_button.pack()
        
    def create_progress_section(self):
        """진행률 섹션 생성 (처음에는 숨김)"""
        self.progress_frame = customtkinter.CTkFrame(
            self.card_content, 
            corner_radius=10,
            border_width=1,
            border_color="#e5e7eb",
            fg_color="white"
        )
        
        # 진행률 제목
        progress_title_frame = customtkinter.CTkFrame(self.progress_frame, fg_color="transparent")
        progress_title_frame.pack(fill="x", padx=20, pady=(15, 0))
        
        progress_title = customtkinter.CTkLabel(
            progress_title_frame,
            text="음성 텍스트 변환 진행 상황",
            font=customtkinter.CTkFont(size=14, weight="bold")
        )
        progress_title.pack(side="left")
        
        self.status_label = customtkinter.CTkLabel(
            progress_title_frame,
            text="변환 중...",
            font=customtkinter.CTkFont(size=12),
            text_color="blue"
        )
        self.status_label.pack(side="right")
        
        # 전체 진행률
        overall_frame = customtkinter.CTkFrame(self.progress_frame, fg_color="transparent")
        overall_frame.pack(fill="x", padx=20, pady=15)
        
        overall_label_frame = customtkinter.CTkFrame(overall_frame, fg_color="transparent")
        overall_label_frame.pack(fill="x", pady=(0, 10))
        
        overall_label = customtkinter.CTkLabel(
            overall_label_frame,
            text="전체 진행률",
            font=customtkinter.CTkFont(size=12)
        )
        overall_label.pack(side="left")
        
        self.overall_count_label = customtkinter.CTkLabel(
            overall_label_frame,
            text="0/0 파일",
            font=customtkinter.CTkFont(size=12)
        )
        self.overall_count_label.pack(side="right")
        
        self.overall_progress = customtkinter.CTkProgressBar(overall_frame)
        self.overall_progress.pack(fill="x")
        self.overall_progress.set(0)
        
        # 현재 파일 진행률
        self.current_frame = customtkinter.CTkFrame(self.progress_frame, fg_color="transparent")
        self.current_frame.pack(fill="x", padx=20, pady=(0, 20))
        
        current_label_frame = customtkinter.CTkFrame(self.current_frame, fg_color="transparent")
        current_label_frame.pack(fill="x", pady=(0, 5))
        
        current_label = customtkinter.CTkLabel(
            current_label_frame,
            text="현재 파일",
            font=customtkinter.CTkFont(size=12)
        )
        current_label.pack(side="left")
        
        self.current_progress_label = customtkinter.CTkLabel(
            current_label_frame,
            text="0%",
            font=customtkinter.CTkFont(size=12)
        )
        self.current_progress_label.pack(side="right")
        
        self.current_file_label = customtkinter.CTkLabel(
            self.current_frame,
            text="",
            font=customtkinter.CTkFont(size=11),
            text_color="gray"
        )
        self.current_file_label.pack(anchor="w", pady=(0, 10))
        
        self.current_progress_bar = customtkinter.CTkProgressBar(self.current_frame)
        self.current_progress_bar.pack(fill="x")
        self.current_progress_bar.set(0)
        
    def create_results_section(self):
        """결과 섹션 생성 (처음에는 숨김)"""
        self.results_frame = customtkinter.CTkFrame(
            self.card_content, 
            corner_radius=10,
            border_width=1,
            border_color="#e5e7eb",
            fg_color="white"
        )
        
        results_title = customtkinter.CTkLabel(
            self.results_frame,
            text="변환 결과",
            font=customtkinter.CTkFont(size=18, weight="bold")
        )
        results_title.pack(anchor="w", padx=20, pady=(20, 15))
        
        # 결과 텍스트박스 (스크롤 가능)
        self.results_textbox = customtkinter.CTkTextbox(
            self.results_frame,
            height=250,
            font=customtkinter.CTkFont(size=12),
            corner_radius=5,
            border_width=1,
            border_color="#e5e7eb"
        )
        self.results_textbox.pack(fill="both", expand=True, padx=20, pady=(0, 15))
        
        # 요약 결과 섹션 (처음에는 숨김)
        self.summary_frame = customtkinter.CTkFrame(
            self.results_frame,
            corner_radius=10,
            border_width=1,
            border_color="#10b981",
            fg_color="#f0fdf4"  # 연한 녹색 배경
        )
        
        summary_title = customtkinter.CTkLabel(
            self.summary_frame,
            text="🔍 Sumy 요약 결과",
            font=customtkinter.CTkFont(size=16, weight="bold"),
            text_color="#059669"
        )
        summary_title.pack(anchor="w", padx=15, pady=(15, 10))
        
        self.summary_textbox = customtkinter.CTkTextbox(
            self.summary_frame,
            height=120,
            font=customtkinter.CTkFont(size=12),
            corner_radius=5,
            border_width=1,
            border_color="#10b981",
            fg_color="white"
        )
        self.summary_textbox.pack(fill="both", expand=True, padx=15, pady=(0, 15))
        
        # 저장 버튼들
        button_frame = customtkinter.CTkFrame(self.results_frame, fg_color="transparent")
        button_frame.pack(fill="x", padx=20, pady=(0, 20))
        
        self.save_txt_button = customtkinter.CTkButton(
            button_frame,
            text="TXT로 저장",
            font=customtkinter.CTkFont(size=14, weight="bold"),
            height=40,
            command=self.save_as_txt,
            fg_color="#1f2937",  # 검은색 배경
            hover_color="#374151",  # 호버 시 더 밝은 검은색
            text_color="white",  # 하얀 글자
            border_width=1,
            border_color="#6b7280"
        )
        self.save_txt_button.pack(side="left", padx=(0, 10))
        
        self.save_srt_button = customtkinter.CTkButton(
            button_frame,
            text="SRT로 저장",
            font=customtkinter.CTkFont(size=14, weight="bold"),
            height=40,
            command=self.save_as_srt,
            fg_color="#1f2937",  # 검은색 배경
            hover_color="#374151",  # 호버 시 더 밝은 검은색
            text_color="white",  # 하얀 글자
            border_width=1,
            border_color="#6b7280"
        )
        self.save_srt_button.pack(side="left", padx=(0, 10))
        
        self.summarize_button = customtkinter.CTkButton(
            button_frame,
            text="📝 Sumy 요약하기",
            font=customtkinter.CTkFont(size=14, weight="bold"),
            height=40,
            command=self.start_summarization,
            fg_color="#059669",  # 녹색 배경 (요약을 위한 다른 색상)
            hover_color="#047857",  # 호버 시 더 어두운 녹색
            text_color="white",  # 하얀 글자
            border_width=1,
            border_color="#10b981"
        )
        self.summarize_button.pack(side="left")
        
    def select_files(self):
        """파일 선택"""
        filetypes = [
            ("음성/영상 파일", "*.mp3 *.wav *.m4a *.mp4 *.avi *.mov *.mkv *.flac *.aac"),
            ("모든 파일", "*.*")
        ]
        
        files = filedialog.askopenfilenames(
            title="음성/영상 파일 선택",
            filetypes=filetypes
        )
        
        if files:
            self.selected_files.extend(files)
            self.update_file_list()
            self.update_info()
            self.update_start_button()
            
    def update_file_list(self):
        """파일 목록 업데이트"""
        for widget in self.files_scroll.winfo_children():
            widget.destroy()
            
        if self.selected_files:
            self.files_list_frame.pack(fill="x", pady=(15, 0))
            self.files_title.configure(text=f"선택된 파일 ({len(self.selected_files)}개)")
            
            for i, file_path in enumerate(self.selected_files):
                file_frame = customtkinter.CTkFrame(
                    self.files_scroll, 
                    corner_radius=5,
                    border_width=1,
                    border_color="#f3f4f6",
                    fg_color="#f9fafb"
                )
                file_frame.pack(fill="x", pady=5)
                
                file_info_frame = customtkinter.CTkFrame(file_frame, fg_color="transparent")
                file_info_frame.pack(side="left", fill="both", expand=True, padx=15, pady=10)
                
                filename = os.path.basename(file_path)
                file_label = customtkinter.CTkLabel(
                    file_info_frame,
                    text=f"{filename}",
                    font=customtkinter.CTkFont(size=12, weight="bold"),
                    anchor="w"
                )
                file_label.pack(anchor="w")
                
                try:
                    size = os.path.getsize(file_path)
                    size_text = self.format_file_size(size)
                except:
                    size_text = "크기 불명"
                    
                size_label = customtkinter.CTkLabel(
                    file_info_frame,
                    text=size_text,
                    font=customtkinter.CTkFont(size=10),
                    text_color="gray",
                    anchor="w"
                )
                size_label.pack(anchor="w")
                
                remove_button = customtkinter.CTkButton(
                    file_frame,
                    text="X",
                    width=30,
                    height=30,
                    font=customtkinter.CTkFont(size=12),
                    fg_color="#dc2626",  # 빨간색 배경
                    hover_color="#b91c1c",  # 호버 시 더 어두운 빨간색
                    text_color="white",
                    command=lambda idx=i: self.remove_file(idx)
                )
                remove_button.pack(side="right", padx=(0, 15), pady=10)
        else:
            self.files_list_frame.pack_forget()
            
    def remove_file(self, index):
        """파일 제거"""
        if 0 <= index < len(self.selected_files):
            self.selected_files.pop(index)
            self.update_file_list()
            self.update_info()
            self.update_start_button()
            
    def format_file_size(self, size):
        """파일 크기 포맷팅"""
        for unit in ['B', 'KB', 'MB', 'GB']:
            if size < 1024:
                return f"{size:.1f} {unit}"
            size /= 1024
        return f"{size:.1f} TB"
        
    def update_info(self, *args):
        """정보 업데이트"""
        self.file_count_label.configure(text=f"{len(self.selected_files)}개")
        self.language_label.configure(text=self.language_combo.get())
        
        formats = []
        if self.txt_var.get():
            formats.append("TXT")
        if self.srt_var.get():
            formats.append("SRT")
        format_text = ", ".join(formats) if formats else "없음"
        self.format_label.configure(text=format_text)
        
    def update_start_button(self):
        """시작 버튼 상태 업데이트"""
        can_start = (
            not self.is_transcribing and
            len(self.selected_files) > 0 and
            (self.txt_var.get() or self.srt_var.get())
        )
        
        if can_start:
            self.start_button.configure(state="normal")
        else:
            self.start_button.configure(state="disabled")
            
    def start_transcription(self):
        """변환 시작"""
        if not self.selected_files:
            messagebox.showwarning("경고", "변환할 파일을 먼저 선택해주세요.")
            return
            
        if not (self.txt_var.get() or self.srt_var.get()):
            messagebox.showwarning("경고", "최소 하나의 출력 형식을 선택해주세요.")
            return
            
        # 상태 변경
        self.is_transcribing = True
        self.update_start_button()
        
        # 버튼 텍스트 변경
        self.start_button.configure(text="음성 텍스트 변환 중...")
        
        # 진행률 섹션 표시
        self.progress_frame.pack(fill="x", pady=(20, 0))
        
        # 결과 초기화
        self.transcription_results = []
        self.summary_results = []
        self.results_textbox.delete("1.0", "end")
        
        # 요약 섹션 숨기기
        self.summary_frame.pack_forget()
        
        # 백그라운드에서 변환 실행
        threading.Thread(target=self.transcribe_files, daemon=True).start()
        
    def transcribe_files(self):
        """백그라운드에서 파일들을 변환"""
        try:
            # Whisper 모델 로드
            if self.whisper_model is None:
                self.after(0, lambda: self.status_label.configure(text="Whisper 모델 로딩 중..."))
                self.whisper_model = whisper.load_model("base")
                
            total_files = len(self.selected_files)
            self.after(0, lambda: self.overall_count_label.configure(text=f"0/{total_files} 파일"))
            
            # 언어 설정
            language_map = {
                "자동 감지": None,
                "한국어": "ko", "영어": "en", "일본어": "ja", "중국어": "zh",
                "스페인어": "es", "프랑스어": "fr", "독일어": "de", "이탈리아어": "it",
                "포르투갈어": "pt", "러시아어": "ru", "아랍어": "ar", "힌디어": "hi"
            }
            selected_language = language_map.get(self.language_combo.get())
            
            # 파일별 변환 처리
            for i, file_path in enumerate(self.selected_files):
                filename = os.path.basename(file_path)
                
                # 현재 파일 정보 업데이트
                self.after(0, lambda f=filename: self.current_file_label.configure(text=f))
                self.after(0, lambda: self.current_progress_label.configure(text="변환 중..."))
                self.after(0, lambda: self.current_progress_bar.set(0.1))
                
                try:
                    # Whisper로 변환 실행
                    result = self.whisper_model.transcribe(
                        file_path, 
                        language=selected_language,
                        verbose=False
                    )
                    
                    # 결과 저장
                    transcription_data = {
                        'filename': filename,
                        'filepath': file_path,
                        'text': result['text'].strip(),
                        'segments': result.get('segments', [])
                    }
                    self.transcription_results.append(transcription_data)
                    
                    # 현재 파일 완료 표시
                    self.after(0, lambda: self.current_progress_bar.set(1.0))
                    self.after(0, lambda: self.current_progress_label.configure(text="완료"))
                    
                    # 결과 텍스트박스에 추가
                    result_text = f"[{filename}]\n{result['text'].strip()}\n\n"
                    self.after(0, lambda text=result_text: self.results_textbox.insert("end", text))
                    
                except Exception as e:
                    error_text = f"[ERROR] {filename}: 변환 실패 - {str(e)}\n\n"
                    self.after(0, lambda text=error_text: self.results_textbox.insert("end", text))
                
                # 전체 진행률 업데이트
                completed = i + 1
                progress = completed / total_files
                self.after(0, lambda p=progress: self.overall_progress.set(p))
                self.after(0, lambda c=completed, t=total_files: self.overall_count_label.configure(text=f"{c}/{t} 파일"))
            
            # 완료 처리
            self.after(0, self.finish_transcription)
            
        except Exception as e:
            self.after(0, lambda: messagebox.showerror("오류", f"변환 중 오류가 발생했습니다: {str(e)}"))
            self.after(0, self.reset_ui_state)
            
    def finish_transcription(self):
        """변환 완료 후 UI 업데이트"""
        self.is_transcribing = False
        self.start_button.configure(text="음성 텍스트 변환 시작")
        self.status_label.configure(text="완료됨", text_color="green")
        self.current_frame.pack_forget()
        
        # 결과 섹션 표시
        if self.transcription_results:
            self.results_frame.pack(fill="x", pady=(20, 0))
            
        self.update_start_button()
        messagebox.showinfo("완료", f"{len(self.transcription_results)}개 파일의 변환이 완료되었습니다!")
        
    def reset_ui_state(self):
        """UI 상태 초기화"""
        self.is_transcribing = False
        self.start_button.configure(text="음성 텍스트 변환 시작")
        self.progress_frame.pack_forget()
        self.update_start_button()
        
    def save_as_txt(self):
        """TXT 파일로 저장"""
        if not self.transcription_results:
            messagebox.showwarning("경고", "저장할 변환 결과가 없습니다.")
            return
            
        # 저장할 디렉토리 선택
        save_dir = filedialog.askdirectory(title="TXT 파일 저장 위치 선택")
        if not save_dir:
            return
            
        try:
            saved_files = []
            for result in self.transcription_results:
                filename = os.path.splitext(result['filename'])[0] + '.txt'
                filepath = os.path.join(save_dir, filename)
                
                with open(filepath, 'w', encoding='utf-8') as f:
                    f.write(result['text'])
                saved_files.append(filename)
                
            messagebox.showinfo("저장 완료", f"{len(saved_files)}개의 TXT 파일이 저장되었습니다.\n저장 위치: {save_dir}")
        except Exception as e:
            messagebox.showerror("저장 오류", f"파일 저장 중 오류가 발생했습니다: {str(e)}")
            
    def save_as_srt(self):
        """SRT 자막 파일로 저장"""
        if not self.transcription_results:
            messagebox.showwarning("경고", "저장할 변환 결과가 없습니다.")
            return
            
        # 저장할 디렉토리 선택
        save_dir = filedialog.askdirectory(title="SRT 파일 저장 위치 선택")
        if not save_dir:
            return
            
        try:
            saved_files = []
            for result in self.transcription_results:
                filename = os.path.splitext(result['filename'])[0] + '.srt'
                filepath = os.path.join(save_dir, filename)
                
                # SRT 형식으로 변환
                srt_content = self.convert_to_srt(result['segments'])
                
                with open(filepath, 'w', encoding='utf-8') as f:
                    f.write(srt_content)
                saved_files.append(filename)
                
            messagebox.showinfo("저장 완료", f"{len(saved_files)}개의 SRT 파일이 저장되었습니다.\n저장 위치: {save_dir}")
        except Exception as e:
            messagebox.showerror("저장 오류", f"파일 저장 중 오류가 발생했습니다: {str(e)}")
            
    def convert_to_srt(self, segments):
        """Whisper segments를 SRT 형식으로 변환"""
        if not segments:
            return ""
            
        srt_lines = []
        for i, segment in enumerate(segments, 1):
            start_time = self.format_timestamp(segment['start'])
            end_time = self.format_timestamp(segment['end'])
            text = segment['text'].strip()
            
            srt_lines.append(f"{i}")
            srt_lines.append(f"{start_time} --> {end_time}")
            srt_lines.append(text)
            srt_lines.append("")
            
        return "\n".join(srt_lines)
        
    def format_timestamp(self, seconds):
        """초를 SRT 타임스탬프 형식으로 변환 (HH:MM:SS,mmm)"""
        td = timedelta(seconds=seconds)
        hours, remainder = divmod(td.total_seconds(), 3600)
        minutes, seconds = divmod(remainder, 60)
        milliseconds = int((seconds % 1) * 1000)
        return f"{int(hours):02d}:{int(minutes):02d}:{int(seconds):02d},{milliseconds:03d}"
    
    def summarize_with_sumy(self, text: str, sentences_count: int = 5, method: str = 'lsa') -> str:
        """
        Sumy를 사용해 텍스트를 요약하는 함수
        
        Args:
            text (str): 요약할 텍스트
            sentences_count (int): 요약할 문장 수 (기본값: 5)
            method (str): 요약 알고리즘 ('lsa', 'luhn', 'text_rank')
            
        Returns:
            str: 요약된 텍스트
        """
        try:
            # 텍스트가 너무 짧은 경우
            if len(text.strip()) < 100:
                return "⚠️ 텍스트가 너무 짧아 요약할 수 없습니다.\n\n원본 텍스트:\n" + text
            
            # 언어 감지 (한국어/영어)
            # 한국어 문자 비율 확인
            korean_chars = sum(1 for char in text if '\uac00' <= char <= '\ud7a3')
            is_korean = korean_chars / len(text) > 0.1
            
            # 한국어의 경우 영어 토크나이저 사용 (Java 불필요)
            # konlpy는 Java가 필요하므로 영어 토크나이저를 fallback으로 사용
            language = "english"  # 영어 토크나이저는 범용적으로 사용 가능
            
            # Parser 생성
            parser = PlaintextParser.from_string(text, Tokenizer(language))
            stemmer = Stemmer(language)
            
            # 요약 알고리즘 선택
            if method == 'lsa':
                summarizer = LsaSummarizer(stemmer)
            elif method == 'luhn':
                summarizer = LuhnSummarizer(stemmer)
            elif method == 'text_rank':
                summarizer = TextRankSummarizer(stemmer)
            else:
                summarizer = LsaSummarizer(stemmer)
            
            # Stop words 설정
            try:
                summarizer.stop_words = get_stop_words(language)
            except:
                # Stop words를 찾을 수 없는 경우 무시
                pass
            
            # 요약 실행
            summary_sentences = summarizer(parser.document, sentences_count)
            
            # 결과 생성
            summary_text = " ".join([str(sentence) for sentence in summary_sentences])
            
            if not summary_text or len(summary_text.strip()) == 0:
                return "⚠️ 요약을 생성할 수 없습니다. 텍스트가 너무 짧거나 구조가 적합하지 않습니다."
            
            # 통계 정보 추가
            stats = f"\n\n📊 요약 통계:"
            stats += f"\n• 원본 길이: {len(text)}자"
            stats += f"\n• 요약 길이: {len(summary_text)}자"
            stats += f"\n• 압축률: {(1 - len(summary_text)/len(text)) * 100:.1f}%"
            stats += f"\n• 알고리즘: {method.upper()}"
            stats += f"\n• 감지된 언어: {'한국어' if is_korean else '영어'}"
            stats += f"\n• 처리 방식: Sumy (범용 토크나이저)"
            
            return summary_text + stats
            
        except Exception as e:
            return f"❌ 요약 중 오류가 발생했습니다: {str(e)}\n\n텍스트 앞부분:\n{text[:200]}..."
    
    def start_summarization(self):
        """요약 시작"""
        if not self.transcription_results:
            messagebox.showwarning("경고", "요약할 텍스트가 없습니다.\n먼저 음성 파일을 변환해주세요.")
            return
        
        # 모든 변환 결과 텍스트 합치기
        full_text = ""
        for result in self.transcription_results:
            full_text += result['text'] + "\n\n"
        
        if len(full_text.strip()) == 0:
            messagebox.showwarning("경고", "요약할 내용이 없습니다.")
            return
        
        # 버튼 비활성화 및 텍스트 변경
        self.summarize_button.configure(text="요약 중...", state="disabled")
        self.summary_textbox.delete("1.0", "end")
        self.summary_textbox.insert("1.0", "🔍 Sumy가 텍스트를 분석하고 있습니다...\n잠시만 기다려주세요.")
        
        # 요약 섹션 표시
        self.summary_frame.pack(fill="x", padx=20, pady=(0, 15))
        
        # 백그라운드에서 요약 실행
        summary_thread = threading.Thread(target=self.run_summarization, args=(full_text,))
        summary_thread.daemon = True
        summary_thread.start()
    
    def run_summarization(self, text):
        """백그라운드에서 요약 실행"""
        try:
            # 요약 실행 (LSA 알고리즘 사용, 5문장 요약)
            summary = self.summarize_with_sumy(text, sentences_count=5, method='lsa')
            
            # UI 업데이트 (메인 스레드에서)
            self.after(0, lambda: self.finish_summarization(summary))
            
        except Exception as e:
            error_msg = f"❌ 요약 중 오류가 발생했습니다: {str(e)}"
            self.after(0, lambda: self.finish_summarization(error_msg))
    
    def finish_summarization(self, summary):
        """요약 완료 후 UI 업데이트"""
        # 요약 결과 표시
        self.summary_textbox.delete("1.0", "end")
        self.summary_textbox.insert("1.0", summary)
        
        # 버튼 복원
        self.summarize_button.configure(text="📝 Sumy 요약하기", state="normal")
        
        # 요약 결과 저장
        self.summary_results.append({
            'summary': summary,
            'original_length': len("".join([r['text'] for r in self.transcription_results])),
            'summary_length': len(summary)
        })
        
        messagebox.showinfo("완료", "Sumy 텍스트 요약이 완료되었습니다!")

def main():
    app = WhisperTranscriberApp()
    app.mainloop()

if __name__ == "__main__":
    main()
