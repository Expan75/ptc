import os
import runpy
from pathlib import Path
from ptc.core.component import component
from ptc.core.template import template
from ptc.core.types import Component, Template
from ptc.core.utils import directory
from ptc.core.component import get_components
from ptc.core.template import get_templates


PADDING = 40


@component(filepath="main.py")
def starter_component(message: str = "hello") -> str:
    """A hello world component serving as the python entrypoint for a library.

    Returns:
        str: A greeting string.
    """
    return f'''
        from ptc import component, template, directory
    
        @component("main.py")
        def entrypoint(message: str = "hello") -> str:
            """Entrypoint of a python app"""

            return """ 
                def main():
                    print("{message}, world")

                if __name__ == "__main__":
                    main()
            """

        @template
        def python_app(name: str):
            """A most basic python application"""
            
            directory(name, entrypoint)
    '''


@template
def starter_template(name: str | Path) -> None:
    """A boilerplate template for creating a new library.

    This template sets up the basic directory structure and components
    for a new library, using the provided arguments.

    Args:
        args: A dictionary containing configuration such as:
            - name: The library name
            - filepath: The base path where the library should be created
    """

    directory(name, starter_component)


class Library:
    """A library is a collection templates; its a boilerplate template and component to showcase the start of a component library"""

    components: dict[str, Component]
    templates: dict[str, Template]
    errors: list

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
        for root, _dirs, files in os.walk(base_path):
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

        success_count = 0
        error_count = 0

        for py_file in py_files:
            if cls._execute_python_file(py_file):
                success_count += 1
            else:
                error_count += 1

        components = {c.__name__: c for c in get_components()}
        templates = {t.__name__: t for t in get_templates()}

        # only show internal components if no other components exists
        if len(components) > 1:
            components.pop("starter_component")
        if len(templates) > 1:
            templates.pop("starter_template")

        return Library(components=components, templates=templates)
