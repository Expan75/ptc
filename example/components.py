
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
