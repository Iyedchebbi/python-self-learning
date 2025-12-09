numbers = [1,1,1,5,3,3]
for i in numbers:
    if numbers.count(i) > 1:
        numbers.remove(i)
print(numbers)  # Output may not be as expected due to modifying the list while iterating over it.


# numbers = [1,1,1,5,3,3]
# unique_numbers = []
# for i in numbers:
#     if i not in unique_numbers:
#         unique_numbers.append(i)
# print(unique_numbers)  # Correctly outputs: [1, 5, 3]