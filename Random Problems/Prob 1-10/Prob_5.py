'''
Count vowels in a word
'''

word = input("Enter any word: ")

vowel = "aeiouAEIOU"

count = 0

for char in word:
    if char in vowel:
        count += 1

print(f"Vowel count: {count}")
