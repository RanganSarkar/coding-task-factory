Improve CliRunner stdin echo behavior.

Requirements:
1. When echo_stdin=True, display byte 0x04 as ^D followed by a newline.
2. Display byte 0x1A as ^Z followed by a newline.
3. Remove these control bytes from the input returned to the command.
4. Handle control bytes occurring alone, at the end, or within a chunk.
5. Ensure control bytes do not create extra lines when using iteration or readlines().
6. Preserve normal input behavior when neither control byte is present.
