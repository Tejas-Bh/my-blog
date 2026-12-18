from pathlib import Path
import re


def footer_credit():
    return 'Tejas Bhagawatula | built with <a href="https://github.com/Tejas-Bh/fsp">fsp</a> and apache2'


def _parse_frontmatter(text: str) -> dict[str, str]:
    match = re.match(r"^---\s*\n(.*?)\n---\s*\n", text, re.DOTALL)
    if not match:
        return {}
    meta = {}
    for line in match.group(1).splitlines():
        if ":" in line:
            key, val = line.split(":", 1)
            meta[key.strip()] = val.strip().strip('"').strip("'")
    return meta


def blog_posts(exclude=("index", "looking-down", "portfolio", "contact")) -> str:
    content_dir = Path("content")
    if not content_dir.exists():
        return ""

    posts = []
    for path in sorted(content_dir.glob("*.md")):
        slug = path.stem
        if slug in exclude:
            continue
        meta = _parse_frontmatter(path.read_text(encoding="utf-8"))
        title = meta.get("title", slug)
        date = meta.get("date", "")
        posts.append((date, slug, title))

    # Sort newest date first when dates are present
    posts.sort(key=lambda item: item[0], reverse=True)

    if not posts:
        return "<p>No posts yet.</p>"

    items = []
    for date, slug, title in posts:
        date_part = f" <code>{date}</code>" if date else ""
        items.append(f'<li><a href="/{slug}">{title}</a>{date_part}</li>')

    return "<ul>\n" + "\n".join(items) + "\n</ul>"
