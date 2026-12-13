def bubble_sort(values):
    """Return a sorted copy of a list using bubble sort.

    Args:
        values: The values to sort in ascending order.

    Returns:
        A new list containing the values in ascending order.
    """
    values = values.copy()

    for i in range(len(values) - 1):
        swapped = False

        for j in range(len(values) - i - 1):
            if values[j] > values[j + 1]:
                values[j], values[j + 1] = values[j + 1], values[j]
                swapped = True

        if not swapped:
            break

    return values


def sum_of_squares(numbers):
    """Return the sum of the squares of the provided numbers.

    Args:
        numbers: An iterable of numbers.

    Returns:
        The sum of each number multiplied by itself.
    """
    return sum(number * number for number in numbers)


if __name__ == "__main__":
    numbers = [64, 34, 25, 12, 22, 11, 90]
    print(bubble_sort(numbers))
