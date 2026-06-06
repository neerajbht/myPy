from collections import deque
from typing import List, Deque

# rotate list using deque
## left rotate
def left_rotate(arr:List[int] ,int k) ->Deque[int]:
    dq=deque(arr)

    for i in range(k):
        dq.append(dq.popleft())

    return dq    



def right_rotate(arr: List[int], k: int) -> Deque[int]:
    res= deque(arr)
    for i in range(k):
        res.appendleft(res.pop())
    return res    

print(left_rotate([1, 2, 3, 4, 5], 0))
print(left_rotate([1, 2, 3, 4, 5], 1))
print(left_rotate([1, 2, 3, 4, 5], 2))
print(left_rotate([1, 2, 3, 4, 5], 3))
print(left_rotate([1, 2, 3, 4, 5], 4))
print(left_rotate([1, 2, 3, 4, 5], 5))


def rotate_right(arr: List[int], k: int) -> Deque[int]:
    res= deque(arr)
    for i in range(k):
        res.appendleft(res.pop())
    return res    


# do not modify below this line
print(rotate_right([1, 2, 3, 4, 5], 0))
print(rotate_right([1, 2, 3, 4, 5], 1))
print(rotate_right([1, 2, 3, 4, 5], 2))
print(rotate_right([1, 2, 3, 4, 5], 3))
print(rotate_right([1, 2, 3, 4, 5], 4))
print(rotate_right([1, 2, 3, 4, 5], 5))



