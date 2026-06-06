from collections import deque, Counter
from typing import List


class StudentSandwich:

    def countStudentsQ(self, students: List[int], sandwiches: List[int]) -> int:
        n = len(students)
        q = deque(students)
        res = n

        for sandwich in sandwiches:
            cnt = 0
            while cnt < n and q[0] != sandwich:
                cur = q.popleft()
                q.append(cur)
                cnt += 1

            if q[0] == sandwich:
                q.popleft()
                res -= 1
            else:
                break

        return res

    def countStudentsQFQ(self, students: List[int], sandwiches: List[int]) -> int:
        res = len(students)
        cnt = Counter(students)  ## does frecount

        for s in sandwiches:
            if cnt[s] > 0:
                res -= 1
            else:
                break

        return res
