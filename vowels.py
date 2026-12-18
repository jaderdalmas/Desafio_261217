from typing import List


def count_vowels(string: str) -> int:
    """Count the number of vowels (a, e, i, o, u, A, E, I, O, U) in a string."""
    vowels = "aeiouAEIOU"
    count = 0
    for char in string:
        if char in vowels:
            count += 1
    return count

def count_vowels_lc(string: str) -> int:
    """Count vowels using list comprehension approach."""
    return sum(1 for char in string if char.lower() in "aeiou")

def alex_chris(s: List[str]) -> List[str]:
    """Return ['Chris', 'Alex', ...] based on vowel count parity for each string."""
    result = []
    for string_item in s:
        if count_vowels_lc(string_item) % 2 == 0:
            result.append("Chris")
        else:
            result.append("Alex")
    return result

if __name__ == "__main__":
    count_input = "Hello World"
    print(f"Number of vowels: {count_vowels(count_input)}")
    
    comprehension_input = "Python Programming"
    print(f"Number of vowels (list comprehension): {count_vowels_lc(comprehension_input)}")
    
    array = [count_input, comprehension_input, "qwrtp sdfghjkl zxcvbnm"]
    print(alex_chris(array))