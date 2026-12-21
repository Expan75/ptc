from enum import StrEnum, auto
from typing import Callable


type Component = Callable[..., str]

type Template = Callable[..., None]


class RenderOutputChannel(StrEnum):
    """Represents which output channel to render to"""

    STDOUT = auto()
    FILESYSTEM = auto()


class Render:
    """Represents a result from a template render"""

    channel: RenderOutputChannel

    def __init__(
        self, channel: RenderOutputChannel = RenderOutputChannel.FILESYSTEM
    ) -> None:
        self.channel = channel

