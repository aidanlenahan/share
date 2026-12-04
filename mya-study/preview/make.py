"""Build set-picker design previews from the current index.html.

Usage: python preview/make.py   (then open http://localhost:8765/preview/)
Writes preview/a.html .. d.html, each = index.html + picker.css + picker.js with data-variant set.
"""
from pathlib import Path

HERE = Path(__file__).resolve().parent
SRC = (HERE.parent / "index.html").read_text(encoding="utf-8")
CSS = (HERE / "picker.css").read_text(encoding="utf-8")
JS = (HERE / "picker.js").read_text(encoding="utf-8")
NAMES = {"a": "Command palette", "b": "Mega menu", "c": "Side drawer", "d": "Launcher"}

assert SRC.count('<html lang="en">') == 1 and SRC.count("</head>") == 1 and SRC.rstrip().endswith("</html>")
for v in NAMES:
    out = (SRC.replace('<html lang="en">', f'<html lang="en" data-variant="{v}">')
              .replace("</head>", f"<style>\n{CSS}\n</style>\n</head>")
              .replace("<title>MYA Study</title>", f"<title>MYA Study · {v.upper()} {NAMES[v]}</title>"))
    i = out.rindex("</body>")
    out = out[:i] + f"<script>\n{JS}\n</script>\n" + out[i:]
    (HERE / f"{v}.html").write_text(out, encoding="utf-8")

links = "".join(f'<li><a href="{v}.html"><b>{v.upper()}</b> {n}</a></li>' for v, n in NAMES.items())
(HERE / "index.html").write_text(f"""<!doctype html><meta charset="utf-8"><title>Set picker designs</title>
<style>body{{font:16px/1.6 system-ui;max-width:520px;margin:12vh auto;padding:0 20px}}a{{color:inherit}}li{{margin:6px 0}}</style>
<h1>Set picker designs</h1><ul>{links}</ul><p>Click the picker in the header, or press Ctrl K or /. Switch designs with the pill in the bottom-right.</p>
""", encoding="utf-8")
print("wrote", ", ".join(f"{v}.html" for v in NAMES))
