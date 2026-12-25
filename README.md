# Final exam revision

Computer Vision, Discrete Mathematics, Energy Conversion and Mobile Communication. Open `index.html`.
The earlier electrical machines revision is unchanged in `machines/`.

Edit the text in `source/content/*.md`, then run `source/build/build.py` and `pdf.py` (exam dates, roadmaps, day plan, lesson priorities and videos are in `plan.py`; needs `katex` and two `@fontsource-variable` fonts from npm; the paths at the top expect `/home/claude/rev`).

The plan, clock, points and answers are kept in the browser. A device can be linked to a private dashboard, which then sends marks and keeps the progress the same on every device. No marks are in this repository.
When only `plan.py`, the scripts or the style changed, `apply.py` writes them into the built pages here, with no npm or markdown packages.
Tests: `test.py <address>` (its plan checks still name the December 25 plan) for the site, `e2e.py` for two linked devices.
