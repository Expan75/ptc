"""Tests for the type definitions."""
from .component import component
from .template import template
from .types import RenderOutputChannel, Render


class TestTypeDefinitions:
    """Tests for the type definitions."""

    def test_component_type(self):
        """Component should be a callable returning str."""

        @component
        def my_component() -> str:
            return "hello"

        # Verify it matches the Component type
        assert callable(my_component)
        result = my_component()
        assert isinstance(result, str)

    def test_template_type(self):
        """Template should be a callable returning None."""

        @template
        def my_template(args: dict) -> None:
            pass

        assert callable(my_template)
        result = my_template({})
        assert result is None

    def test_render_output_channel_enum(self):
        """RenderOutputChannel should have STDOUT and FILESYSTEM values."""

        assert RenderOutputChannel.STDOUT == "stdout"
        assert RenderOutputChannel.FILESYSTEM == "filesystem"

    def test_render_creation(self):
        """Render should be creatable with a channel."""

        render = Render(channel=RenderOutputChannel.STDOUT)
        assert render.channel == "stdout"

        render_default = Render()
        assert render_default.channel == "filesystem"