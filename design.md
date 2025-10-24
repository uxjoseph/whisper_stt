# Whisper 음성 텍스트 변환기 - 디자인 참고

이 파일은 Whisper 음성 텍스트 변환기의 HTML/CSS 디자인 참고 자료입니다.

```html
<!DOCTYPE html>
<html lang="ko">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>Whisper 음성 텍스트 변환기</title>
    <script src="https://cdn.tailwindcss.com"></script>
    <style>
        :root {
            --font-size: 14px;
            --background: #ffffff;
            --foreground: oklch(0.145 0 0);
            --card: #ffffff;
            --card-foreground: oklch(0.145 0 0);
            --popover: oklch(1 0 0);
            --popover-foreground: oklch(0.145 0 0);
            --primary: #030213;
            --primary-foreground: oklch(1 0 0);
            --secondary: oklch(0.95 0.0058 264.53);
            --secondary-foreground: #030213;
            --muted: #ececf0;
            --muted-foreground: #717182;
            --accent: #e9ebef;
            --accent-foreground: #030213;
            --destructive: #d4183d;
            --destructive-foreground: #ffffff;
            --border: rgba(0, 0, 0, 0.1);
            --input: transparent;
            --input-background: #f3f3f5;
            --switch-background: #cbced4;
            --font-weight-medium: 500;
            --font-weight-normal: 400;
            --ring: oklch(0.708 0 0);
            --radius: 0.625rem;
        }

        body {
            background-color: var(--background);
            color: var(--foreground);
            font-size: var(--font-size);
        }

        .bg-background { background-color: var(--background); }
        .text-foreground { color: var(--foreground); }
        .bg-card { background-color: var(--card); }
        .text-card-foreground { color: var(--card-foreground); }
        .bg-primary { background-color: var(--primary); }
        .text-primary-foreground { color: var(--primary-foreground); }
        .text-primary { color: var(--primary); }
        .bg-muted { background-color: var(--muted); }
        .text-muted-foreground { color: var(--muted-foreground); }
        .border-border { border-color: var(--border); }
        .bg-input-background { background-color: var(--input-background); }

        .card {
            background-color: var(--card);
            color: var(--card-foreground);
            border: 1px solid var(--border);
            border-radius: var(--radius);
        }

        .button-primary {
            background-color: var(--primary);
            color: var(--primary-foreground);
            border-radius: var(--radius);
            padding: 0.5rem 1rem;
            font-weight: var(--font-weight-medium);
            border: none;
            cursor: pointer;
            display: inline-flex;
            align-items: center;
            justify-content: center;
            gap: 0.5rem;
        }

        .button-primary:disabled {
            opacity: 0.5;
            cursor: not-allowed;
        }

        .button-ghost {
            background-color: transparent;
            color: var(--foreground);
            border: none;
            padding: 0.25rem;
            border-radius: var(--radius);
            cursor: pointer;
        }

        .select-trigger {
            background-color: var(--input-background);
            border: 1px solid var(--border);
            border-radius: var(--radius);
            padding: 0.5rem 1rem;
            width: 100%;
        }

        .progress-bar {
            width: 100%;
            height: 0.5rem;
            background-color: var(--muted);
            border-radius: var(--radius);
            overflow: hidden;
        }

        .progress-fill {
            height: 100%;
            background-color: var(--primary);
            transition: width 0.3s ease;
        }

        .badge {
            background-color: var(--muted);
            color: var(--muted-foreground);
            padding: 0.25rem 0.5rem;
            border-radius: var(--radius);
            font-size: 0.875rem;
            border: 1px solid var(--border);
        }

        .separator {
            height: 1px;
            background-color: var(--border);
            margin: 1rem 0;
        }

        .upload-zone {
            border: 2px dashed rgba(0, 0, 0, 0.25);
            transition: border-color 0.2s, background-color 0.2s;
            cursor: pointer;
        }

        .upload-zone:hover {
            border-color: var(--primary);
            background-color: rgba(3, 2, 19, 0.05);
        }

        .file-item {
            background-color: var(--muted);
            border-radius: var(--radius);
            padding: 0.75rem;
            display: flex;
            align-items: center;
            justify-content: space-between;
        }

        h1 {
            font-size: 2.25rem;
            font-weight: var(--font-weight-medium);
            line-height: 1.5;
        }

        h3 {
            font-size: 1.125rem;
            font-weight: var(--font-weight-medium);
            line-height: 1.5;
        }

        h4 {
            font-size: 1rem;
            font-weight: var(--font-weight-medium);
            line-height: 1.5;
        }

        p {
            font-size: 1rem;
            font-weight: var(--font-weight-normal);
            line-height: 1.5;
        }

        label {
            font-size: 1rem;
            font-weight: var(--font-weight-medium);
            line-height: 1.5;
        }

        .hidden { display: none; }
        .block { display: block; }
        .flex { display: flex; }
        .grid { display: grid; }
        .items-center { align-items: center; }
        .justify-center { justify-content: center; }
        .justify-between { justify-content: space-between; }
        .text-center { text-align: center; }
        .space-y-2 > * + * { margin-top: 0.5rem; }
        .space-y-3 > * + * { margin-top: 0.75rem; }
        .space-y-4 > * + * { margin-top: 1rem; }
        .space-y-6 > * + * { margin-top: 1.5rem; }
        .space-y-8 > * + * { margin-top: 2rem; }
        .space-x-2 > * + * { margin-left: 0.5rem; }
        .space-x-3 > * + * { margin-left: 0.75rem; }
        .gap-1 { gap: 0.25rem; }
        .gap-3 { gap: 0.75rem; }
        .gap-6 { gap: 1.5rem; }
        .mb-2 { margin-bottom: 0.5rem; }
        .mb-3 { margin-bottom: 0.75rem; }
        .mb-4 { margin-bottom: 1rem; }
        .mb-8 { margin-bottom: 2rem; }
        .mr-2 { margin-right: 0.5rem; }
        .p-3 { padding: 0.75rem; }
        .p-4 { padding: 1rem; }
        .p-6 { padding: 1.5rem; }
        .px-4 { padding-left: 1rem; padding-right: 1rem; }
        .px-6 { padding-left: 1.5rem; padding-right: 1.5rem; }
        .py-8 { padding-top: 2rem; padding-bottom: 2rem; }
        .py-12 { padding-top: 3rem; padding-bottom: 3rem; }
        .w-full { width: 100%; }
        .max-w-xs { max-width: 20rem; }
        .max-w-md { max-width: 28rem; }
        .max-w-2xl { max-width: 42rem; }
        .min-h-screen { min-height: 100vh; }
        .h-4 { height: 1rem; }
        .h-5 { height: 1.25rem; }
        .h-8 { height: 2rem; }
        .h-12 { height: 3rem; }
        .w-4 { width: 1rem; }
        .w-5 { width: 1.25rem; }
        .w-8 { width: 2rem; }
        .w-12 { width: 3rem; }
        .rounded-lg { border-radius: 0.5rem; }
        .rounded-xl { border-radius: 0.75rem; }
        .truncate { overflow: hidden; text-overflow: ellipsis; white-space: nowrap; }
        .border { border-width: 1px; }
        .border-2 { border-width: 2px; }
        .border-dashed { border-style: dashed; }
        .cursor-pointer { cursor: pointer; }
        .transition-colors { transition: color 0.2s, background-color 0.2s, border-color 0.2s; }

        @media (min-width: 768px) {
            .md\:grid-cols-2 { grid-template-columns: repeat(2, minmax(0, 1fr)); }
        }

        .container {
            width: 100%;
            margin-left: auto;
            margin-right: auto;
            padding-left: 1rem;
            padding-right: 1rem;
        }

        @media (min-width: 640px) { .container { max-width: 640px; } }
        @media (min-width: 768px) { .container { max-width: 768px; } }
        @media (min-width: 1024px) { .container { max-width: 1024px; } }
        @media (min-width: 1280px) { .container { max-width: 1280px; } }
    </style>
</head>
<body class="min-h-screen bg-background">
    <div class="container mx-auto px-4 py-8 max-w-2xl">
        <!-- 헤더 -->
        <div class="text-center mb-8">
            <div class="flex items-center justify-center gap-3 mb-4">
                <div class="p-3 bg-primary rounded-xl">
                    <!-- Mic Icon SVG -->
                    <svg class="h-8 w-8 text-primary-foreground" fill="none" stroke="currentColor" viewBox="0 0 24 24">
                        <path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M19 11a7 7 0 01-7 7m0 0a7 7 0 01-7-7m7 7v4m0 0H8m4 0h4m-4-8a3 3 0 01-3-3V5a3 3 0 116 0v6a3 3 0 01-3 3z"/>
                    </svg>
                </div>
                <h1>Whisper 음성 텍스트 변환기</h1>
            </div>
            <p class="text-muted-foreground">
                OpenAI Whisper를 사용한 로컬 음성/영상 파일 텍스트 변환 도구
            </p>
        </div>

        <!-- 메인 카드 -->
        <div class="card w-full">
            <div class="p-6 space-y-8">
                <!-- 파일 업로드 섹션 -->
                <div class="space-y-4">
                    <h3>파일 선택</h3>
                    
                    <!-- 파일 업로드 존 -->
                    <div class="space-y-4">
                        <div class="card border-2 border-dashed transition-colors cursor-pointer upload-zone" onclick="document.getElementById('file-input').click()">
                            <div class="flex flex-col items-center justify-center py-12 px-6">
                                <!-- Upload Icon SVG -->
                                <svg class="h-12 w-12 text-muted-foreground mb-4" fill="none" stroke="currentColor" viewBox="0 0 24 24">
                                    <path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M7 16a4 4 0 01-.88-7.903A5 5 0 1115.9 6L16 6a5 5 0 011 9.9M15 13l-3-3m0 0l-3 3m3-3v12"/>
                                </svg>
                                <h3 class="mb-2">음성/영상 파일을 여기에 드래그하거나 클릭하여 선택하세요</h3>
                                <p class="text-muted-foreground text-center">
                                    지원 형식: MP3, WAV, M4A, MP4, AVI, MOV 등<br/>
                                    최대 파일 크기: 2GB
                                </p>
                                <input id="file-input" type="file" multiple accept="audio/*,video/*" class="hidden" onchange="handleFileSelect(this)">
                            </div>
                        </div>

                        <!-- 선택된 파일 목록 (처음에는 숨김) -->
                        <div id="selected-files" class="card hidden">
                            <div class="p-4">
                                <h4 class="mb-3">선택된 파일 (<span id="file-count">0</span>개)</h4>
                                <div id="file-list" class="space-y-2">
                                    <!-- 파일 목록이 여기에 동적으로 추가됩니다 -->
                                </div>
                            </div>
                        </div>
                    </div>
                </div>

                <div class="separator"></div>

                <!-- 설정 섹션 -->
                <div class="space-y-4">
                    <h3>변환 설정</h3>
                    <div class="grid gap-6 md:grid-cols-2">
                        <!-- 언어 설정 -->
                        <div class="space-y-4">
                            <div class="space-y-6">
                                <div class="space-y-2">
                                    <label>언어 설정</label>
                                    <select id="language-select" class="select-trigger">
                                        <option value="auto">자동 감지</option>
                                        <option value="ko">한국어</option>
                                        <option value="en">영어</option>
                                        <option value="ja">일본어</option>
                                        <option value="zh">중국어</option>
                                        <option value="es">스페인어</option>
                                        <option value="fr">프랑스어</option>
                                        <option value="de">독일어</option>
                                        <option value="it">이탈리아어</option>
                                        <option value="pt">포르투갈어</option>
                                        <option value="ru">러시아어</option>
                                        <option value="ar">아랍어</option>
                                        <option value="hi">힌디어</option>
                                    </select>
                                </div>

                                <div class="space-y-3">
                                    <label>출력 형식</label>
                                    <div class="space-y-3">
                                        <div class="flex items-center space-x-2">
                                            <input type="checkbox" id="txt-format" checked>
                                            <label for="txt-format" class="cursor-pointer">
                                                텍스트 파일 (.txt)
                                            </label>
                                        </div>
                                        <div class="flex items-center space-x-2">
                                            <input type="checkbox" id="srt-format" checked>
                                            <label for="srt-format" class="cursor-pointer">
                                                자막 파일 (.srt)
                                            </label>
                                        </div>
                                    </div>
                                </div>
                            </div>
                        </div>

                        <!-- 상태 정보 -->
                        <div class="space-y-4">
                            <div class="card">
                                <div class="p-4 border-b">
                                    <h4>변환 정보</h4>
                                </div>
                                <div class="p-4 space-y-3">
                                    <div class="text-center space-y-2">
                                        <div class="flex justify-between">
                                            <span>선택된 파일</span>
                                            <span id="info-file-count">0개</span>
                                        </div>
                                        <div class="flex justify-between">
                                            <span>언어</span>
                                            <span id="info-language">자동 감지</span>
                                        </div>
                                        <div class="flex justify-between">
                                            <span>출력 형식</span>
                                            <span id="info-formats">TXT, SRT</span>
                                        </div>
                                    </div>
                                    
                                    <div class="separator"></div>
                                    
                                    <div class="space-y-2 text-muted-foreground">
                                        <p>• 지원 형식: MP3, WAV, M4A, MP4, AVI, MOV</p>
                                        <p>• 최대 파일 크기: 2GB</p>
                                        <p>• 완전 로컬 처리</p>
                                    </div>
                                </div>
                            </div>
                        </div>
                    </div>
                </div>

                <div class="separator"></div>

                <!-- 변환 시작 버튼 -->
                <div class="text-center">
                    <button id="start-button" class="button-primary w-full max-w-md" onclick="startTranscription()" disabled>
                        <!-- Play Icon SVG -->
                        <svg class="h-5 w-5 mr-2" fill="none" stroke="currentColor" viewBox="0 0 24 24">
                            <path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M14.828 14.828a4 4 0 01-5.656 0M9 10h1m4 0h1m-6 4h1m4 0h1M5 20h14a2 2 0 002-2V6a2 2 0 00-2-2H5a2 2 0 002 2z"/>
                        </svg>
                        <span id="button-text">음성 텍스트 변환 시작</span>
                    </button>
                </div>

                <!-- 진행률 표시 (처음에는 숨김) -->
                <div id="progress-section" class="card hidden">
                    <div class="p-4 border-b">
                        <div class="flex items-center justify-between">
                            <span>음성 텍스트 변환 진행 상황</span>
                            <div class="badge flex items-center gap-1">
                                <!-- Clock Icon SVG -->
                                <svg id="status-icon" class="h-4 w-4 text-blue-500" fill="none" stroke="currentColor" viewBox="0 0 24 24">
                                    <path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M12 8v4l3 3m6-3a9 9 0 11-18 0 9 9 0 0118 0z"/>
                                </svg>
                                <span id="status-text">변환 중...</span>
                            </div>
                        </div>
                    </div>
                    <div class="p-4 space-y-4">
                        <div class="space-y-2">
                            <div class="flex justify-between">
                                <span>전체 진행률</span>
                                <span><span id="completed-count">0</span>/<span id="total-count">0</span> 파일</span>
                            </div>
                            <div class="progress-bar">
                                <div id="overall-progress" class="progress-fill" style="width: 0%"></div>
                            </div>
                        </div>

                        <div id="current-file-section" class="space-y-2">
                            <div class="flex justify-between">
                                <span>현재 파일</span>
                                <span id="current-progress">0%</span>
                            </div>
                            <p id="current-file-name" class="text-muted-foreground truncate"></p>
                            <div class="progress-bar">
                                <div id="current-file-progress" class="progress-fill" style="width: 0%"></div>
                            </div>
                        </div>
                    </div>
                </div>

                <!-- 결과 미리보기 (처음에는 숨김) -->
                <div id="results-section" class="hidden">
                    <div class="separator"></div>
                    <div class="space-y-4">
                        <h3>변환 결과</h3>
                        <div class="space-y-4">
                            <div class="p-4 bg-muted rounded-lg">
                                <p class="text-muted-foreground mb-2">sample_audio.mp3</p>
                                <p>안녕하세요. 이것은 음성 텍스트 변환 결과의 예시입니다. 실제 환경에서는 Whisper 모델이 처리한 결과가 여기에 표시됩니다...</p>
                            </div>
                            <button class="button-primary w-full" onclick="downloadResults()">
                                <!-- Download Icon SVG -->
                                <svg class="h-4 w-4 mr-2" fill="none" stroke="currentColor" viewBox="0 0 24 24">
                                    <path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M12 10v6m0 0l-3-3m3 3l3-3M3 17V7a2 2 0 012-2h6l2 2h6a2 2 0 012 2v10a2 2 0 01-2 2H5a2 2 0 01-2-2z"/>
                                </svg>
                                결과 파일 다운로드
                            </button>
                        </div>
                    </div>
                </div>
            </div>
        </div>
    </div>

    <script>
        let selectedFiles = [];
        let isTranscribing = false;

        function handleFileSelect(input) {
            const files = Array.from(input.files);
            selectedFiles = [...selectedFiles, ...files];
            updateFileList();
            updateInfo();
            updateStartButton();
        }

        function updateFileList() {
            const fileList = document.getElementById('file-list');
            const selectedFilesContainer = document.getElementById('selected-files');
            const fileCount = document.getElementById('file-count');

            if (selectedFiles.length > 0) {
                selectedFilesContainer.classList.remove('hidden');
                fileCount.textContent = selectedFiles.length;
                
                fileList.innerHTML = '';
                selectedFiles.forEach((file, index) => {
                    const fileItem = document.createElement('div');
                    fileItem.className = 'file-item';
                    fileItem.innerHTML = `
                        <div class="flex items-center space-x-3">
                            <svg class="h-5 w-5 text-primary" fill="none" stroke="currentColor" viewBox="0 0 24 24">
                                <path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M9 19V6l12-3v13M9 19c0 1.105-1.343 2-3 2s-3-.895-3-2 1.343-2 3-2 3 .895 3 2zm12-3c0 1.105-1.343 2-3 2s-3-.895-3-2 1.343-2 3-2 3 .895 3 2zM9 10l12-3"/>
                            </svg>
                            <div>
                                <p class="truncate max-w-xs">${file.name}</p>
                                <p class="text-muted-foreground">${formatFileSize(file.size)}</p>
                            </div>
                        </div>
                        <button class="button-ghost" onclick="removeFile(${index})">
                            <svg class="h-4 w-4" fill="none" stroke="currentColor" viewBox="0 0 24 24">
                                <path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M6 18L18 6M6 6l12 12"/>
                            </svg>
                        </button>
                    `;
                    fileList.appendChild(fileItem);
                });
            } else {
                selectedFilesContainer.classList.add('hidden');
            }
        }

        function removeFile(index) {
            selectedFiles.splice(index, 1);
            updateFileList();
            updateInfo();
            updateStartButton();
        }

        function formatFileSize(bytes) {
            if (bytes === 0) return '0 Bytes';
            const k = 1024;
            const sizes = ['Bytes', 'KB', 'MB', 'GB'];
            const i = Math.floor(Math.log(bytes) / Math.log(k));
            return parseFloat((bytes / Math.pow(k, i)).toFixed(2)) + ' ' + sizes[i];
        }

        function updateInfo() {
            document.getElementById('info-file-count').textContent = selectedFiles.length + '개';
            
            const language = document.getElementById('language-select').value;
            const languageText = language === 'auto' ? '자동 감지' : language;
            document.getElementById('info-language').textContent = languageText;
            
            updateFormats();
        }

        function updateFormats() {
            const txtChecked = document.getElementById('txt-format').checked;
            const srtChecked = document.getElementById('srt-format').checked;
            const formats = [];
            if (txtChecked) formats.push('TXT');
            if (srtChecked) formats.push('SRT');
            
            document.getElementById('info-formats').textContent = formats.length > 0 ? formats.join(', ') : '없음';
        }

        function updateStartButton() {
            const button = document.getElementById('start-button');
            const txtChecked = document.getElementById('txt-format').checked;
            const srtChecked = document.getElementById('srt-format').checked;
            
            button.disabled = isTranscribing || selectedFiles.length === 0 || (!txtChecked && !srtChecked);
        }

        async function startTranscription() {
            if (selectedFiles.length === 0) {
                alert('변환할 파일을 먼저 선택해주세요.');
                return;
            }

            const txtChecked = document.getElementById('txt-format').checked;
            const srtChecked = document.getElementById('srt-format').checked;
            
            if (!txtChecked && !srtChecked) {
                alert('최소 하나의 출력 형식을 선택해주세요.');
                return;
            }

            isTranscribing = true;
            updateStartButton();
            
            document.getElementById('button-text').textContent = '음성 텍스트 변환 중...';
            document.getElementById('progress-section').classList.remove('hidden');
            document.getElementById('total-count').textContent = selectedFiles.length;
            
            try {
                for (let i = 0; i < selectedFiles.length; i++) {
                    const file = selectedFiles[i];
                    document.getElementById('current-file-name').textContent = file.name;
                    
                    // 파일 처리 시뮬레이션
                    for (let j = 0; j <= 100; j += 10) {
                        await new Promise(resolve => setTimeout(resolve, 200));
                        document.getElementById('current-progress').textContent = j + '%';
                        document.getElementById('current-file-progress').style.width = j + '%';
                    }
                    
                    document.getElementById('completed-count').textContent = i + 1;
                    document.getElementById('overall-progress').style.width = ((i + 1) / selectedFiles.length * 100) + '%';
                }
                
                // 완료 상태 표시
                document.getElementById('status-text').textContent = '완료됨';
                document.getElementById('status-icon').innerHTML = `
                    <path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M9 12l2 2 4-4m6 2a9 9 0 11-18 0 9 9 0 0118 0z"/>
                `;
                document.getElementById('status-icon').className = 'h-4 w-4 text-green-500';
                document.getElementById('current-file-section').classList.add('hidden');
                document.getElementById('results-section').classList.remove('hidden');
                
                alert('모든 파일의 음성 텍스트 변환이 완료되었습니다!');
            } catch (error) {
                alert('음성 텍스트 변환 중 오류가 발생했습니다.');
            } finally {
                isTranscribing = false;
                document.getElementById('button-text').textContent = '음성 텍스트 변환 시작';
                updateStartButton();
            }
        }

        function downloadResults() {
            alert('결과 파일이 다운로드되었습니다.');
        }

        // 이벤트 리스너 등록
        document.getElementById('language-select').addEventListener('change', updateInfo);
        document.getElementById('txt-format').addEventListener('change', function() {
            updateFormats();
            updateStartButton();
        });
        document.getElementById('srt-format').addEventListener('change', function() {
            updateFormats();
            updateStartButton();
        });

        // 초기 상태 설정
        updateInfo();
        updateStartButton();
    </script>
</body>
</html>
```

## 주요 UI 구성 요소

1. **헤더 섹션**
   - 마이크 아이콘
   - 제목: "Whisper 음성 텍스트 변환기"
   - 설명 텍스트

2. **파일 업로드 섹션**
   - 드래그 앤 드롭 존
   - 파일 선택 버튼
   - 선택된 파일 목록
   - 지원 형식 안내

3. **설정 섹션**
   - 언어 선택 드롭다운
   - 출력 형식 체크박스 (TXT, SRT)
   - 변환 정보 카드

4. **실행 및 진행률 섹션**
   - 변환 시작 버튼
   - 진행률 표시
   - 상태 정보

5. **결과 섹션**
   - 변환 결과 미리보기
   - 다운로드 버튼

## 색상 테마
- Primary: #030213 (다크 네이비)
- Background: #ffffff (화이트)
- Muted: #ececf0 (라이트 그레이)
- Border: rgba(0, 0, 0, 0.1)



