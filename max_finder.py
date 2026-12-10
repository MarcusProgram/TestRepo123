def find_max(numbers):
    if not numbers:
        raise ValueError("Список пуст")
    max_value = numbers[0]
    for num in numbers[1:]:
        if num > max_value:
            max_value = num
    return max_value


def find_max_in_lists(lists):
    result = []
    for sublist in lists:
        current_max = find_max(sublist)
        result.append(current_max)
    return result


data = [[1, 2, 3], [4, 5, 6], [7, 8, 9]]
print(find_max_in_lists(data))
