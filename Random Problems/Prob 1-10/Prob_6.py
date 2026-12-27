'''
Write a Python program that takes a list of numbers and calculates the sum of 
only the even numbers in that list.

numbers = [12, 7, 25, 4, 18, 9, 10]

expected output = 44
'''

numbers = [12, 7, 25, 4, 18, 9, 10]

sum_evenA = 0

for x in numbers:
    if x % 2 == 0:
        sum_evenA += x

sum_evenB = sum(x for x in numbers if x % 2 == 0)

print(f"Required sum of even numbers: {sum_evenA}")

print(f"Required sum of even numbers: {sum_evenB}")
