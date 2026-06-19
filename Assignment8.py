#Exercise 8: The Vowel DNA Test
full_name = "Anointing Elijah"
mother_name = "Mary Elijah"
street_name = "Independence Road"

combined = full_name + mother_name + street_name

# Remove spaces
combined = combined.replace(" ", "").lower()

# Total characters
total_characters = len(combined)

# Unique letters
unique_letters = set(combined)

# Count vowels
vowels = "aeiou"
vowel_count = 0

for letter in combined:
    if letter in vowels:
        vowel_count += 1

vowel_percentage = (vowel_count / total_characters) * 100

# Most repeated letter
most_repeated = ""
highest_count = 0

for letter in unique_letters:

    count = combined.count(letter)

    if count > highest_count:
        highest_count = count
        most_repeated = letter

# Check all vowels
contains_all_vowels = True

for vowel in vowels:

    if vowel not in combined:
        contains_all_vowels = False

print("Total Characters:", total_characters)

print("\nUnique Letters:")
print(unique_letters)

print("\nVowel Percentage:")
print(round(vowel_percentage, 2), "%")

print("\nMost Repeated Letter:")
print(most_repeated)

print("\nContains All 5 Vowels:")
print(contains_all_vowels)