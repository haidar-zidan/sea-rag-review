# Supplementary materials: RAG for education, health, and religion in Southeast Asian languages

Data and code for the systematic review *Retrieval-Augmented Generation for Education, Health, and Religion in Southeast Asian Languages: A Systematic Review of Systems and Script-Sensitive Evaluation*.

The repository contains:

1. the search and screening record: all 74 queries and all 1,244 screened records with their decisions (Sections 2.2, 2.3, and 3.1, Table 1),
2. the extraction table and reference list for the 46 included studies (Sections 2.4 and 3.1–3.4, Tables 1–3), and
3. the script-sensitivity analysis: the minimal-pair probe and the corpus diagnostics in eight languages (Section 2.5, Algorithm 1, Tables 5 and 6).

## Contents

```
data/
  queries.csv              the 74 OpenAlex queries (28 system strand, 46 background strand), run on 23 Nov 2026
  screened_records.csv     the 1,244 screened records (1,480 query results + 10 seeds, 246 duplicates removed) and their decisions
  extraction_table.csv     one row per included study (46 rows)
  references.csv           all cited works, with DOI and inclusion flag
  screening_record.md      PRISMA 2020 counts and exclusion reasons (Table 1)
script_sensitivity/
  probe.py                 tokenizers (1)-(3), ROUGE-1 (4), chrF (5), probe items; writes probe_results.json
  margins.py               discrimination margins (6); writes probe_margins.json
  corpus_diag.py           corpus diagnostics (7)-(9); writes corpus_results.json
  fetch_corpus.py          downloads the Wikipedia extracts into corpus/ (not needed to reproduce)
  corpus/                  24 plain-text Wikipedia extracts and meta.json (titles, revision IDs, timestamps)
  probe_results.json       Table 6, scores per candidate
  probe_margins.json       Table 6, margins
  corpus_results.json      Table 5
```

## Reproducing the results

The analysis scripts (`probe.py`, `margins.py`, `corpus_diag.py`) use the Python standard library only; `fetch_corpus.py` additionally calls the `curl` command-line tool. The published numbers were produced with **Python 3.12.3 (Unicode 15.0)**. Other Python versions ship other Unicode versions, which can change character categories and normalisation, so small differences are possible.

```bash
cd script_sensitivity
python3 probe.py        # -> probe_results.json  (Table 6)
python3 margins.py      # -> probe_margins.json  (Table 6, margins)
python3 corpus_diag.py  # -> corpus_results.json (Table 5)
```

Run the scripts from inside `script_sensitivity/`, because `corpus_diag.py` imports `probe.py` and the paths are relative. With Python 3.12.3, the three JSON files are reproduced byte for byte from the files in `corpus/`.

`fetch_corpus.py` is included to document how the corpus was built (MediaWiki API, 24 November 2026). Running it again downloads the *current* revisions, which will differ from the ones used in the paper. The exact revisions are listed in `corpus/meta.json` and can be retrieved with `https://<lang>.wikipedia.org/w/index.php?oldid=<revid>`.

## Data dictionary

### `data/extraction_table.csv`

| Column | Meaning |
|---|---|
| `ref_no` | Reference number in the paper |
| `key` | Short key used during extraction |
| `doi` | DOI of the study |
| `language` | ID (Indonesian), VI (Vietnamese), TH (Thai) |
| `domain` | Edu, Health, Rel |
| `task` | Application or task served |
| `retrieval_orchestration` | Retrieval, embedding, fusion, reranking, and orchestration as reported |
| `generator` | Generator model(s); NR = not reported |
| `generator_type` | open, commercial, regional, local, or NR |
| `evaluation` | Metrics, test-set size, and human evaluation as reported |
| `key_result` | Main result as reported; entries without figures are the authors' own claims |
| `metric_families` | Semicolon-separated families: IR, LEX, EMB, JUDGE, HUM, ACC, FUN (Section 2.4) |
| `extraction_level` | `full text` or `abstract/metadata` |
| `deployment` | Deployment channel or stage |

### `data/queries.csv`

| Column | Meaning |
|---|---|
| `query_no` | 1–74 |
| `strand` | `system` (studies of RAG systems) or `background` (tokenization, embeddings, evaluation, regional LLMs) |
| `result_file` | Name of the original result file (`sys_*`, `s2_*`, `ling_*`, `j_*`) |
| `search` | OpenAlex `search` string |
| `filter` | OpenAlex `filter`; 22 background queries add `type:article` |
| `per_page` | Records requested (20) |
| `records` | Records returned |

Queries were sent to `https://api.openalex.org/works` on 23 November 2026.

### `data/screened_records.csv`

| Column | Meaning |
|---|---|
| `record_no` | Running number after de-duplication |
| `source` | `database`, `seed only`, or `database + seed` |
| `seed_no` | Seed number (1–10), see `screening_record.md` |
| `strand` | Strand(s) whose queries returned the record |
| `query_files` | Result file(s) that returned the record; see `queries.csv` |
| `doi`, `url` | DOI, or URL when no registered DOI exists |
| `title`, `year`, `type`, `venue` | Metadata as returned by OpenAlex (or Crossref for seeds) |
| `decision` | `included`, `excluded at eligibility: <reason>`, or `excluded at title/abstract screening` |
| `ref_no` | Reference number in the paper, for included studies |

Records were de-duplicated on DOI, otherwise on normalised title. Counts: 1,180 excluded at title/abstract screening, 18 excluded at eligibility, 46 included.

### `data/references.csv`

`ref_no`, `key`, `doi`, `type` (Crossref type), `year`, `venue`, `title`, and `included_primary_study` (`yes` for the 46 included studies).

## Notes and limitations

- The probe uses one constructed item per language (Indonesian, Vietnamese, Thai). It shows mechanisms, not metric–human correlations.
- The Burmese *Diabetes* extract is empty (`corpus/my_Diabetes.txt`), and the Lao and Khmer corpora are small (1,556 and 6,868 word characters).
- The word-type filter in `corpus_diag.py` contains literal Unicode range characters (combining diacritics U+0300–U+036F, Thai and Lao U+0E00–U+0EFF, Myanmar U+1000–U+109F, Khmer U+1780–U+17FF). Open the file as UTF-8.

## Licences

- **Wikipedia text** in `script_sensitivity/corpus/` is © Wikipedia contributors and available under [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Article titles and revision IDs are in `corpus/meta.json`.
- **Code and data tables:** licence to be added by the authors.

## Citation

Please cite the paper once published. Citation details will be added here.
