import click
from click.testing import CliRunner


def make_command(name):
    return click.Command(name, callback=lambda: None, help=f"{name} command")


def test_configured_commands_appear_first_in_requested_order():
    cli = click.Group(
        "cli",
        commands=[make_command("zebra"), make_command("alpha"), make_command("middle")],
        command_order=["zebra", "alpha"],
    )

    result = CliRunner().invoke(cli, ["--help"])

    assert result.exit_code == 0
    assert result.output.index("zebra") < result.output.index("alpha")
    assert result.output.index("alpha") < result.output.index("middle")


def test_default_command_order_remains_alphabetical():
    cli = click.Group(
        "cli",
        commands=[make_command("zebra"), make_command("alpha"), make_command("middle")],
    )

    result = CliRunner().invoke(cli, ["--help"])

    assert result.exit_code == 0
    assert result.output.index("alpha") < result.output.index("middle")
    assert result.output.index("middle") < result.output.index("zebra")


def test_unknown_configured_commands_are_ignored():
    cli = click.Group(
        "cli",
        commands=[make_command("zebra"), make_command("alpha")],
        command_order=["missing", "zebra"],
    )

    result = CliRunner().invoke(cli, ["--help"])

    assert result.exit_code == 0
    assert result.output.index("zebra") < result.output.index("alpha")
