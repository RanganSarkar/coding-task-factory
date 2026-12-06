# Add Configurable Command Ordering to Click Groups

## Objective
Add an optional command_order parameter to click.Group.

## Requirements
1. Accept a sequence of command names through command_order.
2. Display configured commands first, following the specified order.
3. Display remaining registered commands alphabetically.
4. Ignore names in command_order that are not registered.
5. Preserve alphabetical ordering when command_order is not provided.
6. Avoid duplicate command names in the displayed ordering.

## Compatibility
Existing Group behavior and positional arguments must remain compatible.

## Testing
All existing Click tests must continue to pass.