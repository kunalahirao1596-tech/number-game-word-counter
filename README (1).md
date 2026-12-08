# Number Guessing Game and Word Counter

## How to run

1. Install Python 3.10 or newer.
2. Save a public-domain text as `sample.txt` in the same folder as `main.py`.
3. Open a terminal in that folder and run `python main.py`.

## Scoring rule

The secret number is between 1 and 100, and you get 10 attempts. A round starts
at 100 points and loses 10 for each wrong guess. Guessing first time scores 100,
guessing on the tenth attempt scores 10, and running out of attempts scores 0.
Invalid entries do not use up an attempt. The best score is kept until you quit.

## Note on the word counter

Case and punctuation are ignored. Common words such as "the" and "and" will
usually fill the top 10, because they are not filtered out.
