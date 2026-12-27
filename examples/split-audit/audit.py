"""Compare row-level and source-level splits of the same synthetic manifest."""

import sqlite3
from contextlib import closing
from pathlib import Path
from random import Random


SPLITS = ("train", "validation", "test")
VARIANTS = ("table", "record", "summary")
SEED = 57


def make_splits():
    """Shuffle rows or whole sources, using the same seed for each strategy."""
    sources = list(range(200))
    rows = [(key, variant) for key in sources for variant in VARIANTS]
    shuffled = rows.copy()
    Random(SEED).shuffle(shuffled)
    by_row = (shuffled[:480], shuffled[480:540], shuffled[540:])

    Random(SEED).shuffle(sources)
    by_source = tuple(
        [(key, variant) for key in group for variant in VARIANTS]
        for group in (sources[:160], sources[160:180], sources[180:])
    )

    for parts in (by_row, by_source):
        sizes = [len(part) for part in parts]
        combined = sorted(row for part in parts for row in part)
        if sizes != [480, 60, 60] or combined != sorted(rows):
            raise ValueError("Split changed the manifest or partition sizes")
    return {"Random rows": by_row, "Grouped sources": by_source}


def audit(parts):
    """Return the four counts and all rows of the first overlapping source."""
    if len(parts) != len(SPLITS):
        raise ValueError("Expected train, validation and test partitions")
    sql = Path(__file__).with_suffix(".sql").read_text(encoding="utf-8")
    with closing(sqlite3.connect(":memory:")) as db:
        db.executescript(sql)
        for name, part in zip(SPLITS, parts):
            db.executemany(
                "INSERT INTO manifest (split, source_id, variant) VALUES (?, ?, ?)",
                ((name, key, variant) for key, variant in part),
            )
        counts = db.execute("SELECT * FROM totals").fetchone()
        example = db.execute("SELECT * FROM first_overlap").fetchall()
    return counts, example


if __name__ == "__main__":
    for strategy, parts in make_splits().items():
        (duplicates, shared, valid, test), example = audit(parts)
        print(f"{strategy} (seed {SEED})")
        print(f"  Exact duplicate rows: {duplicates}")
        print(f"  Sources spanning splits: {shared}/200")
        print(f"  Validation rows with a training source: {valid}/60")
        print(f"  Test rows with a training source: {test}/60")
        for key, split, variant in example:
            print(f"  Source {key} | {split:<10} | {variant}")
