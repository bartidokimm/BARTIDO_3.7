# Assessment 3.7: Sorting Algorithms
# Name: BARTIDO, KIM JUSTINE S.

# Unsorted array (no duplicate letters)
letters = ['B', 'A', 'R', 'T', 'I', 'D', 'O',
           'K', 'M', 'J', 'U', 'S', 'N', 'E']

print("UNSORTED ARRAY:")
print(letters)

# Bubble Sort
sorted_letters = letters.copy()

n = len(sorted_letters)

for i in range(n):
    for j in range(0, n - i - 1):
        if sorted_letters[j] > sorted_letters[j + 1]:
            sorted_letters[j], sorted_letters[j + 1] = (
                sorted_letters[j + 1], sorted_letters[j]
            )

print("\nSORTED ARRAY:")
print(sorted_letters)
