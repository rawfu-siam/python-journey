'''
3. Find the largest item in a list
[14, 82, 3, 99, 45]
'''
numbers = [14, 82, 3, 99, 45]

largestA = max(numbers)

print(largestA)

# Alternative method

largestB = numbers[0]

for num in numbers:
    if num > largestB:
        largestB = num

print(largestB)
