Add a consistent user-facing specification API to Click parameters.

Requirements:
1. Add a `spec` property to Parameter.
2. For options, return the longest option spelling.
3. For arguments, return the custom metavar when provided, otherwise the uppercase argument name.
4. Add `get_help_spec(ctx)` to Argument, returning its context-aware help display.
5. Use `get_help_spec(ctx)` when generating the argument help record.
6. Preserve existing parameter parsing and help behavior.
