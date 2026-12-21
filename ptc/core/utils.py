import os
import pathlib
from .types import Component, Render, RenderOutputChannel


def directory(filepath: str | pathlib.Path, *components: Component) -> Render:
    """Helper for creating a directory and before resolving components.

    Takes in a filepath and a list of components, creating a new directory
    and evaluating each component in order. directory itself should be a component.

    Args:
        filepath: The path to the directory to create.
        *components: Variable length component list to evaluate.

    Returns:
        A Render result indicating the output channel.
    """
    filepath = pathlib.Path(filepath)
    filepath.mkdir(parents=True, exist_ok=True)
    os.chdir(filepath)

    # Evaluate each component (which should return a string)
    for component in components:
        component()

    return Render(channel=RenderOutputChannel.FILESYSTEM)
