from pathlib import Path
from typing import Annotated

import typer
from rich.console import Console

from etl_validator.io import load_dataset
from etl_validator.report import export_csv_summary, export_json_report, print_console_summary
from etl_validator.validator import validate_datasets

app = typer.Typer(help="Validate source and target ETL datasets.")
console = Console(stderr=True)


@app.callback()
def main() -> None:
    """Validate source and target ETL datasets."""


@app.command()
def compare(
    source: Annotated[Path, typer.Option("--source", help="Path to the source dataset.")],
    target: Annotated[Path, typer.Option("--target", help="Path to the target dataset.")],
    key: Annotated[
        str | None,
        typer.Option("--key", help="Optional key column to compare between datasets."),
    ] = None,
    out: Annotated[
        Path | None,
        typer.Option("--out", help="Optional JSON or CSV report output path."),
    ] = None,
) -> None:
    """Compare source and target datasets and produce a validation report."""
    try:
        source_dataframe = load_dataset(source)
        target_dataframe = load_dataset(target)
        report = validate_datasets(source_dataframe, target_dataframe, key=key)
    except (FileNotFoundError, ValueError) as exc:
        console.print(f"[red]Error:[/red] {exc}")
        raise typer.Exit(code=1) from exc

    print_console_summary(report)

    if out is not None:
        suffix = out.suffix.lower()
        if suffix == ".json":
            export_json_report(report, out)
        elif suffix == ".csv":
            export_csv_summary(report, out)
        else:
            console.print("[red]Error:[/red] Output path must end with .json or .csv")
            raise typer.Exit(code=1)
        console.print(f"Report written to {out}")


if __name__ == "__main__":
    app()
