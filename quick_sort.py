#Name : Komalben Suthar

def quick_sort(arr):
    if len(arr) <= 1:
        return arr

    # Choose middle element as pivot for balanced partitions on average.
    pivot = arr[len(arr) // 2]
    # Partition into three groups to avoid repeated pivot comparisons.
    left = [x for x in arr if x < pivot]
    middle = [x for x in arr if x == pivot]
    right = [x for x in arr if x > pivot]

    # Recursively sort partitions and concatenate.
    return quick_sort(left) + middle + quick_sort(right)
