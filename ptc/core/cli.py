from typing import Callable
import click
from pathlib import Path
from core.lib import Library
from ptc.core.lib import starter_template


def fmt(f: Callable) -> str:
    return f"{f.__name__}: {str(f.__doc__).split('\n')[0]}"  # ty: ignore


@click.group()
def cli():
    """python-template-components (ptc)

    Examples:

      ptc --help          Show all available commands

      ptc init <path>     Initialize a folder for template components

      ptc compile <path>  Traverse and register template components
    """
    pass


@cli.command()
@click.argument("path", type=click.Path())
def init(path: Path):
    """Initialize a new folder with example component and template.

    Examples:

        ptc init ./library : a new library folder with components and templates

    """

    # Create the directory structure
    starter_template(path)
    click.echo("Initialized folder at: " + str(path))


@cli.command()
@click.argument("path", type=click.Path(exists=True))
def compile(path):
    """Register all components and templates in a project directory

    Examples:

        ptc compile ./library

    """

    lib = Library.compile(path)

    # print a table
    if lib.components or lib.templates:
        click.echo("Registered items:")
        if lib.components:
            click.echo(f"  Components ({len(lib.components)}):")
            for comp in lib.components.values():
                click.echo(f"    - {fmt(comp)}")
        if lib.templates:
            click.echo(f"  Templates ({len(lib.templates)}):")
            for tmpl in lib.templates.values():
                click.echo(f"    - {fmt(tmpl)}")


if __name__ == "__main__":
    cli()
