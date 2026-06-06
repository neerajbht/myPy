nums = [2, 7, 9, 9]
target = 9


def two_sum(arr, target):
    i, j = 0, len(arr) - 1
    while i < j:
        sum = arr[i] + arr[j]
        if sum == target:
            return [i + 1, j + 1]
        elif sum < target:
            i += 1
        else:
            j -= 1
    return []


result = two_sum(nums, 9)
for i in result:
    print(i)
