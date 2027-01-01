# Introducing Chemistry on a Deeper Level: site source

## Deploy (no build needed)
Upload the contents of `dist/` (or the separate `icdl-site.zip`) to Cloudflare Pages
via Workers & Pages > Create > Pages > Upload assets.

## Or connect a Git repo
Build command: `python3 build.py`   Build output directory: `dist`

## Preview locally
    python3 build.py
    cd dist && python3 -m http.server 8000     # then open http://localhost:8000

## Add a lesson
1. Create `content/unit-1/1-2-3.md` (plain text with a little Markdown).
2. In `book.json`, add `"file": "unit-1/1-2-3.md"` to that lesson. Lessons without a `file` show as "Soon".
3. Run `python3 build.py` and re-upload.

## Add a unit
Copy a unit block in `book.json`, give it a new `slug` (e.g. `unit-7`), add its `content/unit-7/` files, rebuild.

## Markdown supported
Paragraphs, `### Subheading`, `1.` lists, `- ` lists, `| tables |`, `**bold**`, `*italic*`, and figures:
`![alt text](images/file.png "Caption")` (put the PNG or SVG in `static/images/`).

| Write | To get |
|---|---|
| `H~2~O`, `Na^+^` | subscript, superscript |
| `{top // bottom}` | a stacked fraction |
| `> E = hf` | a centred equation line |
| `[[2.4.1]]` | a link to that lesson, with its title (the build warns if it doesn't exist) |
| `[text](https://...)` | an outside link |

Three kinds of box. Each ends with a line that is only `:::`

    :::example Title        a worked example
    :::deeper Title         a collapsed "Going deeper" section
    :::quiz                 "Check yourself": lines starting with Q: and A:, answers hidden until clicked

## Lesson shape
Hook, core idea, worked example, common misconceptions, going deeper, check yourself.

## Images
Originals are used untouched. In dark mode they are colour-inverted by CSS only (see `--img-filter` in `static/style.css`).
The SVG diagrams are drawn by the scripts in `tools/` (`draw.py` is the drawing kit). To change one, edit its function and run
`python3 tools/figures_1_2.py` (or `figures_3_4.py`, `figures_5_6.py`), then rebuild.
