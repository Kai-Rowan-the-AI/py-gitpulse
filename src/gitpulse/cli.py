"""CLI entry point for GitPulse."""

import click
from pathlib import Path

@click.command()
@click.argument("path", default=".", type=click.Path(exists=True))
@click.option("--format", "output_format", default="table", 
              type=click.Choice(["table", "json", "markdown"]),
              help="Output format")
@click.option("--timeline", is_flag=True, help="Show timeline view")
@click.version_option(version=__version__)
def main(path: str, output_format: str, timeline: bool) -> None:
    """Analyze Git repository activity."""
    click.echo(f"Analyzing {path}...")
    # TODO: Implement analysis
    click.echo("Analysis complete!")

if __name__ == "__main__":
    main()
