"""Build index.html (bilingual) and en.html (English) from src/template.html."""
import sys
from pathlib import Path

ROOT = Path(__file__).parent
TPL = (ROOT / "src" / "template.html").read_text()
HEAD = ('<!doctype html>\n<html lang="{lang}">\n<head>\n<meta charset="utf-8">\n'
        '<meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover">\n'
        '<style>body{{margin:0}}[hidden]{{display:none!important}}</style>\n')

def render(lang, link):
    return (TPL.replace("__LANG__", lang)
               .replace("__TITLE__", "Degree Forecast")
               .replace("__FONTS__", "&family=Noto+Sans+SC:wght@400;500;600" if lang == "zh" else "")
               .replace("__LANGLINK__", link)
               .replace("__ADMLINK__", "2027 Admissions Timeline" if lang == "en" else "录取时间线 Timeline"))

(ROOT / "index.html").write_text(HEAD.format(lang="zh-CN") + render("zh", '<a class="lang" href="en.html">English</a>') + "\n</html>\n")
(ROOT / "en.html").write_text(HEAD.format(lang="en") + render("en", '<a class="lang" href="index.html">中英混合</a>') + "\n</html>\n")
if len(sys.argv) > 1:  # optional: artifact copy without document wrapper or language link
    Path(sys.argv[1]).write_text(render("zh", "").replace('<a class="lang" href="admissions.html">录取时间线 Timeline</a>', ""))
