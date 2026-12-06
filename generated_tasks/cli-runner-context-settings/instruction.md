# Add Invocation-Level Context Settings to CliRunner

## Objective
Add an optional `context_settings` parameter to `click.testing.CliRunner.invoke()`.

## Requirements
1. Accept an optional mapping of Click Context settings.
2. Pass these settings to the invoked command's Context.
3. Invocation-level settings must override the command's default context settings.
4. Do not modify the command's original context settings.
5. Allow settings such as `color` to override the runner's color setting.
6. Preserve existing behaviour when `context_settings` is omitted.
7. Raise a TypeError when duplicate keyword arguments are supplied through `extra` and `context_settings`.

## Compatibility
Existing CliRunner functionality and positional arguments must remain compatible.

## Testing
All existing Click tests must continue to pass.