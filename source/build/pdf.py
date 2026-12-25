"""Prints the four revision sheets to PDF. Run after build.py."""
import pathlib
from playwright.sync_api import sync_playwright
S=pathlib.Path(__file__).parent.parent/'site'
with sync_playwright() as p:
    b=p.chromium.launch()
    for c in('cv','discrete','energy','mobile'):
        g=b.new_page(color_scheme='light');g.goto(f'file://{S}/{c}.html#rules');g.wait_for_timeout(600);g.pdf(path=S/f'assets/{c}-revision-sheet.pdf',prefer_css_page_size=True,print_background=True)
