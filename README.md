# etl-validator

A lightweight Python CLI tool that compares a source dataset with a target dataset and produces a practical ETL validation report.

## Why I Built This

ETL pipelines need simple checks that catch common data movement problems before they become reporting issues. I built `etl-validator` as a small, testable command line tool for source-to-target reconciliation, schema drift detection, and basic data quality checks.

This project is positioned as a portfolio project for practical data engineering validation work. It demonstrates source-to-target reconciliation, schema drift detection, data quality checks, testable Python code, CLI design, and a clean GitHub project structure.

## Features

- Compare source and target datasets.
- Read CSV and Parquet files.
- Report source and target row counts.
- Report row count differences.
- Report source and target column counts.
- Detect missing columns in the target dataset.
- Detect extra columns in the target dataset.
- Count duplicate rows in each dataset.
- Count null values by column in each dataset.
- Optionally compare key values between datasets.
- Print a console summary.
- Export reports as JSON or CSV.

## Tech Stack

- Python 3.11+
- pandas
- pyarrow
- typer
- rich
- pytest
- ruff

## Getting Started

```bash
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
```

## CLI Usage Examples

Run the module directly during development:

```bash
PYTHONPATH=src python -m etl_validator.cli compare \
  --source sample_data/source_sales.csv \
  --target sample_data/target_sales.csv \
  --key order_id \
  --out reports/validation_report.json
```

After installing the package in an environment that exposes console scripts:

```bash
etl-validator compare \
  --source sample_data/source_sales.csv \
  --target sample_data/target_sales.csv \
  --key order_id \
  --out reports/validation_report.json
```

Export a CSV summary:

```bash
PYTHONPATH=src python -m etl_validator.cli compare \
  --source sample_data/source_sales.csv \
  --target sample_data/target_sales.csv \
  --out reports/validation_report.csv
```

## Sample Output

```text
ETL Validation Summary
Source Row Count              5
Target Row Count              5
Row Count Difference          0
Source Column Count           4
Target Column Count           4
Missing Columns In Target     ["region"]
Extra Columns In Target       ["status"]
Duplicate Row Count Source    1
Duplicate Row Count Target    1
Keys Missing In Target        [1004]
Keys Missing In Source        [1005]
```

## Project Structure

```text
etl-validator/
  README.md
  requirements.txt
  pyproject.toml
  .gitignore
  src/
    etl_validator/
      __init__.py
      cli.py
      io.py
      validator.py
      report.py
  tests/
    test_validator.py
    test_io.py
  sample_data/
    source_sales.csv
    target_sales.csv
  reports/
    .gitkeep
```

## Tests

Run the test suite:

```bash
pytest
```

Run linting:

```bash
ruff check .
```

The tests cover row counts, column comparison, duplicate rows, null counts, supported file loading, missing files, unsupported file types, and key mismatch logic.

## Roadmap

- Add configurable tolerance checks for numeric columns.
- Add column-level data type comparison.
- Add richer CSV report formats.
- Add optional HTML report output.
- Add package publishing metadata.

## What This Project Demonstrates

This project demonstrates practical data engineering validation skills, including source-to-target reconciliation, schema drift detection, data quality checks, testable Python code, CLI design, and clean GitHub project structure.

## Author

pavaus (GitHub: @pavaus)

