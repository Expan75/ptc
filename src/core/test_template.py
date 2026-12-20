"""Tests for the @template decorator."""
from .template import template, get_templates


class TestTemplateDecorator:
    """Tests for the @template decorator."""

    def test_template_decorator_preserves_function(self):
        """@template should return the original function unchanged."""

        @template
        def my_template(args: dict) -> None:
            """My template docstring."""
            pass

        assert callable(my_template)
        assert my_template({"key": "value"}) is None

    def test_template_type_signature(self):
        """Decorated function should satisfy the Template type."""

        @template
        def my_template(args: dict) -> None:
            pass

        result = my_template
        assert result({"key": "value"}) is None

    def test_template_preserves_docstring(self):
        """@template should preserve the function's docstring."""

        @template
        def my_template(args: dict) -> None:
            """This is my template docstring."""
            pass

        assert my_template.__doc__ == "This is my template docstring."

    def test_template_with_components(self):
        """@template can work with directory() and components."""

        from .utils import directory
        from .component import component

        @component
        def my_component() -> str:
            return "component result"

        @template
        def my_template(args: dict):
            return directory("src", my_component)

        assert callable(my_template)
        # Should not raise an error
        my_template({})