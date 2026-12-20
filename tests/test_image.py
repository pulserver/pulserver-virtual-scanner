"""The console image's entry point: its console, with the options given after the image's name added to its own, or another pulserver command in the console's place."""

import ipaddress
import os
import subprocess
from pathlib import Path

import pytest

from pulserver_virtual_scanner._console import _parser

ENTRYPOINT = Path(__file__).parents[1] / "docker" / "entrypoint.sh"


@pytest.fixture
def run(tmp_path):
    """Run the entry point with stubs that print the executable and its arguments."""
    for name in ("pulserver", "pulserver-virtual-scanner"):
        stub = tmp_path / name
        stub.write_text(f'#!/bin/sh\necho {name}\nfor argument in "$@"; do echo "$argument"; done\n')
        stub.chmod(0o755)
    environment = {**os.environ, "PATH": f"{tmp_path}{os.pathsep}{os.environ['PATH']}"}

    def run(*arguments: str) -> list[str]:
        done = subprocess.run(
            ["sh", str(ENTRYPOINT), *arguments],
            capture_output=True,
            text=True,
            env=environment,
            check=True,
        )
        return done.stdout.splitlines()

    return run


def test_the_image_serves_its_console_without_arguments(run):
    executable, command, *options = run()
    assert executable == "pulserver-virtual-scanner"

    args = _parser().parse_args(options)
    assert command == "console"
    assert args.plugins == [Path("/console/user/plugins")]
    assert args.recon_plugins == [Path("/console/user/recon")]
    assert (args.fields, args.port, args.speed) == (Path("/console/fields"), 8765, 1.0)
    assert ipaddress.ip_address(args.host).is_unspecified


def test_options_after_the_image_s_name_follow_its_console_s_own(run):
    added = (
        "--spacing",
        "2",
        "--speed",
        "2",
        "--origin",
        "http://example.org",
    )
    executable, command, *options = run(*added)
    assert executable == "pulserver-virtual-scanner"

    args = _parser().parse_args(options)
    assert [executable, command, *options] == [*run(), *added]
    assert (args.spacing, args.speed) == (2.0, 2.0)
    assert args.origins == [
        "https://pulserver.github.io",
        "http://localhost:8000",
        "http://127.0.0.1:8000",
        "http://example.org",
    ]


def test_a_command_runs_in_the_console_s_place(run):
    assert run("design", "--help") == ["pulserver", "design", "--help"]


def test_explicit_scan_uses_the_virtual_scanner(run):
    assert run("scan", "--help") == ["pulserver-virtual-scanner", "scan", "--help"]
