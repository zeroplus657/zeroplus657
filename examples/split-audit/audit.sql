CREATE TABLE manifest (
    split TEXT NOT NULL CHECK (split IN ('train', 'validation', 'test')),
    source_id INTEGER NOT NULL,
    variant TEXT NOT NULL
);

-- Within a source, each extra copy of a variant repeats the same row.
CREATE VIEW by_source AS
SELECT source_id,
       COUNT(*) - COUNT(DISTINCT variant) AS duplicates,
       COUNT(DISTINCT split) AS split_count,
       SUM(split = 'train') AS train_rows,
       SUM(split = 'validation') AS validation_rows,
       SUM(split = 'test') AS test_rows
FROM manifest
GROUP BY source_id;

-- A source can span all three splits and still count only once.
CREATE VIEW totals AS
SELECT COALESCE(SUM(duplicates), 0) AS exact_duplicate_rows,
       COUNT(CASE WHEN split_count > 1 THEN 1 END) AS sources_spanning_splits,
       COALESCE(SUM(CASE WHEN train_rows > 0 THEN validation_rows END), 0)
           AS validation_rows_with_training_source,
       COALESCE(SUM(CASE WHEN train_rows > 0 THEN test_rows END), 0)
           AS test_rows_with_training_source
FROM by_source;

CREATE VIEW first_overlap AS
SELECT source_id, split, variant
FROM manifest
WHERE source_id = (SELECT MIN(source_id) FROM by_source WHERE split_count > 1)
ORDER BY CASE split WHEN 'train' THEN 1 WHEN 'validation' THEN 2 ELSE 3 END, variant;
