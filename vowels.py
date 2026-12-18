# keep documentation to minimum, naming should self explain the methods
from typing import List, Iterable

VOWELS = frozenset("aeiou")


def count_vowels(string: str) -> int:
    """Count vowels (case-insensitive)."""
    return sum(1 for char in string if char.lower() in VOWELS)


def count_vowels_lc(string: str) -> int:
    """Count vowels using generator expression (case-insensitive)."""
    return sum(char.lower() in VOWELS for char in string)


def alex_chris(string_list: Iterable[str]) -> List[str]:
    """Return names based on vowel count parity: even->Chris, odd->Alex."""
    return ["Chris" if count_vowels_lc(text) % 2 == 0 else "Alex" for text in string_list]


if __name__ == "__main__":
    count_test = "Hello World"
    print(f"Vowels in '{count_test}': {count_vowels(count_test)}")
    
    lc_test = "Python Programming"
    print(f"Vowels in '{lc_test}': {count_vowels_lc(lc_test)}")
    
    names_test = [count_test, lc_test, "qwrtp sdfghjkl zxcvbnm"]
    print(f"Alex/Chris names: {alex_chris(names_test)}")