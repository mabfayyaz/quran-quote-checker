# Quran Quote Checker

Checks whether a quote from the Quran is correctly worded and cited, by finding the verses it most likely comes from.

> **Scope:** this tool checks wording and references against a source text. It does **not** interpret verses or give religious rulings.

This is project 1 of a 12-month, build-in-public programme on **trustworthy, source-grounded AI for high-stakes texts**. The same problem appears wherever AI quotes sources: legal citations, clinical guidelines and regulations.

## Status

**Week 1 (December 2026): fuzzy word-matching baseline.** It works on the English translation only. There is no web app yet.

| Measure (10-case test set) | Result |
| --- | --- |
| Right verse ranked first (real quotes) | 3 of 8 (38%) |
| Right verse in top 5 (real quotes) | 5 of 8 (62%) |
| Altered quotes ranked first | 0 of 3 |
| Highest score for an invented quote | 77.3 / 100 |
| Lowest score for a correct first match | 78.9 / 100 |

**Main finding:** matching on words measures how *similar* a quote looks, not whether it is *authentic*. An invented quote scored almost as high as a real one, so no single score threshold can separate them. Next: meaning-based search (embeddings), a larger test set and a live web app.

## How it works

1. Loads all 6,236 verses (Arabic text plus the Saheeh International English translation) from Tanzil.
2. Lowercases both the quote and the verses and strips punctuation.
3. Scores every verse with RapidFuzz `token_set_ratio`, which compares the words a quote and a verse share, so a short quote from inside a long verse can still score highly.
4. Returns the 5 best matches with their references (sura:aya) and scores out of 100.

## How to run

Requires Python 3.12 or later.

```bash
git clone https://github.com/mabfayyaz/quran-quote-checker.git
cd quran-quote-checker
python -m venv .venv
# Windows: .venv\Scripts\Activate.ps1    macOS/Linux: source .venv/bin/activate
pip install -r requirements.txt
```

Download the data from Tanzil into a `data/` folder (both as **Text (with aya numbers)**):

- `data/quran-simple-clean.txt`: Quran text, type *Simple (Clean)*, from https://tanzil.net/download
- `data/en.sahih.txt`: Saheeh International translation, from https://tanzil.net/trans/en.sahih

Then:

```bash
python search.py no compulsion in religion   # top 5 matching verses
python eval_v0.py                             # run the test set
```

## Project structure

```
load_data.py      Loads the Tanzil files into one table (sura, aya, arabic, english, ref)
search.py         Fuzzy search: quote -> top 5 verses with scores
eval_v0.py        Runs the test cases and reports top-1 / top-5 accuracy
eval/cases.csv    Test cases: exact, altered and fabricated quotes
LOG.md            Weekly build log: decisions, results, lessons
```

## Lessons so far

- **Choosing the scorer matters most.** `token_sort_ratio` scored the correct verse (2:256) at 17.7, while `token_set_ratio` scored it at 100. The two names differ by one word.
- **Normalise text before matching.** Lowercasing and removing punctuation stopped "Religion" and "religion." from counting as different words.
- **Never edit the test CSV in Excel.** It silently turned references like `2:256` into times of day.
- **People quote from memory.** Quotes I thought were exact turned out to be paraphrases, which is the problem this tool exists to solve.



## Data and credits

- Quran text: [Tanzil Project](https://tanzil.net), used unmodified.
- English translation: Saheeh International, via Tanzil, for non-commercial use.
- Fuzzy matching: [RapidFuzz](https://github.com/rapidfuzz/RapidFuzz).

## Licence

Code: MIT. Quran text and translation: subject to Tanzil's terms (non-commercial use, attribution required).
