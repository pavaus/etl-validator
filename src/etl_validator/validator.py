from typing import Any

import pandas as pd


def null_counts_by_column(dataframe: pd.DataFrame) -> dict[str, int]:
    """Return null counts keyed by column name."""
    return {str(column): int(count) for column, count in dataframe.isna().sum().items()}


def duplicate_row_count(dataframe: pd.DataFrame) -> int:
    """Return the number of duplicate rows in a dataframe."""
    return int(dataframe.duplicated().sum())


def compare_keys(
    source: pd.DataFrame,
    target: pd.DataFrame,
    key: str | None,
) -> dict[str, list[Any]]:
    """Compare key values between source and target datasets."""
    if key is None:
        return {
            "keys_missing_in_target": [],
            "keys_missing_in_source": [],
        }

    missing_key_columns = [
        dataset_name
        for dataset_name, dataframe in (("source", source), ("target", target))
        if key not in dataframe.columns
    ]
    if missing_key_columns:
        locations = ", ".join(missing_key_columns)
        raise ValueError(f"Key column '{key}' is missing from: {locations}")

    source_keys = set(source[key].dropna().tolist())
    target_keys = set(target[key].dropna().tolist())

    return {
        "keys_missing_in_target": sorted(source_keys - target_keys),
        "keys_missing_in_source": sorted(target_keys - source_keys),
    }


def validate_datasets(
    source: pd.DataFrame,
    target: pd.DataFrame,
    key: str | None = None,
) -> dict[str, Any]:
    """Build a validation report comparing source and target datasets."""
    source_columns = set(source.columns)
    target_columns = set(target.columns)
    key_report = compare_keys(source, target, key)

    return {
        "source_row_count": int(len(source)),
        "target_row_count": int(len(target)),
        "row_count_difference": int(len(target) - len(source)),
        "source_column_count": int(len(source.columns)),
        "target_column_count": int(len(target.columns)),
        "missing_columns_in_target": sorted(source_columns - target_columns),
        "extra_columns_in_target": sorted(target_columns - source_columns),
        "duplicate_row_count_source": duplicate_row_count(source),
        "duplicate_row_count_target": duplicate_row_count(target),
        "null_count_by_column_source": null_counts_by_column(source),
        "null_count_by_column_target": null_counts_by_column(target),
        **key_report,
    }

