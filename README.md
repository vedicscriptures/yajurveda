# Yajurveda

The [Yajurveda API](https://vedicscriptures.github.io/yajurveda/) opens with the **Madhyandina recension of the Vajasaneyi Samhita**, part of the Shukla (White) Yajurveda. The dataset contains the Sanskrit text of all 40 adhyayas and 1,975 mantras. Addresses include the recension so other Yajurveda traditions can retain their own structure.

| GET endpoint | Contents |
| --- | --- |
| [/yajurveda/](https://vedicscriptures.github.io/yajurveda/) | Available editions |
| [/yajurveda/madhyandina/](https://vedicscriptures.github.io/yajurveda/madhyandina/) | Edition, chapter counts and source revisions |
| [/yajurveda/madhyandina/1/](https://vedicscriptures.github.io/yajurveda/madhyandina/1/) | The first adhyaya with all 31 mantras |
| [/yajurveda/madhyandina/1/1/](https://vedicscriptures.github.io/yajurveda/madhyandina/1/1/) | One mantra with its source and license |

## Source and license

The Devanagari transcription is by the [Sanskrit Wikisource contributors](https://sa.wikisource.org/wiki/शुक्लयजुर्वेदः) and is redistributed under [Creative Commons Attribution-ShareAlike 4.0 International](https://creativecommons.org/licenses/by-sa/4.0/). Each chapter names its contributors, gives a permanent revision link and describes the changes. The API includes this attribution with each mantra.

The import selects the Saṃhitā passages from the edition presented with Uvaṭa’s and Mahīdhara’s commentaries. It retains the wording, Vedic accent marks where present, and printed verse endings. It removes commentary, editorial footnotes and margin whitespace. The [source manifest](scripts/madhyandina_sources.json) gives the page, revision ID and one-based inclusive line range of every mantra in reading order.

Some readings are unusual in the transcription. The source uses the Latin character `j` in 4.6 and 4.13, gives a second reading of 16.37, prints 20.15 without accents and identifies 24.25 by its heading. The JSON explains each case in a `source_note`. The first accented reading is used for 16.37. Chapter 40 follows this edition’s 17-mantra numbering.

## Reproduce the data

Run `python3 scripts/import_yajurveda.py` with Python 3.9 or later and an internet connection. Optionally pass `--cache /path/to/cache` to reuse the pinned revisions on subsequent imports. The chapter JSON in [editions/madhyandina/chapters](editions/madhyandina/chapters) is what the website reads at build time.
