from pathlib import Path

import pandas as pd
import pytest

from etl_validator.io import load_dataset


def test_load_dataset_reads_csv(tmp_path: Path) -> None:
    csv_path = tmp_path / "data.csv"
    csv_path.write_text("id,name\n1,Ada\n", encoding="utf-8")

    dataframe = load_dataset(csv_path)

    assert dataframe.to_dict(orient="records") == [{"id": 1, "name": "Ada"}]


def test_load_dataset_reads_parquet(tmp_path: Path) -> None:
    parquet_path = tmp_path / "data.parquet"
    expected = pd.DataFrame({"id": [1], "name": ["Ada"]})
    expected.to_parquet(parquet_path)

    dataframe = load_dataset(parquet_path)

    pd.testing.assert_frame_equal(dataframe, expected)


def test_load_dataset_reports_missing_file() -> None:
    with pytest.raises(FileNotFoundError, match="Dataset file not found"):
        load_dataset("missing.csv")


def test_load_dataset_reports_unsupported_file_type(tmp_path: Path) -> None:
    text_path = tmp_path / "data.txt"
    text_path.write_text("id,name\n1,Ada\n", encoding="utf-8")

    with pytest.raises(ValueError, match="Unsupported file type"):
        load_dataset(text_path)

