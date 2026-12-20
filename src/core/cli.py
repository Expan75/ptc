import click
import os
import runpy
import pathlib

from .component import get_components, _COMPONENT_REGISTRY
from .template import get_templates, _TEMPLATE_REGISTRY


@click.group()
def cli():
    """Main CLI entrypoint."""
    pass


@cli.command()
@click.argument("path", type=click.Path())
def init(path):
    """Initialize a new folder with example component and template.
    Creates a non-empty directory with example @component and @template
    decorated functions based on the library boilerplate.
    """
    lib_path = pathlib.Path(path)
    lib_path.mkdir(parents=True, exist_ok=True)
    
    # Create a hello world component file
    component_path = lib_path / "hello.py"
    component_path.write_text(
        'from src.core.component import component\n\n'
        '@component\n'
        'def hello_component() -> str:\n'
        '    """A hello component."""\n'
        '    return "Hello from component!"\n'
    )
    
    # Create a template file
    template_path = lib_path / "welcome.py"
    template_path.write_text(
        'from src.core.template import template\n\n'
        '@template\n'
        'def welcome_template(args: dict) -> None:\n'
        '    """A welcome template."""\n'
        '    print("Welcome!")\n'
    )


def _find_python_files(base_path):
    """Recursively find all .py files under base_path."""
    py_files = []
    for root, _dirs, files in os.walk(base_path):
        for f in files:
            if f.endswith(".py"):
                py_files.append(os.path.join(root, f))
    return py_files


def _execute_python_file(filepath):
    """Execute a Python file and return its output."""
    click.echo(f"  Executing: {filepath}")
    try:
        # Use runpy to execute the script with __name__ set to __main__
        runpy.run_path(filepath, run_name="__main__")
        return True
    except Exception as e:
        click.echo(f"  Error executing {filepath}: {e}", err=True)
        return False


@cli.command()
@click.argument("path", type=click.Path(exists=True))
def compile(path):
    """Traverse a filepath and interpret each .py file found.
    Also registers any @component and @template decorated functions
    found in the executed files.
    """
    py_files = _find_python_files(path)

    if not py_files:
        click.echo(f"No .py files found in: {path}")
        return

    click.echo(f"Found {len(py_files)} .py file(s) in: {path}")
    click.echo("-" * 40)

    success_count = 0
    error_count = 0

    for py_file in py_files:
        if _execute_python_file(py_file):
            success_count += 1
        else:
            error_count += 1

    click.echo("-" * 40)
    click.echo(f"Done: {success_count} succeeded, {error_count} failed")

    # Report registered components and templates
    components = get_components()
    templates = get_templates()

    if components or templates:
        click.echo("")
        click.echo("Registered items:")
        if components:
            click.echo(f"  Components ({len(components)}):")
            for comp in components:
                name = comp.__name__
                click.echo(f"    - {name}")
        if templates:
            click.echo(f"  Templates ({len(templates)}):")
            for tmpl in templates:
                name = tmpl.__name__
                click.echo(f"    - {name}")
