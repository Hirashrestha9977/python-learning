# Learning Python

I'm learning Python by building small programs and sharing what I learn along the way.

## What I learned today

On December 17, 2026, I practiced working with NumPy arrays. I learned to:

- Create two-dimensional arrays with `numpy.array`
- Multiply arrays element by element with `*`
- Use arrays with matching shapes for element-wise operations
- Explore the `@` operator for matrix-vector multiplication

I made a word counter that reads text from a file and shows the ten most frequent words. While working on it, I practiced:

- Defining a function and returning a dictionary
- Converting text to lowercase and splitting it into words
- Counting repeated items with a dictionary
- Skipping common stop words
- Sorting dictionary entries by their counts and selecting the top ten
- Reading text from a file with `open`

## Project

- [`fundamentals/count_words.py`](fundamentals/count_words.py) — counts words in `fundamentals/sample.txt` and prints the ten most frequent words.
- [`fundamentals/sample.txt`](fundamentals/sample.txt) — sample text used by the program.
- [`fundamentals/numpy_test.py`](fundamentals/numpy_test.py) — creates two-dimensional NumPy arrays and prints their element-wise product.
- [`requirements.txt`](requirements.txt) — lists NumPy as a project dependency.

## Run the NumPy example

Install the project dependency, then run the example from the repository root:

```bash
python -m pip install -r requirements.txt
python fundamentals/numpy_test.py
```

This repository is a work in progress as I continue learning Python fundamentals.
