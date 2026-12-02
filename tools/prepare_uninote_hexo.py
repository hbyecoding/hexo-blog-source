"""Create the Hexo post from the standalone UniNote Markdown draft."""

from pathlib import Path


root = Path(__file__).resolve().parents[1]
draft = root / "zhihu-drafts/UniNote_统一多模态Embedding与排序_论文精读.md"
post = root / "source/_posts/uninote-multimodal-embedding-ranking.md"

lines = draft.read_text(encoding="utf-8").splitlines()
title = lines[0].removeprefix("# ")
body = "\n".join(lines[1:]).lstrip()
first_section = body.find("\n## 1.")
if first_section < 0:
    raise ValueError("Cannot find the first article section")
body = body[:first_section] + "\n<!-- more -->\n" + body[first_section:]
body = body.replace(
    "https://hbyecoding.github.io/images/uninote-figure2.png",
    "/images/uninote-figure2.png",
)

front_matter = (
    "---\n"
    f"title: '{title}'\n"
    "date: 2026-12-02\n"
    "tags:\n  - 论文精读\n  - Embedding\n  - 多模态检索\n"
    "categories:\n  - 研究笔记\n"
    "---\n\n"
)
post.write_text(front_matter + body.rstrip() + "\n", encoding="utf-8")
print(post)
