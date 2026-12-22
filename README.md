# Learning Python

This repository contains small programs and exercises I use while learning Python fundamentals.

## Examples

- [`fundamentals/count_words.py`](fundamentals/count_words.py) reads `fundamentals/sample.txt`, counts words after converting the text to lowercase, skips a list of common words, and prints up to ten of the most frequent remaining words.
- [`fundamentals/numpy_test.py`](fundamentals/numpy_test.py) explores NumPy arrays and basic Python functions, including `find_max`.

## Today's learning — 2026-12-20

- Practiced list and dictionary exercises, including duplicate removal, even-number totals, word frequency, and dictionary inversion.
- Worked through the second-largest value and dictionary merging exercises.
- Continued reviewing NumPy array creation, reshaping, reductions, stacking, and broadcasting.

## Today's learning — 2026-12-22

- Practiced pandas Series and DataFrames, including creating data and transposing a DataFrame.
- Loaded a CSV dataset with `read_csv`, previewed rows, and explored selecting and filtering data with `.loc` and `.iloc`.
- Added new columns to a DataFrame and practiced generating a reverse index.
- Reviewed Python `if`/`elif` logic by writing a score-to-grade function.

## Setup

Install the project dependency from the repository root:

```bash
python -m pip install -r requirements.txt
```

## Run the examples

From the repository root:

```bash
python fundamentals/count_words.py
python fundamentals/numpy_test.py
```

The word counter uses the included `fundamentals/sample.txt` file. NumPy is required only for the NumPy example.

This project is a work in progress as I continue learning Python.
