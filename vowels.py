def count_vowels(string):
    vowels = "aeiouAEIOU"
    count = 0
    for char in string:
        if char in vowels:
            count += 1
    return count

def count_vowels_lc(string):
    return sum(1 for char in string if char.lower() in "aeiou")

def Alex_Chris(s):
    result = []
    for string in s:
        if count_vowels_lc(string) % 2 == 0:
            result.append("Chris")
        else:
            result.append("Alex")
    return result

count_input = "Hello World"
print("Number of vowels:", count_vowels(count_input))
comprehension_input = "Python Programming"
print("Number of vowels (list comprehension):", count_vowels_lc(comprehension_input))
array = [count_input, comprehension_input, "nthr strng"]
print(Alex_Chris(array))