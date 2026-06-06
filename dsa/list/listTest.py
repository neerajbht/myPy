from typing import List


def append_elements(arr1: List[int], arr2: List[int]) -> List[int]:
    for element in arr2:
        arr1.append(element)
    return arr1


def pop_n(arr: List[int], n: int) -> List[int]:
    while n > 0 and arr:
        arr.pop()
        n -= 1
    return arr


def insert_at(arr: List[int], index: int, element: int) -> List[int]:
    if index < 0 or index >= len(arr):
        arr.append(element)
    else:
        arr.insert(index, element)
    return arr


def append_elements(arr1: List[int], arr2: List[int]) -> List[int]:
    for item in arr2:
        arr1.append(item)
    return arr1


def remove_elements(arr1: List[int], arr2: List[int]) -> List[int]:

    for item in arr2:
        if item in arr1:
            arr1.remove(item)
    return arr1


# use of comprehension


def create_list_of_odds(n: int) -> List[int]:
    res = [i for i in range(1, n + 1, 2)]
    return res


# do not modify below this line
print(create_list_of_odds(1))
print(create_list_of_odds(5))
print(create_list_of_odds(6))
print(create_list_of_odds(10))


print(remove_elements([1, 2, 3, 4, 5], [2, 4, 6]))
print(remove_elements([1, 2, 3, 4, 5], [2, 3, 4, 5, 5]))
print(remove_elements([1, 7, 2, 3, 4, 5], [6, 7, 8, 2]))

# do not modify below this line
print(append_elements([1, 2, 3], [4, 5, 6]))
print(append_elements([4, 3], [4, 5, 3]))

print(pop_n([1, 2, 3, 4, 5], 2))
print(pop_n([1, 2, 3, 4, 5], 6))
print(pop_n([1, 2, 3, 4, 5], 5))

print(insert_at([1, 2, 3, 4, 5], 2, 6))
print(insert_at([1, 2, 3, 4], 6, 5))
