from collections import Counter
from typing import Counter as CounterType


nums = [1, 2, 4, 3, 2, 1]

counter = Counter(nums)

print(counter)  # Counter({1: 2, 2: 2, 4: 1, 3: 1})

counter[100] += 1  # No error, even though 100 is not a key
print(counter)  # Counter({1: 2, 2: 2, 4: 1, 3: 1, 100: 1})


def count_chars(s1: str, s2: str) -> CounterType:
    counter = Counter(s1)
    counter.update(s2)
    return counter


from typing import Dict, List, Tuple


def get_dict_items(age_dict: Dict[str, int]) -> List[Tuple[str, int]]:
    res = []
    for k, v in age_dict.items():
        res.append((k, v))

    return res


print(get_dict_items({"Alice": 25, "Bob": 30, "Charlie": 35}))
