
from pathlib import Path
from html import escape
from urllib.parse import quote

repo = Path(__file__).parent
folder = repo / "source" / "code"
output = folder / "index.html"

files = sorted(
    p for p in folder.rglob("*")
    if p.is_file() and p != output
)

html = [
    "<!DOCTYPE html>",
    "<html>",
    "<head>",
    '<meta charset="UTF-8">',
    "<title>Source Code Index</title>",
    "</head>",
    "<body>",
    "<h1>Source Code Index</h1>",
    "<p>All project source files.</p>"
]

# Group files by their parent folder
groups = {}

for file in files:
    relative = file.relative_to(folder)
    parent = relative.parent.as_posix()
    groups.setdefault(parent, []).append((file, relative))

for parent, entries in sorted(groups.items()):
    html.append(f"<h2>{escape(parent)}</h2>")
    html.append("<ul>")

    for file, relative in entries:
        link = quote(relative.as_posix(), safe="/")
        name = escape(relative.name)
        html.append(f'<li><a href="{link}">{name}</a></li>')

    html.append("</ul>")

html += [
    "</body>",
    "</html>"
]

output.write_text("\n".join(html), encoding="utf-8")

print(f"Generated master index with {len(files)} files!")
