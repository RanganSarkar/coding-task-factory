Prevent Click help text from splitting hyphenated words and long words.

Requirements:
1. Do not break lines inside hyphenated words.
2. Do not split words longer than the available line width.
3. Place an oversized word on its own line.
4. Preserve ANSI styling sequences when wrapping text.
5. Preserve existing indentation and visible-width handling.
6. Raise ValueError when the wrapping width is zero or negative.
