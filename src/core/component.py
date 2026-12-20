import functools


# Module-level registry for decorated components
_COMPONENT_REGISTRY: list = []


def component(func=None, *, name=None):
    """Decorator for wrapping a function returning a string,
    making it a function that returns a ptc.core.types.Component.

    Usage without arguments:
        @component
        def my_component() -> str:
            return "Hello, world!"

    Usage with arguments:
        @component(name="my_component")
        def my_component() -> str:
            return "Hello, world!"
    """
    def decorator(f):
        @functools.wraps(f)
        def wrapper(*args, **kwargs):
            return f(*args, **kwargs)
        # Register the decorated function
        _COMPONENT_REGISTRY.append(wrapper)
        return wrapper

    # If called without @, func will be the decorated function
    if func is None:
        return decorator
    else:
        @functools.wraps(func)
        def wrapper(*args, **kwargs):
            return func(*args, **kwargs)
        # Register the decorated function
        _COMPONENT_REGISTRY.append(wrapper)
        return wrapper


def get_components():
    """Return the registry of registered components."""
    return _COMPONENT_REGISTRY.copy()