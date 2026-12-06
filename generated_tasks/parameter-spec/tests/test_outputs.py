import click
import pytest


@pytest.mark.parametrize(
    ("declarations", "expected"),
    [
        (["-t", "--times"], "--times"),
        (["--times", "-t"], "--times"),
        (["-t"], "-t"),
        (["-t", "--times", "--repeat"], "--times"),
    ],
)
def test_option_spec(declarations, expected):
    option = click.Option(declarations)
    assert option.spec == expected


def test_option_spec_with_explicit_name():
    option = click.Option(["--times", "repeat_count"])
    assert option.spec == "--times"
    assert option.name == "repeat_count"


def test_argument_spec():
    argument = click.Argument(["filename"])
    assert argument.spec == "FILENAME"


def test_argument_spec_with_custom_metavar():
    argument = click.Argument(["filename"], metavar="<file>")
    assert argument.spec == "<file>"


def test_optional_argument_help_spec():
    argument = click.Argument(["filename"], required=False)
    ctx = click.Context(click.Command("cli"))
    assert argument.get_help_spec(ctx) == "[FILENAME]"


def test_repeated_argument_help_spec():
    argument = click.Argument(["filename"], nargs=-1)
    ctx = click.Context(click.Command("cli"))
    assert argument.get_help_spec(ctx) == "[FILENAME]..."


def test_help_spec_matches_help_record():
    argument = click.Argument(["filename"])
    ctx = click.Context(click.Command("cli"))
    assert argument.get_help_record(ctx)[0] == argument.get_help_spec(ctx)