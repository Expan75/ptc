import functools
import os
import textwrap
import tempfile
from typing import Optional
from src.core.types import Component, RenderOutputChannel

# Module-level registry for decorated components
_COMPONENT_REGISTRY: list = []


def component(
    func: Optional[Component] = None,
    *,
    filepath: str = "",
    output: RenderOutputChannel = RenderOutputChannel.FILESYSTEM,
):
    """Decorator for wrapping a function returning a string,
    making it a function that returns a ptc.core.types.Component.

    Can be used as:
        @component                              # without parentheses
        @component()                            # with empty parentheses
        @component(filepath="path")             # with keyword argument
        @component("path")                      # with positional argument (treated as filepath)

    """

    def _render(render: str) -> str:
        """Strip common leading whitespace (dedent) so the 2nd row
        and beyond assume 0 levels of indentation. This ensures
        component output can be executed via Python without
        IndentationError."""
        return textwrap.dedent(render)

    # Determine the actual filepath to use for filesystem output
    _filepath = filepath if filepath else os.path.join(tempfile.gettempdir(), "ptc_component_output.txt")

    if func is None or not callable(func):
        # component() or component("path") was called without a function;
        # return a decorator that will receive the function later.
        def decorator(f: Component) -> Component:
            @functools.wraps(f)
            def wrapper(*args, **kwargs):
                render = _render(f(*args, **kwargs))
                if output is RenderOutputChannel.FILESYSTEM:
                    # Use the predetermined filepath
                    out_path = _filepath
                    with open(out_path, "+w") as fs:
                        fs.write(render)
                else:
                    print(render)
                return render

            # Register the decorated function
            _COMPONENT_REGISTRY.append(wrapper)
            return wrapper

        return decorator

    # func is the decorated function (used as @component without parentheses)
    @functools.wraps(func)
    def wrapper(*args, **kwargs):
        render = _render(func(*args, **kwargs))
        if output is RenderOutputChannel.FILESYSTEM:
            # Use the predetermined filepath
            out_path = _filepath
            with open(out_path, "+w") as fs:
                fs.write(render)
        else:
            print(render)
        return render

    # Register the decorated function
    _COMPONENT_REGISTRY.append(wrapper)
    return wrapper


def get_components():
    """Return the registry of registered components."""
    return _COMPONENT_REGISTRY.copy()
