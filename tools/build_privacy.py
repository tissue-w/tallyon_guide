"""앱 저장소의 docs/privacy_policy.md를 privacy/index.html로 바꾼다.

사용법: python3 tools/build_privacy.py <privacy_policy.md 경로>
(앱 저장소 문서의 형식 — 제목(#), 인용(>), 절(##), 목록(-)만 다룬다.)
"""
import html
import pathlib
import re
import sys

ROOT = pathlib.Path(__file__).resolve().parent.parent
LINK = re.compile(r"((?:https?://)?(?:privacy\.kisa\.or\.kr|www\.kopico\.go\.kr))")


EMAIL = re.compile(r"([A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Za-z]{2,})")


def inline(text: str) -> str:
    out = html.escape(text, quote=False)
    out = EMAIL.sub(lambda m: f'<a href="mailto:{m.group(1)}">{m.group(1)}</a>', out)
    return LINK.sub(
        lambda m: f'<a href="https://{m.group(1).split("://")[-1]}" rel="noopener">{m.group(1)}</a>', out
    )


def convert(md: str) -> tuple[str, str]:
    title, parts, in_list = "", [], False
    for raw in md.splitlines():
        line = raw.rstrip()
        if line.startswith("- "):
            if not in_list:
                parts.append("<ul>")
                in_list = True
            parts.append(f"  <li>{inline(line[2:])}</li>")
            continue
        if in_list:
            parts.append("</ul>")
            in_list = False
        if line.startswith("# "):
            title = line[2:]
        elif line.startswith("## "):
            parts.append(f"<h2>{inline(line[3:])}</h2>")
        elif line.startswith("> "):
            parts.append(f'<p class="ver">{inline(line[2:])}</p>')
        elif line:
            parts.append(f"<p>{inline(line)}</p>")
    if in_list:
        parts.append("</ul>")
    return title, "\n".join(parts)


def main() -> None:
    src = pathlib.Path(sys.argv[1]).read_text(encoding="utf-8")
    title, body = convert(src)
    tpl = (ROOT / "tools" / "privacy_template.html").read_text(encoding="utf-8")
    out = tpl.replace("{{TITLE}}", html.escape(title)).replace("{{BODY}}", body)
    dest = ROOT / "privacy" / "index.html"
    dest.parent.mkdir(exist_ok=True)
    dest.write_text(out, encoding="utf-8")
    print(f"wrote {dest.relative_to(ROOT)}")


if __name__ == "__main__":
    main()
