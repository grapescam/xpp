def sum_digits(n):
    return sum(int(d) for d in str(abs(n)))


def merge_digit(left, right):
    result = []
    i = j = 0

    while i < len(left) and j < len(right):
        if sum_digits(left[i]) <= sum_digits(right[j]):
            result.append(left[i])
            i += 1
        else:
            result.append(right[j])
            j += 1

    result.extend(left[i:])
    result.extend(right[j:])
    return result


def merge_sort_digit_sum(arr):
    if len(arr) <= 1:
        return arr[:]

    mid = len(arr) // 2
    left = merge_sort_digit_sum(arr[:mid])
    right = merge_sort_digit_sum(arr[mid:])
    return merge_digit(left, right)


arr = [105, 22, 1001, 45, 12]
print(f"отсортировано по сумме цифр: {merge_sort_digit_sum(arr)}")
