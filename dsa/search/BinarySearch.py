class BinarySearch:

    def search(self, data, target) -> int:

        l = 0
        r = len(data) - 1

        while l <= r:
            mid = l + (r - l) // 2
            if target == data[mid]:
                return mid
            elif target > data[mid]:
                l = mid + 1
            else:
                h = mid - 1

        return -1
