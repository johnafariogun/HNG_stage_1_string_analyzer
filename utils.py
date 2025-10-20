from hashlib import sha256
from collections import Counter

def analyze_string(value: str):
    length = len(value)
    normalized = value.lower().replace(" ", "")
    is_palindrome = normalized == normalized[::-1]
    unique_chars = len(set(value))
    words = value.split()
    word_count = len(words)
    hash_val = sha256(value.encode()).hexdigest()
    freq_map = dict(Counter(value))

    return {
        "length": length,
        "is_palindrome": is_palindrome,
        "unique_characters": unique_chars,
        "word_count": word_count,
        "sha256_hash": hash_val,
        "character_frequency_map": freq_map
    }

import re

def parse_natural_language_query(query: str) -> dict:
    """
    Parse a natural language query into structured filters.
    Supports:
      - "all single word palindromic strings"
      - "strings longer than 10 characters"
      - "palindromic strings that contain the first vowel"
      - "strings containing the letter z"
    """
    original_query = query.lower().strip()
    parsed_filters = {}


    if "single word" in original_query or "one word" in original_query:
        parsed_filters["word_count"] = 1


    if "palindromic" in original_query or "palindrome" in original_query:
        parsed_filters["is_palindrome"] = True

    match_longer = re.search(r"longer than (\d+)", original_query)
    if match_longer:
        parsed_filters["min_length"] = int(match_longer.group(1)) + 1

    match_shorter = re.search(r"shorter than (\d+)", original_query)
    if match_shorter:
        parsed_filters["max_length"] = int(match_shorter.group(1)) + 1

    if "containing the letter" in query or "contains the letter" in query:
        match = re.search(r"letter (\w)", query)
        if match:
            parsed_filters["contains_character"] = match.group(1)

    vowel_map = {
        "first": "a",
        "second": "e",
        "third": "i",
        "fourth": "o",
        "fifth": "u",
    }
    for ordinal, vowel in vowel_map.items():
        if f"{ordinal} vowel" in query:
            parsed_filters["contains_character"] = vowel
            break

    return {
        "original": query,
        "parsed_filters": parsed_filters
    }
