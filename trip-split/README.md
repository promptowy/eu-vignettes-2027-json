# Trip receipt split by currency

Split each road expense equally among the listed travellers, including the payer only if listed. Each row represents one receipt in integer minor units, for example 1250 for EUR 12.50. Payer can be a non-traveller. Remainder units go to the first names in order. Positive balance means money to receive, negative means owed. Balances sum to zero separately in each currency. No FX conversions, toll rates or assumptions about pass validity.

## Run locally

Requires Python 3.9 or newer. No packages, credentials or network connection needed. From this directory run `python run.py` for the worked example or `python run.py input.csv` with your own UTF-8 data. Save the output in a fresh file with `python run.py input.csv > result.csv` in a UTF-8 shell.

Use exactly the columns in `example.csv`, in the same order. Use comma separators, decimal points and plain identifiers. Limit input to 10,000 rows. Example values are synthetic. Compare the output with `expected.csv` before using your own data.

Project website [https://tolltrail.com/](https://tolltrail.com/).
