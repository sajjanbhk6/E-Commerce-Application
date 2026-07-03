def merge_sort(arr):
    """Sort an array using the merge sort algorithm (divide-and-conquer)."""
    if len(arr) <= 1:
        return arr

    mid = len(arr) // 2
    left = merge_sort(arr[:mid])
    right = merge_sort(arr[mid:])

    return merge(left, right)


def merge(left, right):
    """Merge two sorted arrays into one sorted array."""
    result = []
    i = j = 0

    while i < len(left) and j < len(right):
        if left[i] <= right[j]:
            result.append(left[i])
            i += 1
        else:
            result.append(right[j])
            j += 1

    # Append any remaining elements
    result.extend(left[i:])
    result.extend(right[j:])

    return result


if __name__ == "__main__":
    original = [4, 9, 18, 2, 4, 1]
    print(f"Original array: {original}")
    sorted_array = merge_sort(original)
    print(f"Sorted array:   {sorted_array}")
