# Zaker ذاكر

Study plan and final exam revision for Computer Vision, Discrete Mathematics, Energy Conversion and Mobile Communication. Open `index.html`.
The earlier electrical machines revision is unchanged in `machines/`.

## Change something

Text is in `source/content/*.md`. Exam dates, the day plan, roadmaps, lesson priorities and videos are in `source/build/plan.py`.
Then run `python3 source/build/build.py` (needs `markdown-it-py`, and once `npm i katex` in `source/build` to check the formulas). It writes the pages at the top of this repository.
`pdf.py` prints the four revision sheets and the Chapter 1 summary again. `book.py` prints the whole Mobile course with the ten mock finals as one book (`assets/mobile-revision-book.pdf`).

Extra lines in the text files: `!ar` Arabic line (hidden until someone presses عربي), `[[...]]` at the end of a sentence, list item, table cell or answer is its Arabic, `!hint` a hint that opens, `!app name` something to move (`apps.js`), `!do type` a question with new numbers (`solve.js`), `!steps q1` repeats the step boxes of that page. Boxes: `rule`, `steps`, `easy`, `tip`, `watch`, `idea`, `ex`, `q`, `mcq`, `qa`, `sym` (a table of symbols: `symbol | English | Arabic | unit`, both names always visible). In a Mobile lecture part, `### ` headings make numbered steps in teaching order, and practice and questions come after `!end`.

## Tests

`test.py` opens every page on a phone and a PC size and uses every feature. `verify_types.py` works out the Mobile question types again in Python and compares, and `verify_exam.py` does the same for the mock finals (`exam.js`) and their marking. `e2e.py` checks two linked devices.

## Privacy

The plan, clock, points and answers stay in the browser. A device can be linked to a private dashboard, which then sends marks and keeps the progress the same on every device. No marks are in this repository.
