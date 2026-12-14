<a href="https://vedicscriptures.github.io/docs/yajurveda/"><img align="right" width="250" src="https://vedicscriptures.github.io/assets/images/covers/yajurveda.webp" alt="Offering ladles beside a brick altar"></a>

# Yajurveda API

The [Yajurveda API](https://vedicscriptures.github.io/yajurveda/) opens with the **Madhyandina recension of the Vajasaneyi Samhita**, part of the Shukla (White) Yajurveda. The dataset contains the Sanskrit text of all 40 adhyayas and 1,975 mantras. Addresses include the recension so other Yajurveda traditions can retain their own structure.

[Reader & API reference](https://vedicscriptures.github.io/docs/yajurveda/) · [JSON index](https://vedicscriptures.github.io/yajurveda/) · [Playground](https://vedicscriptures.github.io/?resource=yajurveda/madhyandina/1/1#playground) · [Kaggle download](https://www.kaggle.com/datasets/ptprashanttripathi/yajurveda-api-database)

**Read the first Madhyandina mantra**

```sh
curl -fsSL https://vedicscriptures.github.io/yajurveda/madhyandina/1/1/
```

| GET endpoint                                                                                | Contents                              |
| ------------------------------------------------------------------------------------------- | ------------------------------------- |
| [/yajurveda/](https://vedicscriptures.github.io/yajurveda/)                                 | Available editions                    |
| [/yajurveda/madhyandina/](https://vedicscriptures.github.io/yajurveda/madhyandina/)         | Edition and chapter counts            |
| [/yajurveda/madhyandina/1/](https://vedicscriptures.github.io/yajurveda/madhyandina/1/)     | The first adhyaya with all 31 mantras |
| [/yajurveda/madhyandina/1/1/](https://vedicscriptures.github.io/yajurveda/madhyandina/1/1/) | One Sanskrit mantra                   |

## Dataset layout

`data/madhyandina/<adhyaya>/index.json` contains one adhyaya’s metadata. Each mantra is stored in its own `<mantra>/index.json` under that adhyaya.

The `reference` identifies Yajurveda, the Madhyandina recension and the adhyaya and mantra numbers applicable to the record.

## Source and license

_Vājasaneyi Saṃhitā_, Mādhyaṃdina recension. [Dataset license](LICENSE) · [Transcription notice](NOTICE.md)

The import selects the Saṃhitā passages from the edition presented with Uvaṭa’s and Mahīdhara’s commentaries. It retains the wording, Vedic accent marks where present, and printed verse endings. It removes commentary, editorial footnotes and margin whitespace.

Some readings are unusual in the transcription. The source uses the Latin character `j` in 4.6 and 4.13, gives a second reading of 16.37, prints 20.15 without accents and identifies 24.25 by its heading. The JSON explains each case in a `source_note`. The first accented reading is used for 16.37. Chapter 40 follows this edition’s 17-mantra numbering.

## Reproduce the data

Maintainers can refresh this dataset using a sibling checkout of the private `scaraper` repository. From this dataset checkout, run `python3 ../scaraper/scripts/import_yajurveda.py`. Optionally pass `--cache /path/to/cache` to reuse the pinned revisions on subsequent imports. The chapter JSON in [editions/madhyandina/chapters](editions/madhyandina/chapters) is what the website reads at build time.

## Regenerating IAST

The `iast` field gives the Roman reading of each numbered Sanskrit passage. After importing Sanskrit, run `python scripts/update_iast.py ../yajurveda` from a sibling website checkout with `indic-transliteration==2.3.110` installed. Add `--check` to verify every field against its source. [Generator and conventions](https://github.com/vedicscriptures/vedicscriptures.github.io#languages-and-translation-editions)
