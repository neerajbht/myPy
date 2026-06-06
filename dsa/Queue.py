class ListNode:
    def __init__(self, val):
        self.val = val
        self.next = None


class Queue:
    def __init__(self, val):
        self.next = self.prev = None

    def enqueue(self, val):
        newNode = ListNode(val)

        if self.next:
            self.next.next = newNode
        else:
            self.prev = self.next = newNode

    def dequeue(self):
        if not self.prev:
            return None
        val = self.prev.val
        self.prev = self.prev.next
        if not self.next:
            self.next = None
        return val
