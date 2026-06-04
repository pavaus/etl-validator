import pandas as pd
import pytest

from etl_validator.validator import (
    compare_keys,
    duplicate_row_count,
    null_counts_by_column,
    validate_datasets,
)


def test_validate_datasets_reports_row_and_column_counts() -> None:
    source = pd.DataFrame({"id": [1, 2], "name": ["Ada", "Ben"]})
    target = pd.DataFrame({"id": [1, 2, 3], "name": ["Ada", "Ben", "Cleo"]})

    report = validate_datasets(source, target)

    assert report["source_row_count"] == 2
    assert report["target_row_count"] == 3
    assert report["row_count_difference"] == 1
    assert report["source_column_count"] == 2
    assert report["target_column_count"] == 2


def test_validate_datasets_reports_column_differences() -> None:
    source = pd.DataFrame({"id": [1], "region": ["QLD"]})
    target = pd.DataFrame({"id": [1], "status": ["loaded"]})

    report = validate_datasets(source, target)

    assert report["missing_columns_in_target"] == ["region"]
    assert report["extra_columns_in_target"] == ["status"]


def test_duplicate_row_count() -> None:
    dataframe = pd.DataFrame({"id": [1, 1, 2], "value": ["a", "a", "b"]})

    assert duplicate_row_count(dataframe) == 1


def test_null_counts_by_column() -> None:
    dataframe = pd.DataFrame({"id": [1, 2, None], "value": ["a", None, None]})

    assert null_counts_by_column(dataframe) == {"id": 1, "value": 2}


def test_compare_keys_reports_mismatches() -> None:
    source = pd.DataFrame({"order_id": [1001, 1002, 1003]})
    target = pd.DataFrame({"order_id": [1002, 1003, 1004]})

    report = compare_keys(source, target, "order_id")

    assert report["keys_missing_in_target"] == [1001]
    assert report["keys_missing_in_source"] == [1004]


def test_compare_keys_requires_key_in_both_datasets() -> None:
    source = pd.DataFrame({"order_id": [1001]})
    target = pd.DataFrame({"id": [1001]})

    with pytest.raises(ValueError, match="Key column 'order_id' is missing from: target"):
        compare_keys(source, target, "order_id")

