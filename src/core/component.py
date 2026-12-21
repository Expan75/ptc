import functools
import os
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

    if func is None or not callable(func):
        # component() or component("path") was called without a function;
        # return a decorator that will receive the function later.
        def decorator(f: Component) -> Component:
            @functools.wraps(f)
            def wrapper(*args, **kwargs):
                render = f(*args, **kwargs)
                if output is RenderOutputChannel.FILESYSTEM:
                    # Use a default filepath if not provided
                    out_path = filepath or os.path.join(os.getcwd(), "component_output.txt")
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
        render = func(*args, **kwargs)
        if output is RenderOutputChannel.FILESYSTEM:
            # Use a default filepath if not provided
            out_path = filepath or os.path.join(os.getcwd(), "component_output.txt")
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
