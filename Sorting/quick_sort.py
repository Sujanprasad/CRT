l = [13, 10, 45, 15, 18, 7, 14]
print(l)


def quick_sort(values):
    if len(values) < 2:
        return values

    stack = [(0, len(values) - 1)]

    while stack:
        low, high = stack.pop()

        if low < high:
            pivot_index = partition(values, low, high)

            if pivot_index - 1 > low:
                stack.append((low, pivot_index - 1))
            if pivot_index + 1 < high:
                stack.append((pivot_index + 1, high))

    return values


def partition(values, low, high):
    pivot = values[high]
    i = low - 1

    for j in range(low, high):
        if values[j] <= pivot:
            i += 1
            values[i], values[j] = values[j], values[i]

    values[i + 1], values[high] = values[high], values[i + 1]
    return i + 1


l = quick_sort(l)
print(l)