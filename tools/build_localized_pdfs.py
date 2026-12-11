#!/usr/bin/env python3
"""Generate searchable, localized documentation editions; do not alter evidence."""
import argparse
import html
import logging
import re
import subprocess
from pathlib import Path
from urllib.parse import unquote, urlsplit, quote
from weasyprint import HTML, default_url_fetcher

LOCALES = ('es','fr','zh-Hans','hi','ar','id','bn','ur')
NAMES = dict(zip(LOCALES, ('Español','Français','简体中文','हिन्दी','العربية','Bahasa Indonesia','বাংলা','اردو')))
LABEL = dict(zip(LOCALES, ('Documentación técnica','Documentation technique','技术文档','तकनीकी दस्तावेज़','الوثائق التقنية','Dokumentasi teknis','প্রযুক্তিগত নথি','تکنیکی دستاویزات')))
NOTICE = dict(zip(LOCALES, (
    'Edición documental asistida por IA; no es una traducción facsimilar del PDF v0.3 ni una solicitud de financiación.',
    'Édition documentaire assistée par IA ; ni traduction fac-similé du PDF v0.3 ni demande de financement.',
    'AI 辅助文档版；并非 v0.3 PDF 的逐页复刻译本，也不是资助申请。',
    'AI-सहायित दस्तावेज़ संस्करण; v0.3 PDF का हूबहू अनुवाद या वित्तपोषण आवेदन नहीं।',
    'نسخة وثائقية بمساعدة الذكاء الاصطناعي؛ ليست ترجمة مطابقة لصفحات PDF v0.3 ولا طلب تمويل.',
    'Edisi dokumentasi berbantuan AI; bukan terjemahan faksimile PDF v0.3 atau permohonan pendanaan.',
    'AI-সহায়তায় নথির সংস্করণ; v0.3 PDF-এর হুবহু অনুবাদ বা অর্থায়নের আবেদন নয়।',
    'AI کی مدد سے دستاویزی ایڈیشن؛ v0.3 PDF کا بعینہٖ ترجمہ یا فنڈنگ درخواست نہیں۔')))
DOCS = ['README.md','docs/architecture.md','docs/status.md','docs/evidence.md',
    'docs/validation-plan.md','docs/privacy-security.md','docs/sustainability.md',
    'docs/roadmap.md','docs/budget.md','docs/related-work.md','docs/risks.md',
    'docs/attribution.md','docs/references.md','media/README.md',
    'media/screenshots/guide.md','evidence/README.md','evidence/bridge/pytest-excerpt.md',
    'evidence/simon/faber-excerpt.md','evidence/simon/memory-r02/README.md',
    'presentation/README.md','CHANGELOG.md']
CSS = '''@page { size:A4; margin:16mm 14mm 18mm; @bottom-center { content:counter(page) " / " counter(pages); font-size:8pt; color:#52616e; } }
*{box-sizing:border-box} body{font-family:"Noto Sans","Noto Sans CJK SC","Noto Sans Devanagari","Noto Sans Bengali","Noto Sans Arabic",sans-serif;font-size:10pt;line-height:1.55;color:#152536;margin:0}
[lang=ar],[lang=ur]{font-family:"Noto Naskh Arabic","Noto Sans Arabic",sans-serif}
[lang=zh-Hans]{font-family:"Noto Sans CJK SC",sans-serif}
[lang=hi]{font-family:"Noto Sans Devanagari",sans-serif}
[lang=bn]{font-family:"Noto Sans Bengali",sans-serif}
h1,h2,h3{color:#123c4a;break-after:avoid;line-height:1.3}
h1{font-size:22pt;border-bottom:2px solid #218780;padding-bottom:6pt}
h2{font-size:15pt} h3{font-size:12pt} section{break-before:page}
.cover{break-before:auto;padding-top:40mm} .cover h1{font-size:34pt}
table{border-collapse:collapse;width:100%;table-layout:fixed;font-size:8.8pt}
th,td{padding:5pt;border:1px solid #b7c6cc;vertical-align:top;overflow-wrap:anywhere}
th{background:#e4f1f0} thead{display:table-header-group} tr{break-inside:avoid}
p,li{orphans:3;widows:3;overflow-wrap:anywhere} a{color:#185d70;overflow-wrap:anywhere}
img{max-width:100%;max-height:170mm;object-fit:contain;height:auto}
pre,code{direction:ltr;unicode-bidi:isolate;font-family:monospace;overflow-wrap:anywhere;white-space:pre-wrap;font-size:8pt}
pre{background:#edf2f5;padding:7pt} blockquote{border-inline-start:3px solid #218780;padding-inline-start:8pt}
.source{font-size:8pt;color:#52616e}'''

def build_html(root, locale, revision):
    base = root/'i18n'/locale
    url = f'https://github.com/Zulbrol/Cortex-Bridge-Simon-Research/blob/{revision}/'
    parts = []
    for rel in DOCS:
        src = base/rel
        fragment = subprocess.run(['pandoc','--from=gfm','--to=html5',str(src)],
            check=True,capture_output=True,text=True).stdout
        def rewrite(m):
            attr,val = m.groups()
            u = urlsplit(html.unescape(val))
            if u.scheme or u.netloc or not u.path:
                return m.group(0)
            target = (src.parent/unquote(u.path)).resolve()
            target.relative_to(root)
            if not target.exists():
                raise ValueError(f'{src}: {val}')
            new = target.as_uri() if attr=='src' else url+quote(target.relative_to(root).as_posix())+('#'+u.fragment if u.fragment else '')
            return f'{attr}="{html.escape(new,quote=True)}"'
        fragment = re.sub(r'\b(href|src)="([^"]+)"',rewrite,fragment)
        parts.append(f'<section><p class="source"><a href="{url+quote(src.relative_to(root).as_posix())}">{html.escape(rel)}</a></p>{fragment}</section>')
    direction = 'rtl' if locale in ('ar','ur') else 'ltr'
    return f'<!doctype html><html lang="{locale}" dir="{direction}"><meta charset="utf-8"><title>Cortex · Bridge · Simon — {LABEL[locale]}</title><style>{CSS}</style><body><section class="cover"><p>ZULBROL / CORTEX · BRIDGE · SIMON</p><h1>{LABEL[locale]}</h1><h2>{NAMES[locale]}</h2><p>{NOTICE[locale]}</p><p class="source" dir="ltr">Source revision: {html.escape(revision)}</p></section>{"".join(parts)}</body></html>'

def main():
    p=argparse.ArgumentParser()
    p.add_argument('--root',type=Path,default=Path(__file__).resolve().parents[1])
    p.add_argument('--output',type=Path,required=True)
    p.add_argument('--revision',required=True)
    p.add_argument('--locales',nargs='+',choices=LOCALES,default=LOCALES)
    a=p.parse_args()
    root=a.root.resolve()
    out=a.output.resolve()
    out.mkdir(parents=True,exist_ok=True)
    def fetch(url):
        u=urlsplit(url)
        if u.scheme!='file' or u.netloc:
            raise ValueError('PDF renderer accepts only local repository assets')
        Path(unquote(u.path)).resolve().relative_to(root)
        return default_url_fetcher(url)
    class Errors(logging.Handler):
        def __init__(self):
            super().__init__(logging.ERROR)
            self.messages=[]
        def emit(self,record):
            self.messages.append(record.getMessage())
    logger=logging.getLogger('weasyprint')
    for loc in a.locales:
        f=out/f'Research-Documentation.{loc}.pdf'
        handler=Errors()
        logger.addHandler(handler)
        try:
            HTML(string=build_html(root,loc,a.revision),base_url=root.as_uri(),url_fetcher=fetch).write_pdf(f)
        finally:
            logger.removeHandler(handler)
        if handler.messages:
            raise RuntimeError(f'{loc}: {handler.messages}')
        s=subprocess.run(['pdftotext',str(f),'-'],check=True,capture_output=True,text=True).stdout
        if len(s.strip())<100 or '\ufffd' in s:
            raise RuntimeError(f'Invalid text extraction: {f}')
        print(f'PASS {f.name}: {len(s)} extracted characters, {f.stat().st_size} bytes')
if __name__=='__main__':
    main()
