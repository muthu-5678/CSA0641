def findKthPositive(arr, k):
    current = 1
    i = 0

    while k > 0:
        if i < len(arr) and arr[i] == current:
            i += 1
        else:
            k -= 1
            if k == 0:
                return current

        current += 1

n = int(input("Enter number of elements: "))
arr = list(map(int, input("Enter sorted array elements: ").split()))
k = int(input("Enter k: "))

print("K-th Missing Positive Number:", findKthPositive(arr, k))