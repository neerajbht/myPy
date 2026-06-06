from typing import List, Tuple


def best_student(scores: List[Tuple[str, int]]) -> str:
    maxScore = 0
    b_name = ""
    for name, score in scores:
        if score > maxScore:
            maxScore, b_name = score, name

    return b_name


print(best_student([("Alice", 90), ("Bob", 80), ("Charlie", 70)]))
