import functools


# Module-level registry for decorated templates
_TEMPLATE_REGISTRY: list = []


def template(func=None, *, name=None):
    """Decorator for wrapping a function to attach metadata.
    This doesn't really do anything besides being a wrapper
    that can be used to attach docstrings and return a ptc.core.types.Template.

    Usage without arguments:
        @template
        def my_template(args: dict) -> Template:
            return directory(
                "src",
                my_component(args),
            )

    Usage with arguments:
        @template(name="my_template")
        def my_template(args: dict) -> Template:
            return directory(
                "src",
                my_component(args),
            )
    """
    def decorator(f):
        @functools.wraps(f)
        def wrapper(*args, **kwargs):
            return f(*args, **kwargs)
        # Register the decorated function
        _TEMPLATE_REGISTRY.append(wrapper)
        return wrapper

    # If called without @, func will be the decorated function
    if func is None:
        return decorator
    else:
        @functools.wraps(func)
        def wrapper(*args, **kwargs):
            return func(*args, **kwargs)
        # Register the decorated function
        _TEMPLATE_REGISTRY.append(wrapper)
        return wrapper


def get_templates():
    """Return the registry of registered templates."""
    return _TEMPLATE_REGISTRY.copy()