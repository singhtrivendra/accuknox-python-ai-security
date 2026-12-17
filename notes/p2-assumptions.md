# Problem 2: Assumptions

- API: there is no public API for student test scores, so I use the local file `data/scores.json` as the data source instead.
- Each record has a name and a score. Some records in the file are bad on purpose, to test my code: a text score, a score above 100, and a missing score.
- Invalid scores: I skip a record if the score is not a number, or if it is below 0 or above 100, or if the score field is missing.
- Average: I calculate the average only from the valid scores. Skipped records are not counted and are not treated as 0.
- Chart: I make a bar chart with student names on the x-axis and scores on the y-axis, using only the valid records.
- Chart output: the chart is saved as an image file, `data/scores_chart.png`, instead of opening a pop-up window, so it also works when run without a screen.
- No database: this problem only needs the average and the chart, so I do not store anything in SQLite.
