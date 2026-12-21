import pathlib
from example import hello
from ptc.core.component import component
from ptc.core.template import template
from ptc.core.utils import directory


@component("example.py")
def _component(message: str = "hello") -> str:
    """A hello world component serving as the python entrypoint for a library.

    Returns:
        str: A greeting string.
    """
    return f'''
        from ptc import component, template, directory
    
        @component("main.py")
        def entrypoint(message: str = "hello") -> str:
            return """ 
                def main():
                    print("{message}, world")

                if __name__ == "__main__":
                    main()
            """

        @template
        def python_app(name: str):
            directory(name, entrypoint)
    '''


@template
def _template(name: str) -> None:
    """A boilerplate template for creating a new library.

    This template sets up the basic directory structure and components
    for a new library, using the provided arguments.

    Args:
        args: A dictionary containing configuration such as:
            - name: The library name
            - filepath: The base path where the library should be created
    """

    directory(name, _component)


class Library:
    """A library is a collection templates; its a boilerplate template and component to showcase the start of a component library"""

    components: list[dict]
    templates: list[dict]

    def __init__(self) -> None:
        self.components = []
        self.templates = []

