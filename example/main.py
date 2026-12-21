from ptc.core.component import component
from ptc.core.template import template
from ptc.core.utils import directory


@component("main.py")
def entrypoint(message: str = "hello") -> str:
    return """ 
        def main():
            print("hello, world")

        if __name__ == "__main__":
            main()
    """


@template
def python_app(name: str):
    directory(name, entrypoint)
