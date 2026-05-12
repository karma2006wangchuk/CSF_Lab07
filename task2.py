def bubble_sort_trace(arr):
    n = len(arr)
    for i in range(n):
        for j in range(0, n-i-1):
            if arr[j] > arr[j+1]:
                arr[j], arr[j+1] = arr[j+1], arr[j]
        print(f"Pass {i+1}: {arr}")

arr = list(map(int, input("Enter numbers: ").split()))
bubble_sort_trace(arr)