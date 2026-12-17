2511과 1:1 대응 — Qwen-Image-2.1로 같은 124장 만들기
- jobs.jsonl: 2511 때 실제로 쓴 문장 124줄을 한 글자도 바꾸지 않음 + 2511 로그의 시드 + 크기 1024x1536
- refs\: 2511 때 쓴 참고 그림 7장 그대로 (haru/moa/sia_anime_base, haru/moa/sia/doctor_sheet — 13편 저장소 원본)
- 바뀌는 것은 엔진 하나뿐

conda activate D:\users\mrobo\comfyui21
cd /d I:\AI\qwen\p13_same
python qwen_local.py jobs.jsonl --engine 2.1 --dry-run
python qwen_local.py jobs.jsonl --engine 2.1
(후보 1장씩. --variants 붙이지 않음)

결과: out_21 폴더와 log_21.csv를 보내 주세요.
