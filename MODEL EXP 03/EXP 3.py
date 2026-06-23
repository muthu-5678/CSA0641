def quickSort(arr):
    if len(arr) <= 1:
        return arr

    pivot = arr[len(arr) // 2]

    left = [x for x in arr if x < pivot]
    middle = [x for x in arr if x == pivot]
    right = [x for x in arr if x > pivot]

    print("\nPivot =", pivot)
    print("Left =", left)
    print("Middle =", middle)
    print("Right =", right)

    return quickSort(left) + middle + quickSort(right)

n = int(input("Enter number of elements: "))
arr = list(map(int, input("Enter elements: ").split()))

print("\nPartition Steps:")
sorted_arr = quickSort(arr)

print("\nSorted Array:", sorted_arr)