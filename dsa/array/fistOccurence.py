from typing import List, Dict


def firstOccurence(nums: List[int], key: int) -> int:

    for i, num in enumerate(nums):
        if num == key:
            return i
    return -1


def distanceFirstSecondOccurence(nums: List[int], key: int) -> int:
    pos = -1
    for i, num in enumerate(nums):
        if num == key:
            if pos == -1:
                pos = i
            else:
                return i - pos
    return pos


## zio
def group_names_and_scores(names: List[str], scores: List[int]) -> Dict[str, int]:
    g = {}
    for name, score in zip(names, scores):
        g[name] = score
    return g


def is_arr_valid(names: List[str], max_length: int) -> bool:

    return 0 < len(names) <= max_length


def disallow_negatives(num: int) -> int:

    return max(0, num)


print(disallow_negatives(-2))


# do not modify below this line
print(is_arr_valid(["Alice", "Bob", "Charlie"], 3))


print(firstOccurence([1, 2, 3, 4, 5, 6, 7, 8, 9], 7))

print(distanceFirstSecondOccurence([1, 2, 7, 4, 5, 6, 7, 8, 9], 7))
print(distanceFirstSecondOccurence([2, 7, 7, 7, 8], 7))
print(distanceFirstSecondOccurence([7, 4, 8, 4, 2, 7], 7))


print(group_names_and_scores(["Alice", "Bob", "Charlie"], [90, 80, 70]))
