# Customer Record Matching

## Overview

This project identifies how likely two customer records belong to the same person by comparing their names, email addresses, phone numbers, dates of birth, PIN codes, and cities.

## Approach

The matching algorithm uses field-level comparisons and a weighted average to calculate a confidence score between 0.0 and 1.0.

### Comparison methods

- **Name:** Double Metaphone for phonetic similarity, combined with spelling similarity using SequenceMatcher.
- **Email:** SequenceMatcher to calculate text similarity.
- **Phone:** Normalizes Indian phone numbers by removing +91, leading zeroes, spaces, and hyphens before comparison.
- **Date of birth:** Converts supported date formats into a common date format before comparison.
- **PIN code and city:** Compares values after trimming spaces and ignoring case.

### Weights

| Field         | Weight |
| ------------- | -----: |
| Name          |   0.25 |
| Email         |   0.20 |
| Phone         |   0.20 |
| Date of birth |   0.20 |
| PIN code      |   0.10 |
| City          |   0.05 |

Missing or blank values are excluded from the weighted average.

## Installation

Python 3 is required.

Install the dependency:

```bash
python -m pip install Metaphone
```

## Running the project

Python 3 is required.

Install the dependency:

    python -m pip install Metaphone

To compare any two customer records:

    python compare_two.py R0002 R0142

Replace the IDs with any two record IDs from the CSV file.

To display the top 20 most similar pairs:

    python analyze_records.py

## Selected different-person pair

**R0002 and R0142**

Both records have the same name, "S. Bhat", but their email addresses, phone numbers, dates of birth, cities, and PIN codes differ. These conflicting details strongly suggest that they belong to different individuals.

## Files

- `score_pair.py` – Matching algorithm.
- `analyze_records.py` – Compares customer record pairs.
- `customer-records.csv` – Input dataset.
- `README.md` – Project documentation.
