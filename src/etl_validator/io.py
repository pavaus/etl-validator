from pathlib import Path

import pandas as pd

SUPPORTED_EXTENSIONS = {".csv", ".parquet"}


def load_dataset(path: str | Path) -> pd.DataFrame:
    """Load a CSV or Parquet dataset."""
    dataset_path = Path(path)

    if not dataset_path.exists():
        raise FileNotFoundError(f"Dataset file not found: {dataset_path}")

    if not dataset_path.is_file():
        raise ValueError(f"Dataset path is not a file: {dataset_path}")

    suffix = dataset_path.suffix.lower()
    if suffix == ".csv":
        return pd.read_csv(dataset_path)
    if suffix == ".parquet":
        return pd.read_parquet(dataset_path)

    supported = ", ".join(sorted(SUPPORTED_EXTENSIONS))
    raise ValueError(
        f"Unsupported file type '{suffix or '<none>'}' for {dataset_path}. "
        f"Supported file types: {supported}"
    )

