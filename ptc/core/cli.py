import re
import json as stdjson
from typing import Callable
import click
from pathlib import Path
from core.lib import Library, starter_library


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
    starter_library(path)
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


@cli.group()
def component():
    pass


CLICK_JSON_KVS = re.compile(r"[a-z0-9]+\:[a-z0-9]+")


# TODO: understand passing JSON through Click
# click nukes '"' signs and spaces from CLI fed json
def parse_click_json(v: str) -> dict:
    raw_kvs = [kv.split(":") for kv in CLICK_JSON_KVS.findall(v)]
    raw_json = {kv[0]: kv[1] for kv in raw_kvs}

    return raw_json


@component.command("render")
@click.argument("path", type=click.Path(exists=True))
@click.argument("name", type=str)
@click.option("--json", type=str, default="{}")
def render_component(path: Path, name: str, json: str = "{}"):
    """Render a component

    Examples:

        ptc component render ./example entrypoint --json '{"name": "idk"}'

    """
    lib = Library.compile(str(path))
    comp = lib.components.get(name)
    if comp is None:
        raise KeyError(f"No component found for {name=}")

    args = parse_click_json(json)
    render = comp(**args)
    click.echo(render)


@component.command("list")
@click.argument("path", type=click.Path(exists=True))
@click.option("--json", type=str, default="{}")
def list_components(path: Path, json: str):
    """Lists all components in a ptc library

    Examples:

        ptc component list ./example --json '{"name": "idk"}'

    """
    lib = Library.compile(str(path))
    comps = {f.__name__: f.__doc__.split("\n")[0] for f in lib.components.values()}  # ty: ignore[unresolved-attribute]

    filters = parse_click_json(json)

    for comp_key, comp in comps.items():
        is_match = True
        for k, v in filters.items():
            attr = getattr(comp, k, None)
            if attr is not None and attr != v:
                is_match = False
        if not is_match:
            comps.pop(comp_key)

    result = stdjson.dumps(comps, indent=4)
    click.echo(result)


@cli.group()
def template():
    pass


@template.command("render")
@click.argument("path", type=click.Path(exists=True))
@click.argument("name", type=str)
@click.option("--json", type=str, default="{}")
def render_template(path: Path, name: str, json: str = "{}"):
    """Render a template

    Examples:

        ptc template render ./example entrypoint --json '{"name": "idk"}'

    """
    lib = Library.compile(str(path))
    tmpl = lib.templates.get(name)
    if tmpl is None:
        raise KeyError(f"No component found for {name=}")

    args = parse_click_json(json)
    tmpl(**args)


@template.command("list")
@click.argument("path", type=click.Path(exists=True))
@click.option("--json", type=str, default="{}")
def list_templates(path: Path, json: str):
    """Lists all templates in a ptc library

    Examples:

        ptc template list ./example --json '{"name": "idk"}'

    """
    lib = Library.compile(str(path))
    templates = {f.__name__: f.__doc__.split("\n")[0] for f in lib.templates.values()}  # ty: ignore[unresolved-attribute]
    filters = parse_click_json(json)

    for tmpl_key, tmpl in templates.items():
        is_match = True
        for k, v in filters.items():
            attr = getattr(tmpl, k, None)
            if attr is not None and attr != v:
                is_match = False
        if not is_match:
            templates.pop(tmpl_key)

    result = stdjson.dumps(templates, indent=4)
    click.echo(result)


if __name__ == "__main__":
    cli()
