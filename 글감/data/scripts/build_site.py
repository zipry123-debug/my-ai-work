# src/index.html에 단어 목록(data/words.json)과 주제 생성기(data/topic-generator.js)를 넣어
# 파일 하나짜리 index.html을 만든다. 단어나 생성기를 고친 뒤 다시 실행하면 된다.
# 실행: python data/scripts/build_site.py   (프로젝트 폴더에서)
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
page = (ROOT / "src" / "index.html").read_text(encoding="utf-8")
words = json.loads((ROOT / "data" / "words.json").read_text(encoding="utf-8"))["words"]
gen = (ROOT / "data" / "topic-generator.js").read_text(encoding="utf-8")

for mark in ("/*BUILD:GENERATOR*/", "/*BUILD:WORDS*/{}"):
    if page.count(mark) != 1:
        raise SystemExit(f"src/index.html에서 {mark} 표시를 정확히 하나 찾지 못했습니다.")

data = json.dumps(words, ensure_ascii=False, separators=(",", ":"))
out = page.replace("/*BUILD:GENERATOR*/", gen.strip()).replace("/*BUILD:WORDS*/{}", data)
if "</script" in (gen + data).lower():
    raise SystemExit("데이터 안에 </script가 있어 페이지가 깨질 수 있습니다.")

(ROOT / "index.html").write_text(out, encoding="utf-8")
print(f"index.html 생성: 단어 {sum(map(len, words.values()))}개, {len(out.encode('utf-8')) // 1024}KB")
