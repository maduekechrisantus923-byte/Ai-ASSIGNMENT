#Question Number 3: Vowels Count and Calculation
my_name = "Chrisantus Madueke"
mothers_name = "Miracle Madueke"
street = "No 2 ahuama"

combined = (my_name + mothers_name + street).replace(" ", "")

total_chars = len(combined)
unique_letters = set(combined.lower())

vowels = {"a", "e", "i", "o", "u"}
vowel_count = sum(1 for ch in combined.lower() if ch in vowels)
vowel_percentage = (vowel_count / total_chars) * 100

letter_counts = {}
for ch in combined.lower():
    letter_counts[ch] = letter_counts.get(ch, 0) + 1

most_repeated = max(letter_counts, key=letter_counts.get)
has_all_vowels = vowels.issubset(unique_letters)

print("VOWEL DNA REPORT")
print(f"Combined string      : {combined}")
print(f"Total characters     : {total_chars}")
print(f"Unique letters       : {sorted(unique_letters)}")
print(f"Vowel percentage     : {vowel_percentage:.2f}%")
print(f"Most repeated letter : '{most_repeated}' ({letter_counts[most_repeated]} times)")
print(f"Contains all vowels  : {has_all_vowels}")

print()