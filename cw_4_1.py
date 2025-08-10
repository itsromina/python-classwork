nested_list = [["apple", "banana", "apple"], ["orange", "banana"], ["grape", "apple", "grape"]]


def my_func(input):
    if input == []:
        return set()

    result = set()
    first = input[0]
    rest = input[1:]
    if isinstance(first, list):
        result |= my_func(first)
    elif isinstance(first, str):
        result.add(first)

    return result | my_func(rest)


print(my_func(nested_list))
