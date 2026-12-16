2511 vs 2.1 비교 6장 (6장) — 로컬 Qwen(5060 Ti) 전용, API 키·비용 없음

준비: Anaconda Prompt 창 하나에서 ComfyUI를 켜 둔다 (닫지 않음)
    conda activate D:\users\mrobo\comfyui
    cd /d I:\AI\ComfyUI
    python main.py --listen 127.0.0.1 --port 8188   (자동 실행을 등록했으면 이미 켜져 있음)

1) 이 zip을 I:\AI\qwen 에 푼다 → qwen_jobs 폴더
2) 다른 Anaconda Prompt 창에서:
    conda activate D:\users\mrobo\comfyui
    cd /d I:\AI\qwen\qwen_jobs
3) 목록 확인:      python qwen_local.py --dry-run   (화질 high = 8단계 + 2배 키우기, 장당 약 95초)
4) 첫 두 장 시험:  python qwen_local.py --limit 6 --variants 3   (--limit은 만든 파일 수)
5) 전체:           python qwen_local.py --variants 3
   - 여러 개 뽑아 고르기: python qwen_local.py --variants 3   (키, 키__v2, 키__v3)
   - 다시 뽑기: out 에서 그 파일만 지우고 다시 실행
6) 끝나면 out 폴더와 log.csv 를 zip으로 묶어 보내 주세요.
