"""E2E tests for the ptc library using the CLI."""

import os
import shutil
import tempfile

import pytest
from click.testing import CliRunner

from src.core.cli import cli
from src.core.component import _COMPONENT_REGISTRY
from src.core.template import _TEMPLATE_REGISTRY


@pytest.mark.e2e
class TestE2E:
    """End-to-end tests for the ptc CLI workflow."""

    @pytest.fixture
    def tmp_dir(self):
        """Provide a temporary directory for e2e tests."""
        return tempfile.mkdtemp()

    def test_init_creates_example_files(self, tmp_dir):
        """ptc init creates a directory with example component and template files."""
        runner = CliRunner()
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

    def test_compile_registers_component_and_template(self, tmp_dir):
        """ptc compile executes .py files and registers components/templates."""
        runner = CliRunner()
        try:
            # Clear registries to test only the file being compiled
            _COMPONENT_REGISTRY.clear()
            _TEMPLATE_REGISTRY.clear()
            
            # First init a directory
            init_result = runner.invoke(cli, ["init", tmp_dir])
            # Check init succeeded (exit code 0)
            assert init_result.exit_code == 0
            # Then compile it
            compile_result = runner.invoke(cli, ["compile", tmp_dir])
            # Check compile succeeded
            assert compile_result.exit_code == 0
            # Check that .py files were found and executed
            assert (
                "Found 2 .py file(s)" in compile_result.output
                or "Found 1 .py file(s)" in compile_result.output
            )
            assert "Done: 2 succeeded, 0 failed" in compile_result.output
            # Check that components and templates were registered
            assert "Components (1):" in compile_result.output
            assert "Templates (1):" in compile_result.output
            assert "hello_component" in compile_result.output
            assert "welcome_template" in compile_result.output
        finally:
            shutil.rmtree(tmp_dir, ignore_errors=True)