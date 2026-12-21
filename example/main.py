
from ptc import component, template, directory

@component("main.py")
def entrypoint(message: str = "hello") -> str:
    """Entrypoint of a python app"""

    return """ 
        def main():
            print("hello, world")

        if __name__ == "__main__":
            main()
    """

@template
def python_app(name: str):
    """A most basic python application"""

    directory(name, entrypoint)
