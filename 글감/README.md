# 글감

버튼을 누르면 글쓰기 주제 문장과 소재 단어를 무작위로 뽑아 주는 사이트입니다.

## 파일
- `index.html` — 배포되는 완성본(직접 고치지 않음)
- `src/index.html` — 화면 원본
- `data/words.json` — 소재 단어 6,526개(사람·사물·장소·자연·음식·동식물)
- `data/topic-generator.js` — 주제 문장 생성기
- `data/scripts/build_site.py` — 위 파일을 합쳐 `index.html`을 만든다
- `data/scripts/build.py`, `exclude.py`, `mapcat.py` — 사전 원본에서 단어 목록을 만든다

원본이나 데이터를 고친 뒤:

```bash
python data/scripts/build_site.py
```

단어 목록을 다시 만들려면 [한국어기초사전 사전 전체 내려받기](https://krdict.korean.go.kr/download/downloadPopup)에서 JSON 파일을 받아 `data/raw/`에 두고 `survey2.py` → `build.py` 순서로 실행한다.

## 라이선스
단어 데이터는 [국립국어원 한국어기초사전](https://krdict.korean.go.kr)에서 가져와 일부 단어를 골라 분류한 것으로, [CC BY-SA 2.0 KR](https://creativecommons.org/licenses/by-sa/2.0/kr/)을 따릅니다. `data/words.json`과 `index.html` 안의 단어 목록도 같은 조건으로 이용할 수 있습니다.
