class DynamicArray:

    def __init__(self, capactity: int):
        self.capacity = 2
        self.length = 2
        self.arr = [] * 2

    # Insert n in the last position of the array

    def pushBack(self, n):
        if self.length == self.capacity:
            self.resize()

        self.arr[self.length] = n
        self.length += 1

    def resize(self):
        self.capacity = 2 * self.capacity
        newArr = [0] * self.capacity

        for i in range(len(self.arr)):
            newArr[i] = self.arr[i]

        self.arr = newArr

    # Remove the last element in the array

    def popback(self):
        if self.length > 0:
            self.length -= 1
