
from ptc import template, directory
from .components import entrypoint


@template
def python_app(name: str):
    """A most basic python application"""

    directory(name, entrypoint)
