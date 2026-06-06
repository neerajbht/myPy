from dsa.list import ListNode


class AddTowList:

    def addTwoList(l1: ListNode, l2: ListNode) -> ListNode:
        result = ListNode(0)
        tail = result
        carry = 0

        while l1 or l2 or carry > 0:

            num1 = 0
            num2 = 0
            sum = 0

            if l1:
                num1 = l1.val
            if l2:
                num2 = l2.val

            sum = num1 + num2 + carry
            carry = carry // 10
            tempNode = ListNode(sum % 10)
            tail.next = tempNode
            tail = tail.next
            if l1:
                l1 = l1.next
            if l2:
                l2 = l2.next

        return result
