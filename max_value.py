def find_max_value(numbers):
    if not numbers:
        return None
    
    max_value = numbers[0]
    
    for num in numbers[1:]:
        if num > max_value:
            max_value = num
    
    return max_value

numbers = [10, 25, 3, 99, 56, 78]

result = find_max_value(numbers)

if result is not None:
    print("Maximum value in the list is:", result)
else:
    print("The list is empty.")