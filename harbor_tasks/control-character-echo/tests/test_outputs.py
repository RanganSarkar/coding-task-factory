import sys
import pytest
import click
from click.testing import CliRunner
from click.utils import _get_binary_stream

@pytest.mark.parametrize(
    ("data", "echo", "read"),
    [
        ("bar\n\x04", "bar\n^D\n", b"bar\n"),
        ("bar\n\x1a", "bar\n^Z\n", b"bar\n"),
        ("\x04", "^D\n", b""),
        ("bar\x04baz\n", "bar^D\nbaz\n", b"barbaz\n"),
        ("bar\n", "bar\n", b"bar\n"),
    ],
)
def test_echo_stdin_control_bytes(data, echo, read):
    @click.command()
    def command():
        click.echo(repr(_get_binary_stream("stdin").read()))

    result = CliRunner(echo_stdin=True).invoke(command, input=data)
    assert not result.exception
    assert result.output == f"{echo}{read!r}\n"

@pytest.mark.parametrize(
    "read_lines",
    [
        lambda: list(sys.stdin),
        lambda: list(_get_binary_stream("stdin")),
        lambda: _get_binary_stream("stdin").readlines(),
    ],
)
def test_echo_stdin_control_byte_is_not_a_line(read_lines):
    @click.command()
    def command():
        click.echo(len(read_lines()))

    result = CliRunner(echo_stdin=True).invoke(command, input="bar\nbaz\n\x04")
    assert not result.exception
    assert result.output == "bar\nbaz\n^D\n2\n"
