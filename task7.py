import time

def bubble_sort(arr):
    comp = swap = 0
    n = len(arr)
    for i in range(n):
        for j in range(0, n-i-1):
            comp += 1
            if arr[j] > arr[j+1]:
                arr[j], arr[j+1] = arr[j+1], arr[j]
                swap += 1
    return comp, swap

def insertion_sort(arr):
    comp = swap = 0
    for i in range(1, len(arr)):
        key = arr[i]
        j = i - 1
        while j >= 0:
            comp += 1
            if key < arr[j]:
                arr[j+1] = arr[j]
                swap += 1
                j -= 1
            else:
                break
        arr[j+1] = key
    return comp, swap

def quick_sort(arr):
    if len(arr) <= 1:
        return arr, 0
    pivot = arr[0]
    left = []
    right = []
    comp = 0

    for x in arr[1:]:
        comp += 1
        if x <= pivot:
            left.append(x)
        else:
            right.append(x)

    l_sorted, l_comp = quick_sort(left)
    r_sorted, r_comp = quick_sort(right)

    return l_sorted + [pivot] + r_sorted, comp + l_comp + r_comp

def merge_sort(arr):
    if len(arr) <= 1:
        return arr, 0

    mid = len(arr)//2
    left, c1 = merge_sort(arr[:mid])
    right, c2 = merge_sort(arr[mid:])

    i = j = 0
    merged = []
    comp = c1 + c2

    while i < len(left) and j < len(right):
        comp += 1
        if left[i] < right[j]:
            merged.append(left[i])
            i += 1
        else:
            merged.append(right[j])
            j += 1

    merged += left[i:]
    merged += right[j:]

    return merged, comp

# Input
data = list(map(int, input("Enter numbers: ").split()))

# Bubble
arr = data.copy()
start = time.time()
comp_b, swap_b = bubble_sort(arr)
time_b = time.time() - start

# Insertion
arr = data.copy()
start = time.time()
comp_i, swap_i = insertion_sort(arr)
time_i = time.time() - start

# Quick
start = time.time()
sorted_q, comp_q = quick_sort(data.copy())
time_q = time.time() - start

# Merge
start = time.time()
sorted_m, comp_m = merge_sort(data.copy())
time_m = time.time() - start

# Output Table
print("\nAlgorithm Comparison")
print("Algorithm\tComparisons\tSwaps\tTime")
print(f"Bubble\t\t{comp_b}\t\t{swap_b}\t{time_b:.6f}")
print(f"Insertion\t{comp_i}\t\t{swap_i}\t{time_i:.6f}")
print(f"Quick\t\t{comp_q}\t\t-\t{time_q:.6f}")
print(f"Merge\t\t{comp_m}\t\t-\t{time_m:.6f}")