# Data Format

The first version supports CSV, Excel, and JSON tabular data.

Recommended columns for line charts:

- `epoch`, `step`, `time`, or `index` for the X axis
- numeric columns such as `loss`, `accuracy`, `value`, `actual`, or `predicted`
  for the Y axis

Regression evaluation requires at least two numeric columns: one actual column
and one predicted column.
