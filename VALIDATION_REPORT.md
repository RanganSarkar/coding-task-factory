# Harbor Validation Report

## Repository
pallets/click, version 8.5.1

Base commit:
cf19179e8e2fd54c601378cec9e0d21bb12b6fb1

Harbor version: 0.25.0

## Validation Results

| Task | NOP reward | Oracle reward | Exceptions |
|---|---:|---:|---:|
| click-command-order | 0.0 | 1.0 | 0 |
| cli-runner-context-settings | 0.0 | 1.0 | 0 |
| parameter-spec | 0.0 | 1.0 | 0 |
| control-character-echo | 0.0 | 1.0 | 0 |
| help-word-wrapping | 0.0 | 1.0 | 0 |

Total: 10 successful validation runs.
All NOP runs returned 0.0.
All Oracle runs returned 1.0.
All runs reported zero exceptions.

## Validation evidence

Harbor job outputs are stored under `jobs/`.

The corrected help-word-wrapping runs:
- Oracle: jobs/help_wrapping_oracle_fixed
- NOP: jobs/help_wrapping_nop_fixed

Earlier validation runs for the other four tasks:
- jobs/final_click-command-order_nop
- jobs/final_click-command-order_oracle
- jobs/final_cli-runner-context-settings_nop
- jobs/final_cli-runner-context-settings_oracle
- jobs/final_parameter-spec_nop
- jobs/final_parameter-spec_oracle
- jobs/final_control-character-echo_nop
- jobs/final_control-character-echo_oracle

## Result
All five task packages passed the expected NOP and Oracle reward checks.
