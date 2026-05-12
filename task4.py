def insertion_sort_trace(arr):
    for i in range(1, len(arr)):
        key = arr[i]
        j = i - 1
        while j >= 0 and key < arr[j]:
            arr[j+1] = arr[j]
            j -= 1
        arr[j+1] = key
        print(f"Pass {i}: {arr}")

arr = list(map(int, input("Enter numbers: ").split()))
insertion_sort_trace(arr)
