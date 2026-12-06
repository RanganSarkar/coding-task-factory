import pytest
import click


@pytest.mark.parametrize(
    ("text", "width", "expected"),
    [
        (
            "Add --avoid-motorways to stay on country roads.",
            20,
            ["Add", "--avoid-motorways to", "stay on country", "roads."],
        ),
        (
            "Visit Llanfairpwllgwyngyll in Wales.",
            10,
            ["Visit", "Llanfairpwllgwyngyll", "in Wales."],
        ),
        (
            "Visit \x1b[31mLlanfairpwllgwyngyll\x1b[0m in Wales.",
            10,
            ["Visit", "\x1b[31mLlanfairpwllgwyngyll\x1b[0m", "in Wales."],
        ),
    ],
)
def test_wrap_text_keeps_words_whole(text, width, expected):
    assert click.formatting.wrap_text(text, width).splitlines() == expected


def test_wrap_text_rejects_zero_width():
    with pytest.raises(ValueError, match="invalid width 0"):
        click.formatting.wrap_text("Rain in Paris.", 0)


def test_help_formatter_keeps_hyphenated_options_whole():
    formatter = click.HelpFormatter(width=65)
    formatter.write_usage(
        "forecast",
        "--max-daily-temperature --min-nightly-temperature "
        "--wind-speed-unit --rain-gauge-location",
    )
    output = formatter.getvalue()
    assert "--max-daily-temperature" in output
    assert "--min-nightly-temperature" in output
    assert "--wind-speed-unit" in output
    assert "--rain-gauge-location" in output
