#Name : Komalben Suthar

def merge_sort(arr):
    if len(arr) <= 1:
        return arr

    # Split the array and recursively sort each half.
    mid = len(arr) // 2
    left = merge_sort(arr[:mid])
    right = merge_sort(arr[mid:])

    # Merge the two sorted halves.
    return merge(left, right)


def merge(left, right):
    result = []
    i = j = 0

    # Merge in sorted order by advancing the smaller side.
    while i < len(left) and j < len(right):
        if left[i] <= right[j]:
            result.append(left[i])
            i += 1
        else:
            result.append(right[j])
            j += 1

    # Append any remaining elements.
    result.extend(left[i:])
    result.extend(right[j:])
    return result
