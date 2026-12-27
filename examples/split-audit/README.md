# Auditing data leakage across splits

All 600 synthetic rows are unique. After a random row split, **57 of 60 test
rows** come from sources also present in training. Keeping each source together
reduces this count to **0 of 60** with the same split sizes.

| Check | Random rows | Grouped sources |
| --- | ---: | ---: |
| Exact duplicate rows | 0 | 0 |
| Sources in multiple splits | 93 / 200 | 0 / 200 |
| Validation rows from training sources | 57 / 60 | 0 / 60 |
| Test rows from training sources | 57 / 60 | 0 / 60 |

## Reproduce the comparison

Save [audit.py](audit.py) and [audit.sql](audit.sql) in the same directory.
Add [test_audit.py](test_audit.py) to run the tests. Run these commands there
with Python 3.9+ and its standard library. SQLite runs in memory.

```sh
python3 audit.py
python3 -m unittest -v
```

[Python](audit.py) creates three variants per source and shuffles either rows or
source IDs with seed 57. Both strategies assign 480 rows to training, 60 to
validation and 60 to testing. The script checks that both preserve every row.

## Trace one source

The first overlapping source in the random split has three distinct rows.

| Source ID | Variant | Split |
| ---: | --- | --- |
| 0 | record | train |
| 0 | summary | validation |
| 0 | table | test |

[SQLite](audit.sql) counts each extra copy of a `(source_id, variant)` pair
as a duplicate. Source 0 contributes no duplicates, one shared source and one
row in each holdout with a training source. A source shared only by validation
and test also counts as shared, but contributes zero to the last two checks.

This check assumes reliable source IDs and an evaluation that requires unseen
sources. It cannot detect related content under different IDs. No model is trained.
