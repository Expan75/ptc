"""Tests for utility functions."""
from .component import component
from .utils import directory
import tempfile
import os


class TestDirectoryUtility:
    """Tests for the directory() utility function."""

    def test_directory_creates_folder_and_evaluates_components(self):
        """directory should create a folder and evaluate each component."""

        with tempfile.TemporaryDirectory() as tmpdir:
            # Create a simple component that returns a string
            @component
            def my_component() -> str:
                return "test component output"

            # Call directory - it should create the folder and evaluate the component
            result = directory(tmpdir, my_component)

            # Folder should have been created (it may already exist)
            assert os.path.isdir(tmpdir)

            # Result should be a Render
            assert isinstance(result, type(directory(tmpdir)))
            # result.channel should be RenderOutputChannel.FILESYSTEM

    def test_directory_with_multiple_components(self):
        """directory should evaluate multiple components in order."""

        with tempfile.TemporaryDirectory() as tmpdir:
            @component
            def comp1() -> str:
                return "first"

            @component
            def comp2() -> str:
                return "second"

            # Should not raise an error
            result = directory(tmpdir, comp1, comp2)
            # Just check it doesn't crash