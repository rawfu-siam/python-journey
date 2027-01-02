'''
Write a Python program that takes a sentence, splits it into individual words, and 
creates a dictionary that counts how many times each word appears 
(ignoring uppercase/lowercase differences).

sentence = "Python is fun and Python is easy to learn"

expected output {'python': 2, 'is': 2, 'fun': 1, 'and': 1, 'easy': 1, 'to': 1, 'learn': 1}

'''

sentence = "Python is fun and Python is easy to learn"

counts = {}

for words in sentence.lower().split():
    if words in counts:
        counts[words] += 1
    else:
        counts[words] = 1
print(counts)
