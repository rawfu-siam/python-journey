'''
Write a Python program that takes a list of messy words, cleans off any extra spaces, 
converts them to lowercase, and builds a new list containing only the words that have 
more than 4 letters.

raw_words = ["  Apple ", "cat", "BANANA  ", " dog", "Elephant", "  hi  "]

Expected Output ['apple', 'banana', 'elephant']

'''

raw_words = ["  Apple ", "cat", "BANANA  ", " dog", "Elephant", "  hi  "]

big_words = []

for word in raw_words:
    cleaned = word.strip().lower()

    if len(cleaned) > 4:
        big_words.append(cleaned)

print(big_words)
