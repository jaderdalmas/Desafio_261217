import re
from collections import Counter

def words(s):
    return [word.lower() for word in re.findall(r'\w+', s, flags=re.I)]

def counter_words(s):
    res = Counter(words(s))
    return sorted(res.items(), key=lambda x: (-x[1], x[0]))

def letters(s):
    return [letter.lower() for letter in re.findall(r'[a-zA-Z]', s, flags=re.I)]

def counter_letters(s):
    res = Counter(letters(s))
    return sorted(res.items(), key=lambda x: (-x[1], x[0]))

line = "Generate random set of strings online in 3 easy steps: (1) Select your string type set (alphanumeric, hex, Base64, words, or custom), (2) Set the length (1-256 characters) and options like special characters or capitalization, (3) Click \"Generate\" to create your random string instantly. Don't think of so hard"
print(counter_words(line)[:5])
print(counter_letters(line)[:5])