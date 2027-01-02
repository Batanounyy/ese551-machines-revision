"""Prints the revision sheets and the chapter summaries to PDF. Run after build.py."""
import pathlib
from playwright.sync_api import sync_playwright
S=pathlib.Path(__file__).resolve().parents[2]
with sync_playwright() as p:
    b=p.chromium.launch()
    for c,i,f in(('cv','rules','revision-sheet'),('discrete','rules','revision-sheet'),('energy','rules','revision-sheet'),('mobile','rules','revision-sheet'),('mobile','sum1','chapter-1-summary')):
        g=b.new_page(color_scheme='light');g.goto(f'file://{S}/{c}.html#{i}');g.wait_for_timeout(600);g.pdf(path=S/f'assets/{c}-{f}.pdf',prefer_css_page_size=True,print_background=True)
