import os
import runpy
from pathlib import Path
from ptc.core.component import component
from ptc.core.template import template
from ptc.core.types import Component, Template
from ptc.core.utils import directory
from ptc.core.component import get_components
from ptc.core.template import get_templates


@component(filepath="__init__.py")
def pymodule() -> str:
    return ""


@component(filepath="components.py")
def starter_component() -> str:
    """Meta component that contains a component and a template

    Used to spawn a fresh PTC library.

    Returns:
        str: rendered component
    """
    return '''
        from ptc import component 
   
        
        @component("main.py")
        def entrypoint(message: str = "hello") -> str:
            """Entrypoint of a python app"""

            return """ 
                def main():
                    print(f"hello, world")

                if __name__ == "__main__":
                    main()
            """
    '''


@component(filepath="templates.py")
def starter_template() -> str:
    """Meta component that contains a component and a template

    Used to spawn a fresh PTC library.

    Returns:
        str: rendered component
    """
    return '''
        from ptc import template, directory
        from .components import entrypoint

        
        @template
        def python_app(name: str):
            """A most basic python application"""
            
            directory(name, entrypoint)
    '''


@template
def starter_library(name: str | Path) -> None:
    """A boilerplate template for creating a new library.

    This template sets up the basic directory structure and components
    for a new library, using the provided arguments.

    Args:
        args: A dictionary containing configuration such as:
            - name: The library name
            - filepath: The base path where the library should be created
    """

    directory(name, pymodule, starter_component, starter_template)


class Library:
    """A library is a collection templates; its a boilerplate template and component to showcase the start of a component library"""

    components: dict[str, Component]
    templates: dict[str, Template]

    def __init__(
        self,
        components: dict[str, Component] = {},
        templates: dict[str, Template] = {},
    ) -> None:
        self.components = components
        self.templates = templates

    @classmethod
    def _find_python_files(cls, base_path):
        """Recursively find all .py files under base_path."""
        py_files = []
        for root, _, files in os.walk(base_path):
            for f in files:
                if f.endswith(".py"):
                    py_files.append(os.path.join(root, f))
        return py_files

    @classmethod
    def _execute_python_file(cls, filepath):
        """Execute a Python file and return its output."""
        try:
            # Use runpy to execute the script with __name__ set to __main__
            runpy.run_path(filepath, run_name="__main__")
            return True
        except Exception:
            return False

    @classmethod
    def compile(cls, path: str) -> "Library":
        py_files = cls._find_python_files(path)

        if not py_files:
            return Library()

        for py_file in py_files:
            if cls._execute_python_file(py_file):
                pass

        components = {c.__name__: c for c in get_components()}
        templates = {t.__name__: t for t in get_templates()}

        # only show internal components if no other components exists
        if len(components) > 1:
            components.pop("starter_component")
        if len(templates) > 1:
            templates.pop("starter_template")

        return Library(components=components, templates=templates)
