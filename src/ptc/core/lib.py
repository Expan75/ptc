import pathlib
from ptc.core.component import component
from ptc.core.template import template
from ptc.core.utils import directory


@component
def hello_world_component() -> str:
    """A hello world component serving as the python entrypoint for a library.

    Returns:
        str: A greeting string.
    """
    return "Hello, world!"


@template
def library_template(args: dict) -> None:
    """A boilerplate template for creating a new library.

    This template sets up the basic directory structure and components
    for a new library, using the provided arguments.

    Args:
        args: A dictionary containing configuration such as:
            - name: The library name
            - filepath: The base path where the library should be created
    """
    name = args.get("name", "my_library")
    filepath = args.get("filepath", ".")

    lib_path = pathlib.Path(filepath) / name
    lib_path.mkdir(parents=True, exist_ok=True)

    # Create a basic component file
    component_path = lib_path / "greet.py"
    component_path.write_text(
        f'from ptc.core.component import component\n\n'
        f'@component\n'
        f'def greeting() -> str:\n'
        f'    return "Hello from {name}!"\n'.replace("{name}", name)
    )

    # Create a basic template file
    template_path = lib_path / "welcome.py"
    template_path.write_text(
        f'from ptc.core.template import template\n'
        f'from ptc.core.utils import directory\n'
        f'\n'
        f'@template\n'
        f'def welcome(args: dict) -> None:\n'
        f'    directory("{lib_path}", greeting)\n'
    )


class Library:
    """A library is a collection templates; its a boilerplate template and component to showcase the start of a component library"""

    components: list[dict]
    templates: list[dict]

    def __init__(self) -> None:
        self.components = []
        self.templates = []