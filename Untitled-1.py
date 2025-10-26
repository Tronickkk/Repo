def count_occurrences(lst, value):
    count = 0
    for item in lst:
        if item == value:
            count += 1
    return count

numbers = [1, 2, 3, 4, 2, 2, 1, 2, 3, 2, 6]
print(count_occurrences(numbers, 2))