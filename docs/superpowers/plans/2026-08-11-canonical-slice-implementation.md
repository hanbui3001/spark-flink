# Spark/Flink Data Engineering Canonical Slice Implementation Plan

> **For agentic workers:** REQUIRED SUB-SKILL: Use superpowers:subagent-driven-development (recommended) or superpowers:executing-plans to implement this plan task-by-task. Steps use checkbox (`- [ ]`) syntax for tracking.

**Goal:** Build a runnable local-first canonical slice for the PySpark/PyFlink Data Engineering documentation project.

**Architecture:** A pure-Python `data_lab` package generates neutral offline and streaming records and computes verification metrics without requiring an engine. PySpark and PyFlink examples consume the same JSONL datasets through isolated optional adapters. Markdown learning paths explain shared concepts, engine-specific mappings, and terminology.

**Tech Stack:** Python 3.11+, standard-library `unittest`, optional PySpark 4.x, optional Apache Flink 2.x, Markdown.

## Global Constraints

- Learner-facing code uses Python and SQL only.
- No Java, Scala, backend, web, e-commerce, Docker, Kubernetes, commit, or push work.
- Shared data uses neutral fields such as `event_id`, `entity_id`, `event_time`, `category`, and `value`.
- Every chapter proactively explains English technical terms in Vietnamese.
- Canonical execution uses Python modules/scripts; notebooks are optional and not source of truth.
- Validation is limited to focused unit tests and import/syntax smoke checks.

---

### Task 1: Project Skeleton and Configuration

**Files:**
- Create: `README.md`
- Create: `pyproject.toml`
- Create: `.gitignore`
- Create: `src/data_lab/__init__.py`
- Create: `src/data_lab/config.py`
- Create: `tests/__init__.py`
- Test: `tests/test_config.py`

**Interfaces:**
- Produces: `GeneratorConfig` dataclass used by dataset generation tasks.

- [ ] **Step 1: Write the failing configuration test**

```python
import unittest

from data_lab.config import GeneratorConfig


class GeneratorConfigTests(unittest.TestCase):
    def test_default_config_is_deterministic(self):
        config = GeneratorConfig()
        self.assertEqual(config.seed, 42)
        self.assertEqual(config.record_count, 100)
        self.assertLessEqual(0.0, config.duplicate_rate)
        self.assertLessEqual(config.duplicate_rate, 1.0)
```

- [ ] **Step 2: Run the test and confirm the module is missing**

Run: `python -m unittest tests.test_config -v`

- [ ] **Step 3: Implement the dataclass and package metadata**

```python
@dataclass(frozen=True)
class GeneratorConfig:
    seed: int = 42
    record_count: int = 100
    key_cardinality: int = 20
    skew_factor: float = 0.0
    duplicate_rate: float = 0.0
    late_event_rate: float = 0.0
    burst_multiplier: int = 1
```

- [ ] **Step 4: Run the focused test**

Run: `python -m unittest tests.test_config -v`

---

### Task 2: Neutral Offline and Streaming Data Generator

**Files:**
- Create: `src/data_lab/models.py`
- Create: `src/data_lab/generator.py`
- Create: `src/data_lab/cli.py`
- Test: `tests/test_generator.py`

**Interfaces:**
- Consumes: `GeneratorConfig`.
- Produces: `EventRecord`, `generate_offline_records`, `generate_stream_records`, and JSONL CLI output.

- [ ] **Step 1: Write failing deterministic-generation tests**

```python
class GeneratorTests(unittest.TestCase):
    def test_generator_is_repeatable(self):
        config = GeneratorConfig(seed=7, record_count=10)
        self.assertEqual(generate_offline_records(config), generate_offline_records(config))

    def test_duplicate_rate_adds_duplicate_event_ids(self):
        config = GeneratorConfig(seed=7, record_count=20, duplicate_rate=0.25)
        records = generate_offline_records(config)
        ids = [record.event_id for record in records]
        self.assertGreater(len(ids), len(set(ids)))
```

- [ ] **Step 2: Run the tests and confirm failure**

Run: `python -m unittest tests.test_generator -v`

- [ ] **Step 3: Implement neutral records and generators**

```python
@dataclass(frozen=True)
class EventRecord:
    event_id: str
    entity_id: str
    event_time: str
    ingestion_time: str
    category: str
    value: float
    sequence_number: int
    schema_version: int
```

Generate stable records first, then append configured duplicates. Streaming generation adjusts ingestion time for late records and emits burst segments without real-time sleeping.

- [ ] **Step 4: Add CLI commands**

```text
python -m data_lab.cli offline --output datasets/generated/offline.jsonl
python -m data_lab.cli streaming --output datasets/generated/streaming.jsonl
```

- [ ] **Step 5: Run generator tests**

Run: `python -m unittest tests.test_generator -v`

---

### Task 3: Data Quality and Distribution Metrics

**Files:**
- Create: `src/data_lab/metrics.py`
- Create: `src/data_lab/dedup.py`
- Test: `tests/test_metrics.py`
- Test: `tests/test_dedup.py`

**Interfaces:**
- Consumes: sequences of `EventRecord`.
- Produces: `duplicate_report`, `deduplicate_by_event_id`, `key_distribution`, and `cardinality_report`.

- [ ] **Step 1: Write failing duplicate-report tests**

```python
class DuplicateReportTests(unittest.TestCase):
    def test_duplicate_report_tracks_before_and_after_counts(self):
        report = duplicate_report(records_with_one_duplicate)
        self.assertEqual(report.input_record_count, 3)
        self.assertEqual(report.exact_duplicate_count, 1)
        self.assertEqual(report.output_record_count, 2)
```

- [ ] **Step 2: Write failing distribution tests**

```python
class DistributionTests(unittest.TestCase):
    def test_key_distribution_identifies_hot_key(self):
        report = key_distribution(records, key=lambda row: row.entity_id)
        self.assertEqual(report.hot_key, "entity-hot")
        self.assertGreater(report.max_count, report.min_count)
```

- [ ] **Step 3: Run focused tests and confirm failure**

Run: `python -m unittest tests.test_metrics tests.test_dedup -v`

- [ ] **Step 4: Implement minimal metrics and deduplication**

Use `Counter`, immutable report dataclasses, stable first-record retention, and no engine dependency.

- [ ] **Step 5: Run focused tests**

Run: `python -m unittest tests.test_metrics tests.test_dedup -v`

---

### Task 4: PySpark and PyFlink Local Examples

**Files:**
- Create: `examples/pyspark/offline_profile.py`
- Create: `examples/pyspark/streaming_window.py`
- Create: `examples/pyflink/offline_profile.py`
- Create: `examples/pyflink/streaming_window.py`
- Create: `sql/shared/offline_profile.sql`
- Create: `sql/shared/event_time_window.sql`
- Test: `tests/test_example_imports.py`

**Interfaces:**
- Consumes: generated JSONL files and shared schemas.
- Produces: engine-specific profile tables and event-time window aggregates.

- [ ] **Step 1: Write import smoke tests**

```python
def test_examples_do_not_import_engines_at_module_import_time():
    import examples.pyspark.offline_profile
    import examples.pyflink.offline_profile
```

- [ ] **Step 2: Run smoke tests and confirm missing modules**

Run: `python -m unittest tests.test_example_imports -v`

- [ ] **Step 3: Implement examples with lazy engine imports**

Each module exposes `main(input_path: str) -> None`. Import `pyspark` or `pyflink` inside `main`, print a clear optional-dependency message when unavailable, define explicit schema, and compute count, distinct entity count, duplicate count, and key frequency.

- [ ] **Step 4: Add shared SQL examples**

The SQL files use neutral columns and include comments explaining `GROUP BY`, event-time window boundaries, and deduplication keys.

- [ ] **Step 5: Run import smoke tests**

Run: `python -m unittest tests.test_example_imports -v`

---

### Task 5: Canonical Documentation Slice

**Files:**
- Create: `learning-path/00-data-engineering-foundations/README.md`
- Create: `learning-path/00-data-engineering-foundations/01-distributed-data-processing.md`
- Create: `learning-path/00-data-engineering-foundations/02-partition-parallelism-cardinality-skew.md`
- Create: `learning-path/00-data-engineering-foundations/03-batch-streaming-time-watermark.md`
- Create: `learning-path/01-pyspark/README.md`
- Create: `learning-path/01-pyspark/01-pyspark-mental-model.md`
- Create: `learning-path/02-pyflink/README.md`
- Create: `learning-path/02-pyflink/01-pyflink-mental-model.md`
- Create: `learning-path/03-spark-vs-flink/README.md`
- Create: `reference/glossary.md`
- Create: `reference/terminology-registry.md`

**Interfaces:**
- Consumes: neutral generator and engine examples.
- Produces: the first reader-testable learning path.

- [ ] **Step 1: Write root and Part navigation**

Root README explains audience, exclusions, learning order, local commands, and links to each track.

- [ ] **Step 2: Write three shared-foundation chapters**

Each chapter contains a terminology table, problem, intuition, precise model, neutral example, observable evidence, misconceptions, self-check, summary, and navigation.

- [ ] **Step 3: Write engine mental-model chapters**

PySpark covers SparkSession, driver/executor boundary, lazy evaluation, job/stage/task, DataFrame, and SQL. PyFlink covers TableEnvironment, bounded/unbounded data, operator/task/subtask, dynamic table, Table API, and SQL.

- [ ] **Step 4: Seed glossary and terminology registry**

Include at least: batch, bounded data, cardinality, checkpoint, DataFrame, dynamic table, event time, hot key, ingestion time, job, late event, operator, parallelism, partition, processing time, schema, shuffle, skew, state, streaming, subtask, Table API, task, watermark, and window.

- [ ] **Step 5: Run a lightweight Markdown inventory check**

Run a PowerShell command that confirms the required files exist and contain `## Thuật ngữ cần biết` where applicable.

---

### Task 6: Minimal End-to-End Smoke Check

**Files:**
- Modify: `README.md`

**Interfaces:**
- Consumes: all earlier tasks.
- Produces: documented local commands and verified generated artifacts.

- [ ] **Step 1: Run all standard-library tests**

Run: `python -m unittest discover -s tests -v`

- [ ] **Step 2: Generate offline and streaming samples**

Run:

```text
python -m data_lab.cli offline --output datasets/generated/offline.jsonl
python -m data_lab.cli streaming --output datasets/generated/streaming.jsonl
```

- [ ] **Step 3: Run import smoke checks**

Run: `python -m compileall src examples tests`

- [ ] **Step 4: Document actual local commands and optional engine installation**

Document the Python path/virtual-environment expectation and keep engine installation optional. Do not claim PySpark/PyFlink runtime verification unless those dependencies are installed and the jobs are run.
