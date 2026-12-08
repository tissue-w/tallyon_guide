"""notices/notices.json을 검사하고 notices/index.html을 만든다.

사용법: python3 tools/build_notices.py
- notices.json은 나중에 앱이 그대로 읽을 수 있게 만든 형식이다(README의 '공지사항' 참고).
- 본문은 일반 글자만 쓴다(HTML·마크다운 없음). 줄바꿈은 \\n.
"""
import datetime
import html
import json
import pathlib
import re
import sys

ROOT = pathlib.Path(__file__).resolve().parent.parent
SRC = ROOT / "notices" / "notices.json"
DEST = ROOT / "notices" / "index.html"

TYPES = {"notice": "공지", "update": "업데이트", "planned": "개발 예정"}
ID_RE = re.compile(r"^[a-z0-9][a-z0-9-]{2,63}$")
LIMITS = {"title": 60, "body": 2000}


def fail(msg: str) -> None:
    print(f"오류: {msg}", file=sys.stderr)
    sys.exit(1)


def validate(data: dict) -> list[dict]:
    if data.get("schema") != 1:
        fail("schema는 1이어야 합니다")
    notices = data.get("notices")
    if not isinstance(notices, list):
        fail("notices는 목록이어야 합니다")
    seen = set()
    for n in notices:
        nid = n.get("id", "")
        if not ID_RE.match(nid):
            fail(f"id 형식이 잘못됐습니다: {nid!r} (영어 소문자·숫자·하이픈 3~64자)")
        if nid in seen:
            fail(f"id가 겹칩니다: {nid}")
        seen.add(nid)
        if n.get("type") not in TYPES:
            fail(f"{nid}: type은 {', '.join(TYPES)} 중 하나")
        for key, limit in LIMITS.items():
            value = n.get(key)
            if not isinstance(value, str) or not value.strip():
                fail(f"{nid}: {key}가 비었습니다")
            if len(value) > limit:
                fail(f"{nid}: {key}가 {limit}자를 넘습니다")
        try:
            datetime.date.fromisoformat(n.get("date", ""))
        except ValueError:
            fail(f"{nid}: date는 YYYY-MM-DD")
        version = n.get("version")
        if version is not None and not re.fullmatch(r"\d+\.\d+\.\d+", version):
            fail(f"{nid}: version은 1.2.3 형식 또는 null")
        if not isinstance(n.get("popup", False), bool):
            fail(f"{nid}: popup은 true/false")
    return sorted(notices, key=lambda n: (n["date"], n["id"]), reverse=True)


def render(notices: list[dict]) -> str:
    items = []
    for n in notices:
        meta = [TYPES[n["type"]], n["date"]]
        if n.get("version"):
            meta.append(f"v{n['version']}")
        body = "<br>".join(html.escape(line) for line in n["body"].split("\n"))
        items.append(
            f'<article id="{n["id"]}" class="{n["type"]}">\n'
            f'  <p class="meta">{" · ".join(html.escape(m) for m in meta)}</p>\n'
            f'  <h2>{html.escape(n["title"])}</h2>\n'
            f"  <p>{body}</p>\n"
            "</article>"
        )
    if not items:
        items.append('<p class="empty">아직 공지가 없어요.</p>')
    tpl = (ROOT / "tools" / "notices_template.html").read_text(encoding="utf-8")
    return tpl.replace("{{BODY}}", "\n".join(items))


def main() -> None:
    data = json.loads(SRC.read_text(encoding="utf-8"))
    notices = validate(data)
    DEST.write_text(render(notices), encoding="utf-8")
    print(f"wrote {DEST.relative_to(ROOT)} ({len(notices)}건)")


if __name__ == "__main__":
    main()
