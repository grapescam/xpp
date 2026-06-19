def merge_count(left, right):
    result = []
    inversions = []
    i = j = 0

    while i < len(left) and j < len(right):
        if left[i] <= right[j]:
            result.append(left[i])
            i += 1
        else:
            for k in range(i, len(left)):
                inversions.append((left[k], right[j]))
            result.append(right[j])
            j += 1

    result.extend(left[i:])
    result.extend(right[j:])
    return result, inversions


def merge_sort_inversions(arr):
    if len(arr) <= 1:
        return arr[:], []

    mid = len(arr) // 2
    left, left_inv = merge_sort_inversions(arr[:mid])
    right, right_inv = merge_sort_inversions(arr[mid:])
    merged, split_inv = merge_count(left, right)
    return merged, left_inv + right_inv + split_inv


arr = [2, 4, 1, 3, 5]
sorted_arr, inversions = merge_sort_inversions(arr)
print(f"отсортировано: {sorted_arr}")
print(f"инверсий: {len(inversions)}: {inversions}")
