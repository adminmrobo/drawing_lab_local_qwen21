구조 먼저 그리기 연구실 13 · Qwen-Image-2.1판 124장
(직접 만들기 A·B 54 + 실패·고친 16 + 연습 과제 54, 2511판과 같은 키·같은 시드)

창 1 — 2.1용 ComfyUI (닫지 않음)
    conda activate D:\users\mrobo\comfyui21
    cd /d I:\AI\ComfyUI_21
    python main.py --listen 127.0.0.1 --port 8189

창 2 — 그림 만들기
    cd /d I:\AI\qwen\p13_21\qwen_jobs
    python qwen_local.py --engine 2.1 --dry-run
    python qwen_local.py --engine 2.1 --limit 4
    python qwen_local.py --engine 2.1

결과: out_21 폴더, 기록 log_21.csv. 끝나면 둘을 zip으로 묶어 보내 주세요.
다시 뽑기: out_21에서 그 파일만 지우고 다시 실행.
