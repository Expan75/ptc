"""Tests for the @component decorator."""
from .component import component, _COMPONENT_REGISTRY, get_components


class TestComponentDecorator:
    """Tests for the @component decorator."""

    def test_component_decorator_preserves_function(self):
        """@component should return the original function unchanged."""

        @component
        def my_component() -> str:
            return "Hello, world!"

        assert callable(my_component)
        assert my_component() == "Hello, world!"

    def test_component_decorator_with_args(self):
        """@component should work with functions that take arguments."""

        @component
        def greet(name: str) -> str:
            return f"Hello, {name}!"

        assert greet("Alice") == "Hello, Alice!"

    def test_component_type_signature(self):
        """Decorated function should satisfy the Component type."""

        @component
        def my_component() -> str:
            return "test"

        # Type check - just verify it's callable and returns string
        assert callable(my_component)
        assert isinstance(my_component(), str)

    def test_component_returns_string(self):
        """Component should always return a string."""

        @component
        def num_component() -> str:
            return "42"

        assert isinstance(num_component(), str)
        assert num_component() == "42"


class TestComponentWithoutDecorator:
    """Tests that regular functions can be used as Components."""

    def test_regular_function_as_component(self):
        """A regular function returning a string is a valid Component."""

        def regular_func() -> str:
            return "regular"

        assert callable(regular_func)
        assert regular_func() == "regular"


class TestComponentRegistry:
    """Tests for the component registry."""

    def test_get_components_returns_registered(self):
        """get_components should return registered components."""

        # Clear registry first
        _COMPONENT_REGISTRY.clear()

        @component
        def test_comp() -> str:
            return "test"

        components = get_components()
        assert len(components) == 1
        assert components[0] is test_comp

    def test_multiple_components_registered(self):
        """Multiple @component decorated functions should all be registered."""

        _COMPONENT_REGISTRY.clear()

        @component
        def comp1() -> str:
            return "comp1"

        @component
        def comp2() -> str:
            return "comp2"

        components = get_components()
        assert len(components) == 2
        comp_names = [c.__name__ for c in components]
        assert "comp1" in comp_names
        assert "comp2" in comp_names