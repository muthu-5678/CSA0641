def sumCounts(nums):
    n = len(nums)
    total = 0

    for i in range(n):
        distinct = set()

        for j in range(i, n):
            distinct.add(nums[j])
            count = len(distinct)
            total += count * count

    return total

n = int(input("Enter number of elements: "))
arr = list(map(int, input("Enter elements: ").split()))

print("Sum of Squares:", sumCounts(arr))