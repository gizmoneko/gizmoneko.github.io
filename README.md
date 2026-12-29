# gizmoNeko docs

The documentation of the gizmoNeko tools, published at https://gizmoneko.github.io.

- `src/*.md` holds the text, one file for each product. `media/` holds the films and pictures.
- `python build.py` makes the pages. It needs nothing but Python. The list of the extra lines (`!loop`, `!picture`, `!youtube`, `!watch` …) stands at the top of that file.
- A new product: add `src/<name>.md`, put its name into `ORDER` in `build.py`, add `media/cover-<name>.webp`.
