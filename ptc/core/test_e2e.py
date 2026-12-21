"""E2E tests for the ptc library using the CLI."""

import os
import shutil
import tempfile

import pytest
from click.testing import CliRunner

from ptc.core.cli import cli
from ptc.core.component import _COMPONENT_REGISTRY
from ptc.core.template import _TEMPLATE_REGISTRY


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
            _path = os.path.join(tmp_dir, "main.py")
            assert os.path.isfile(_path)
            # Check file contents
            with open(_path) as f:
                content = f.read()
                assert "@component" in content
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

            init_result = runner.invoke(cli, ["init", tmp_dir])
            assert init_result.exit_code == 0
            compile_result = runner.invoke(cli, ["compile", tmp_dir])
            assert "Registered items" in compile_result.output
        finally:
            shutil.rmtree(tmp_dir, ignore_errors=True)
