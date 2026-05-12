def bubble_sort(arr):
    n = len(arr)
    for i in range(n):
        for j in range(0, n-i-1):
            if arr[j] > arr[j+1]:
                arr[j], arr[j+1] = arr[j+1], arr[j]

# User Input
arr = list(map(int, input("Enter numbers: ").split()))

print("Original List:", arr)
bubble_sort(arr)
print("Sorted List:", arr)