from dsa import ListNode


class LinkedList:

    def __init__(self):
        self.head = ListNode(-1)
        self.tail = head

    def insertEnd(self, val: int) -> None:
        self.tail.next = ListNode(val)
        self.tail = self.tail.next

    ## review this
    def removeEnd(self) -> None:
        t = self.head
        while t.next is not None:
            if t.next.val == self.tail.val and t.next.next is None:
                ## this is second last node
                t.next = None
                tail = t

    def removeIndex(self, index: int) -> None:
        i = 0
        curr = self.head
        while i < index and curr:
            i += 1
            curr = curr.next
        # remove node ahead of cur
        if curr and curr.next:  ## is not last node
            if curr.next == self.tail:
                self.tail = curr
            curr.next = curr.next.next
