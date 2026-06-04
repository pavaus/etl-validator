import csv
import json
from pathlib import Path
from typing import Any

from rich.console import Console
from rich.table import Table


def print_console_summary(report: dict[str, Any]) -> None:
    """Print a readable validation summary to the console."""
    console = Console()

    table = Table(title="ETL Validation Summary")
    table.add_column("Metric", style="cyan")
    table.add_column("Value", style="white")

    for key, value in report.items():
        table.add_row(_humanise_key(key), _format_value(value))

    console.print(table)


def export_json_report(report: dict[str, Any], output_path: str | Path) -> Path:
    """Export the validation report as JSON."""
    path = Path(output_path)
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(json.dumps(report, indent=2, default=str) + "\n", encoding="utf-8")
    return path


def export_csv_summary(report: dict[str, Any], output_path: str | Path) -> Path:
    """Export the validation report as a two-column CSV summary."""
    path = Path(output_path)
    path.parent.mkdir(parents=True, exist_ok=True)

    with path.open("w", newline="", encoding="utf-8") as csv_file:
        writer = csv.writer(csv_file)
        writer.writerow(["metric", "value"])
        for key, value in report.items():
            writer.writerow([key, _format_value(value)])

    return path


def _format_value(value: Any) -> str:
    if isinstance(value, dict | list):
        return json.dumps(value, default=str)
    return str(value)


def _humanise_key(key: str) -> str:
    return key.replace("_", " ").title()

