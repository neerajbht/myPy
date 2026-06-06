class ListNode:
    def __init__(self, val, next, prev):
        self.val = val
        self.next = next
        self.prev = prev


class MyLinkedList:
    def __init__(self):
        self.head = ListNode(0)
        self.tail = self.head
        self.head.next = self.tail
        self.tail.prev = self.head
        self.size = 0

    def getPrev(self, index: int) -> ListNode:
        if index <= self.size // 2:
            ## we can nvigate from top
            temp = head
            for _ in range(index):
                temp = temp.next
        else:
            temp = tail
            for _ in range(self.size - index + 1):
                tem = temp.prev
        return temp

    def get(self, index: int) -> int:

        if index >= self.size:
            return -1
        return self.getPrev(index)
    
    
    def  addAtIndex(self,index:int, val:int,) ->None:
            if index > self.size:
                return
            
            newNode= ListNode(val)
            prevNode= self.getPrev(index)
            nextNode= prev.next

            prevNode.next = newNode
            newNode.prev =prevNode
            newNode.next= nextNode

            nextNode.prev= newNode
            self.size +=1


    def deleteAtIndex( self, index:int) ->None:

        if index >= self.size:
            return         
        
        prevNode = self.getPrev(index)
        curNode = prevNode.next
        nextNode= curNode.next
        prevNode.next = nextNode
        nextNode.prev = prevNode
        self.size =-1








    
    def addFirst(self, data:int) -> None:

