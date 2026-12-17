2511과 같은 조건으로 2.1 돌리기 (124장)
- 문장·참고 그림·크기(1024x1536)·시드를 2511 때와 똑같이 둠. 바꾼 것은 엔진 하나.
- 2511을 돌렸던 꾸러미 폴더(refs\haru_anime_base.png 등이 있는 곳)에 jobs_same_70.jsonl·jobs_same_54.jsonl을 넣고 실행.

conda activate D:\users\mrobo\comfyui21
cd /d <2511 make_fail 70장 폴더>
python qwen_local.py jobs_same_70.jsonl --engine 2.1 --dry-run
python qwen_local.py jobs_same_70.jsonl --engine 2.1 --variants 2
cd /d <2511 practice 54장 폴더>
python qwen_local.py jobs_same_54.jsonl --engine 2.1 --variants 2
결과: 각 폴더의 out_21, log_21.csv → 둘 다 보내 주세요.
