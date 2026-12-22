# Generated learning materials

Self-contained courses written with an AI assistant, one folder per topic, grouped by subject. Each takes a reader from no background to working expertise without sending them elsewhere.

| Subject | Topic | Read | What is inside |
|---|---|---|---|
| Astronomy | [Catching Light: how telescopes work](astronomy/telescopes/) | [PDF](astronomy/telescopes/telescopes.pdf) · [web](astronomy/telescopes/web/index.html) | 15 chapters, 65 figures (11 interactive), 14 Python programs, 88 recall cards, 48 problems |

GitHub shows the source of web pages, so clone the repository and open `web/index.html` in a browser. No server or internet connection is needed.

## Types of material

Every topic is written once, in Markdown, and built into several forms:

- **Web edition** (`web/`): live simulations with sliders, and recall cards with spaced repetition kept in your browser.
- **PDF booklet**: the same text, with each live figure shown at several settings.
- **Code** (`src/code/`): the programs from the text, which run on their own.
- **Flashcards** (`cards-anki.tsv`): import into Anki.

The same system can carry other forms for topics that suit them: a one-page cheat sheet, a worked case study with real data, a problem set, or a single stand-alone simulation.

## Adding a topic

Create `<subject>/<topic>/src/` and follow [`_kit/README.md`](_kit/README.md).
