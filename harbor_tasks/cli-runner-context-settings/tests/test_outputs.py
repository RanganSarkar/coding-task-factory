import click
import pytest
from click.testing import CliRunner


def test_context_settings_override_command_defaults():
    @click.command(context_settings={"terminal_width": 60})
    @click.pass_context
    def cli(ctx):
        return ctx.terminal_width

    result = CliRunner().invoke(
        cli,
        context_settings={"terminal_width": 100},
        standalone_mode=False,
    )

    assert result.exit_code == 0
    assert result.return_value == 100


def test_context_settings_do_not_mutate_command():
    @click.command(context_settings={"terminal_width": 60})
    @click.pass_context
    def cli(ctx):
        return ctx.terminal_width

    runner = CliRunner()

    result = runner.invoke(
        cli,
        context_settings={"terminal_width": 100},
        standalone_mode=False,
    )

    assert result.return_value == 100

    result = runner.invoke(cli, standalone_mode=False)

    assert result.return_value == 60


def test_context_settings_can_override_runner_color():
    @click.command()
    @click.pass_context
    def cli(ctx):
        return ctx.color

    result = CliRunner().invoke(
        cli,
        color=False,
        context_settings={"color": True},
        standalone_mode=False,
    )

    assert result.return_value is True


def test_duplicate_context_arguments_raise_type_error():
    @click.command()
    def cli():
        pass

    with pytest.raises(TypeError):
        CliRunner().invoke(
            cli,
            obj="first",
            context_settings={"obj": "second"},
            catch_exceptions=False,
        )