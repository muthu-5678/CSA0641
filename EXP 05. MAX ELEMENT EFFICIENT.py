def findMax(arr):
    if not arr:
        return None
    return max(arr)

# Tests
print(findMax([1, 2, 3, 4, 5]))      # 5
print(findMax([7, 7, 7, 7, 7]))      # 7
print(findMax([-10, 2, 3, -4, 5]))   # 5