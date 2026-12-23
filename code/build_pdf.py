"""report.md -> report.pdf through headless Chrome (set CHROME to override the binary)."""
import os
import re
import subprocess
import tempfile
from pathlib import Path

import markdown

ROOT = Path(__file__).resolve().parents[1]
FONTS = ROOT / "fonts"  # optional: put Inter.ttf and InterTight.ttf here, otherwise system fonts are used
body = markdown.markdown((ROOT / "report.md").read_text(), extensions=["tables", "fenced_code", "sane_lists"])
# keep each figure together with its caption
body = re.sub(r'<p>(<img[^>]+>)</p>\s*<p><em>(Figure.*?)</em></p>', r'<figure>\1<figcaption>\2</figcaption></figure>', body, flags=re.S)
css = f"""
@font-face {{ font-family: Inter; src: url('{(FONTS / "Inter.ttf").as_uri()}'); font-weight: 100 900 }}
@font-face {{ font-family: 'Inter Tight'; src: url('{(FONTS / "InterTight.ttf").as_uri()}'); font-weight: 100 900 }}
@page {{ size: A4; margin: 20mm 21mm 20mm; @bottom-center {{ content: "Unscored · The Other Side of 48 · " counter(page) "/" counter(pages); font: 8pt Inter, sans-serif; color: #6E6E77 }} }}
body {{ font: 9.8pt/1.52 Inter, sans-serif; color: #16171A; margin: 0 }}
h1, h2, h3 {{ font-family: 'Inter Tight', Inter, sans-serif; line-height: 1.2; break-after: avoid }}
h1 {{ font-size: 28pt; font-weight: 760; margin: 0 0 8pt }} h2 {{ font-size: 15.5pt; font-weight: 720; margin: 22pt 0 7pt }} h3 {{ font-size: 11.5pt; font-weight: 680; margin: 15pt 0 5pt }}
p {{ margin: 0 0 7.5pt; orphans: 3; widows: 3 }} ul, ol {{ margin: 0 0 8pt; padding-left: 16pt }} li {{ margin-bottom: 3.5pt }}
hr {{ border: 0; border-top: 1.5pt solid #D9660A; margin: 11pt 0 }}
table {{ border-collapse: collapse; width: 100%; font-size: 9pt; margin: 6pt 0 11pt; break-inside: avoid }}
th {{ text-align: left; font-weight: 650; border-bottom: 1pt solid #16171A }} th, td {{ padding: 4.5pt 7pt 4.5pt 0; vertical-align: top }} td {{ border-bottom: .5pt solid #DCDCE0 }}
figure {{ margin: 9pt 0 11pt; break-inside: avoid }} img {{ width: 90%; display: block }} figcaption {{ font-size: 8.6pt; color: #5A5A62; margin-top: 3pt }}
code {{ font: 8.6pt 'DejaVu Sans Mono', monospace }} pre {{ background: #F4F4F6; padding: 8pt 10pt; break-inside: avoid; white-space: pre-wrap }}
"""
html = f'<!doctype html><html lang="en"><head><meta charset="utf-8"><title>The Other Side of 48 · Unscored</title><base href="{ROOT.as_uri()}/"><style>{css}</style></head><body>{body}</body></html>'
with tempfile.TemporaryDirectory() as t:
    src, pdf = Path(t) / "report.html", Path(t) / "report.pdf"
    src.write_text(html)
    subprocess.run([os.environ.get("CHROME", "google-chrome"), "--headless", "--no-sandbox", "--disable-gpu", "--allow-file-access-from-files",
                    "--no-pdf-header-footer", f"--print-to-pdf={pdf}", src.as_uri()], check=True, capture_output=True, timeout=90)
    (ROOT / "report.pdf").write_bytes(pdf.read_bytes())
print("report.pdf written")
