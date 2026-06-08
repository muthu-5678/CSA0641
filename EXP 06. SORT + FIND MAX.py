def processList(arr):
    if not arr:
        return None

    arr.sort()  # Timsort
    return arr[-1]

# Tests
print(processList([]))               # None
print(processList([5]))              # 5
print(processList([3, 3, 3, 3, 3])) # 3