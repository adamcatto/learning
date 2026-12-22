# The kit

Turns a folder of Markdown, figure scripts and code into a website, a PDF and an Anki deck.

```bash
python _kit/build.py astronomy/telescopes
```

Add one word to build a part: `figs`, `code`, `web` or `pdf`. Add `--force` to ignore the cache. Only changed figures and programs are run again.

## Requirements

- Python 3.11+ with `numpy scipy matplotlib pygments pypdf`
- [pandoc](https://pandoc.org) 3
- Node with `playwright` and its Chromium (for the PDF)

Fonts (SIL Open Font License) and KaTeX (MIT) are included.

## A topic folder

```
src/book.json        title, subtitle, blurb, search text
src/cover.jpg        cover picture
src/chapters/*.md    one file per chapter, in file-name order
src/figures/*.py     each script saves figures with plots.save(fig, "id")
src/code/*.py        programs shown in the text, with the output they really print
src/widgets/*.js     interactive figures: Lab.W.name = U => { ... }
src/data/            data used by code and figures
web/  *.pdf  cards-anki.tsv     built files, do not edit
```

## Markup

Pandoc Markdown, with a few additions. A chapter starts with `id`, `n` (its number, or `-`), `part`, `title` and `lede` between `---` lines.

| Write | To get |
|---|---|
| `{{fig ID wide \| caption}}` | a figure; `wide` uses the margin too |
| `{{widget NAME \| web caption \| FIGID \| print caption}}` | a live figure on the web, a static one in print, with one number |
| `{{code file.py \| title}}` | a listing followed by its output |
| `$$ ... $$ {#eq:ID}` | a numbered equation |
| `{@fig:ID}` `{@eq:ID}` `{@ch:ID}` `{@code:NAME}` | a cross-reference; unknown ones stop the build |
| `^[text]` | a side note |
| `::: math Title` … `:::` | a derivation box; also `key`, `history`, `algo` |
| `::: cards` with `Q:` and `A:` lines | recall cards; put several small blocks in a chapter, each after the idea it tests. The PDF gathers them at the chapter's end |
| `::: problems` with `P:` and `S:` lines | problems with solutions |

Inside captions write `\lvert` or `\mid` for a vertical bar.

## Writing

- Say what it means before how it is calculated. Every figure must teach something the text cannot.
- Every number in the text should come from a program, a derivation or a source.
- Mark simulated pictures as simulated.
