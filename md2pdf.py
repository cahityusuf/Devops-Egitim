import sys
import subprocess
import pathlib
import markdown

CSS = """
@page { size: A4; margin: 18mm 16mm; }
@page :first { margin: 0; }
* { box-sizing: border-box; }
body {
  font-family: -apple-system, "Segoe UI", Roboto, Helvetica, Arial, sans-serif;
  font-size: 10.5pt; line-height: 1.55; color: #1f2933; margin: 0;
}
h1, h2, h3, h4 { color: #0b3a66; line-height: 1.25; }
h2 { font-size: 16pt; border-bottom: 2px solid #0078d4; padding-bottom: 4px; margin-top: 4px; }
h3 { font-size: 12.5pt; color: #0078d4; }
h4 { font-size: 11pt; }
a { color: #0078d4; text-decoration: none; }
p { margin: 7px 0; }
code {
  font-family: "SFMono-Regular", Consolas, "Liberation Mono", Menlo, monospace;
  font-size: 9pt; background: #eef1f5; padding: 1px 4px; border-radius: 3px; color: #b5145c;
}
pre {
  background: #f6f8fa; border: 1px solid #e1e4e8; border-left: 3px solid #0078d4;
  border-radius: 4px; padding: 10px 12px; font-size: 8.6pt; line-height: 1.45;
  white-space: pre-wrap; word-break: break-word; page-break-inside: avoid;
}
pre code { background: none; padding: 0; color: #24292e; font-size: inherit; }
table { border-collapse: collapse; width: 100%; font-size: 9.3pt; margin: 10px 0; page-break-inside: avoid; }
th, td { border: 1px solid #d0d7de; padding: 6px 9px; text-align: left; vertical-align: top; }
th { background: #0078d4; color: #fff; }
tr:nth-child(even) td { background: #f6f8fa; }
blockquote {
  border-left: 4px solid #f0ad4e; background: #fff8ec; margin: 10px 0;
  padding: 8px 14px; color: #6b4e16;
}
ul, ol { margin: 8px 0; padding-left: 22px; }
li { margin: 3px 0; }
.page-break { page-break-before: always; }
.cover {
  height: 297mm; display: flex; flex-direction: column; justify-content: center;
  align-items: center; text-align: center; padding: 0 24mm;
  background: linear-gradient(160deg, #0b3a66 0%, #0078d4 100%); color: #fff;
}
.cover h1 { color: #fff; font-size: 32pt; margin: 0 0 6px; }
.cover h3 { color: #cfe6ff; font-weight: 500; margin: 0; }
.cover-sub { max-width: 140mm; margin: 28px auto; font-size: 12.5pt; color: #eaf4ff; line-height: 1.6; }
.cover-sub strong { color: #fff; }
.cover-meta { margin-top: 36px; color: #bcd9f5; font-size: 10pt; }
.cover code { background: rgba(255,255,255,.15); color: #fff; }
.exercise {
  background: #fff8ec; border: 1px solid #f0c674; border-left: 4px solid #e8910c;
  border-radius: 6px; padding: 2px 16px 10px; margin: 14px 0; page-break-inside: avoid;
}
.exercise h3 { color: #b5670a; }
.note {
  background: #eef6ff; border: 1px solid #b6d7f5; border-left: 4px solid #0078d4;
  border-radius: 6px; padding: 4px 16px; margin: 14px 0; page-break-inside: avoid;
}
"""

TEMPLATE = """<!DOCTYPE html>
<html lang="tr"><head><meta charset="utf-8"><title>{title}</title>
<style>{css}</style></head><body>{body}</body></html>"""

CHROME = "/Applications/Google Chrome.app/Contents/MacOS/Google Chrome"


def build(md_file):
    md_path = pathlib.Path(md_file).resolve()
    base = md_path.with_suffix("")
    html_path = base.with_suffix(".html")
    pdf_path = base.with_suffix(".pdf")

    text = md_path.read_text(encoding="utf-8")
    for cls in ("exercise", "cover", "note"):
        text = text.replace(f'<div class="{cls}">', f'<div class="{cls}" markdown="1">')

    body = markdown.markdown(
        text,
        extensions=["fenced_code", "tables", "md_in_html", "attr_list", "sane_lists"],
    )
    html = TEMPLATE.format(title=base.name, css=CSS, body=body)
    html_path.write_text(html, encoding="utf-8")

    subprocess.run(
        [CHROME, "--headless", "--disable-gpu", "--no-pdf-header-footer",
         f"--print-to-pdf={pdf_path}", f"file://{html_path}"],
        check=True, capture_output=True,
    )
    print("PDF:", pdf_path)


if __name__ == "__main__":
    build(sys.argv[1])
