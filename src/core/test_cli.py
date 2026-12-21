"""Tests for the ptc CLI."""

import os
import tempfile
import shutil

from click.testing import CliRunner

from src.core.cli import cli
from src.core.component import _COMPONENT_REGISTRY
from src.core.template import _TEMPLATE_REGISTRY


class TestCli:
    """Unit tests for the ptc CLI."""

    def test_help(self):
        """Test that `ptc --help` exits with 0."""
        runner = CliRunner()
        result = runner.invoke(cli, ["--help"])
        assert result.exit_code == 0
        assert "Usage:" in result.output
        assert "compile" in result.output
        assert "init" in result.output

    def test_init_command(self):
        """Test the `ptc init` command."""
        runner = CliRunner()
        tmp_dir = tempfile.mkdtemp()
        try:
            result = runner.invoke(cli, ["init", tmp_dir])
            # Check exit code
            assert result.exit_code == 0
            # Check that folder was created
            assert os.path.isdir(tmp_dir)
            # Check that example files were created
            hello_path = os.path.join(tmp_dir, "hello.py")
            welcome_path = os.path.join(tmp_dir, "welcome.py")
            assert os.path.isfile(hello_path)
            assert os.path.isfile(welcome_path)
            # Check file contents
            with open(hello_path) as f:
                content = f.read()
                assert "@component" in content
                assert "hello_component" in content
            with open(welcome_path) as f:
                content = f.read()
                assert "@template" in content
        finally:
            shutil.rmtree(tmp_dir, ignore_errors=True)

    def test_init_without_path(self):
        """Test that `ptc init` without arguments shows usage error."""
        runner = CliRunner()
        result = runner.invoke(cli, ["init"])
        assert result.exit_code != 0

    def test_compile_command(self):
        """Test the `ptc compile` command with .py files containing components/templates."""
        from src.core.component import _COMPONENT_REGISTRY
        
        runner = CliRunner()
        tmp_dir = tempfile.mkdtemp()
        try:
            # Clear registry to test only the file being compiled
            _COMPONENT_REGISTRY.clear()
            _TEMPLATE_REGISTRY.clear()
            
            # Create a test .py file with component and template
            test_content = (
                "from src.core.component import component\n"
                "from src.core.template import template\n"
                "\n"
                "@component\n"
                "def hello_component() -> str:\n"
                '    """A hello component."""\n'
                '    return "Hello from component!"\n'
                "\n"
                "@template\n"
                "def hello_template(args: dict):\n"
                '    """A template function."""\n'
            )
            test_file = os.path.join(tmp_dir, "test_module.py")
            with open(test_file, "w") as f:
                f.write(test_content)

            result = runner.invoke(cli, ["compile", tmp_dir])
            assert result.exit_code == 0
            assert "Found 1 .py file(s)" in result.output
            # The component and template are registered - check the registered items section
            assert "Registered items:" in result.output
            assert "Components (1):" in result.output
            assert "Templates (1):" in result.output
            assert "hello_component" in result.output
            assert "hello_template" in result.output
        finally:
            shutil.rmtree(tmp_dir, ignore_errors=True)

    def test_compile_no_py_files(self):
        """Test compile with directory containing no .py files."""
        runner = CliRunner()
        tmp_dir = tempfile.mkdtemp()
        try:
            result = runner.invoke(cli, ["compile", tmp_dir])
            assert result.exit_code == 0
            assert "No .py files found" in result.output
        finally:
            shutil.rmtree(tmp_dir, ignore_errors=True)

    def test_compile_with_subdirectory(self):
        """Test compile recursively finds .py files in subdirectories."""
        runner = CliRunner()
        tmp_dir = tempfile.mkdtemp()
        try:
            # Create .py file in subdirectory
            sub_dir = os.path.join(tmp_dir, "subdir")
            os.makedirs(sub_dir)
            test_file = os.path.join(sub_dir, "nested.py")
            with open(test_file, "w") as f:
                f.write(
                    "from src.core.component import component\n"
                    "\n"
                    "@component\n"
                    "def nested_component() -> str:\n"
                    '    return "Nested component!"\n'
                )

            result = runner.invoke(cli, ["compile", tmp_dir])
            assert result.exit_code == 0
            # Should find the .py file in subdirectory
            assert (
                "Found 1 .py file(s)" in result.output
                or "Found 2 .py file(s)" in result.output
            )
            # The component should be registered
            assert "nested_component" in result.output
        finally:
            shutil.rmtree(tmp_dir, ignore_errors=True)

