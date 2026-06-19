def merge_inplace(arr, left, mid, right):
    left_part = arr[left:mid + 1]
    right_part = arr[mid + 1:right + 1]
    i = j = 0
    k = left

    while i < len(left_part) and j < len(right_part):
        if left_part[i] <= right_part[j]:
            arr[k] = left_part[i]
            i += 1
        else:
            arr[k] = right_part[j]
            j += 1
        k += 1

    while i < len(left_part):
        arr[k] = left_part[i]
        i += 1
        k += 1

    while j < len(right_part):
        arr[k] = right_part[j]
        j += 1
        k += 1


def merge_sort_inplace(arr, left_index, right_index):
    if left_index >= right_index:
        return

    mid = (left_index + right_index) // 2
    merge_sort_inplace(arr, left_index, mid)
    merge_sort_inplace(arr, mid + 1, right_index)
    merge_inplace(arr, left_index, mid, right_index)


arr = [2, 3, 6, 1, 8, 4, 7, 5]
merge_sort_inplace(arr, 0, len(arr) - 1)
print(f"отсортировано in-place: {arr}")
