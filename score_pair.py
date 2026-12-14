"""Starter file for Part 1 of the forward deployed engineer intern task.

Fill in score_pair. Keep the two classes and the function signature as they are, because we
run our own tests against them. Add any helpers and libraries you need, and list the
libraries in your README.
"""

from __future__ import annotations

from dataclasses import dataclass

from difflib import SequenceMatcher

from metaphone import doublemetaphone

from datetime import datetime

import re

@dataclass
class FieldComparison:
    """How to compare one field."""

    attribute: str  # a column name, such as "phone"
    method: str  # "phonetic", "edit_distance", "normalized_phone", "exact" or "date"
    weight: float


@dataclass
class MatchResult:
    confidence: float  # 0.0 to 1.0
    algorithm: str  # which methods produced the score, such as "phonetic+normalized_phone"
    field_scores: dict[str, float]  # one score from 0.0 to 1.0 for each field that was compared


# The plan we use for customer-records.csv. You may try others, but our tests use this one.
PLAN = [
    FieldComparison("name", "phonetic", 0.25),
    FieldComparison("email", "edit_distance", 0.20),
    FieldComparison("phone", "normalized_phone", 0.20),
    FieldComparison("date_of_birth", "date", 0.20),
    FieldComparison("pin_code", "exact", 0.10),
    FieldComparison("city", "exact", 0.05),
]

def normalize_text(value):
    if value is None:
        return ""

    return str(value).strip().lower()

def text_similarity(value1, value2):
    value1 = normalize_text(value1)
    value2 = normalize_text(value2)

    if not value1 or not value2:
        return 0.0

    return SequenceMatcher(None, value1, value2).ratio()


def phonetic_similarity(value1, value2):
    value1 = normalize_text(value1)
    value2 = normalize_text(value2)

    if not value1 or not value2:
        return 0.0

    tokens1 = re.sub(r"[^a-z0-9\s]", " ", value1).split()
    tokens2 = re.sub(r"[^a-z0-9\s]", " ", value2).split()

    if not tokens1 or not tokens2:
        return 0.0

    def compare_tokens(word1, word2):
        # Exact match
        if word1 == word2:
            return 1.0

        # Handle initials
        if len(word1) == 1 or len(word2) == 1:
            if word1[0] == word2[0]:
                return 0.85

        # Compare pronunciation and spelling
        codes1 = {code for code in doublemetaphone(word1) if code}
        codes2 = {code for code in doublemetaphone(word2) if code}

        spelling_score = text_similarity(word1, word2)

        if codes1 & codes2:
            return 0.7 + (0.3 * spelling_score)

        return spelling_score

    def calculate_score(words1, words2):
        scores = []

        for word1 in words1:
            best_score = max(
                compare_tokens(word1, word2)
                for word2 in words2
            )
            scores.append(best_score)

        return sum(scores) / len(scores)

    score1 = calculate_score(tokens1, tokens2)
    score2 = calculate_score(tokens2, tokens1)

    return (score1 + score2) / 2

def normalize_phone(value):
    if value is None:
        return ""

    phone = str(value).strip()
    digits = "".join(char for char in phone if char.isdigit())

    if digits.startswith("91") and len(digits) == 12:
        digits = digits[2:]
    elif digits.startswith("0") and len(digits) == 11:
        digits = digits[1:]

    return digits

def phone_similarity(value1, value2):
    phone1 = normalize_phone(value1)
    phone2 = normalize_phone(value2)

    if not phone1 or not phone2:
        return 0.0

    return 1.0 if phone1 == phone2 else 0.0

def normalize_date(value):
    if value is None:
        return None

    date_formats = [
        "%Y-%m-%d",
        "%d/%m/%Y",
        "%d.%m.%Y",
        "%d-%m-%Y",
        "%d-%b-%Y",
        "%d-%B-%Y",
        "%d.%m.%y",
    ]

    for fmt in date_formats:
        try:
            return datetime.strptime(str(value).strip(), fmt).date()
        except ValueError:
            continue

    return None

def date_similarity(value1, value2):
    date1 = normalize_date(value1)
    date2 = normalize_date(value2)

    if date1 is None or date2 is None:
        return 0.0

    return 1.0 if date1 == date2 else 0.0

def exact_similarity(value1, value2):
    value1 = normalize_text(value1)
    value2 = normalize_text(value2)

    if not value1 or not value2:
        return 0.0

    return 1.0 if value1 == value2 else 0.0

def score_pair(a, b, plan):
    field_scores = {}
    total_weighted_score = 0.0
    total_weight = 0.0
    used_methods = []

    for field in plan:
        attribute = field.attribute
        method = field.method
        weight = field.weight

        value1 = a.get(attribute)
        value2 = b.get(attribute)

        # Skip missing or blank values
        if value1 is None or value2 is None:
            continue

        if not str(value1).strip() or not str(value2).strip():
            continue

        # Select the appropriate comparison function
        if method == "phonetic":
            score = phonetic_similarity(value1, value2)

        elif method == "edit_distance":
            score = text_similarity(value1, value2)

        elif method == "normalized_phone":
            score = phone_similarity(value1, value2)

        elif method == "date":
            score = date_similarity(value1, value2)

        elif method == "exact":
            score = exact_similarity(value1, value2)

        else:
            raise ValueError(f"Unsupported comparison method: {method}")

        field_scores[attribute] = score

        total_weighted_score += score * weight
        total_weight += weight

        if method not in used_methods:
            used_methods.append(method)

    # Calculate final confidence
    if total_weight == 0:
        confidence = 0.0
    else:
        confidence = total_weighted_score / total_weight

    algorithm = "+".join(used_methods)

    return MatchResult(
        confidence=confidence,
        algorithm=algorithm,
        field_scores=field_scores
    )