class QuickSort:

    def sort(self, arr) -> None:

        qSort(arr, 0, len(arr) - 1)

    def exch(self, arr, i, j):
        temp = arr[i]
        arr[i] = arr[j]
        arr[j] = temp

    def less(self, i, j):
        return i < j

    ## dual pivot
    def qSort(self, arr, lo, hi) -> None:

        if lo >= hi:
            return
        # 1
        if self.less(arr[hi], arr[lo]):
            self.exec(arr, hi, lo)
        # 2
        lt = lo + 1
        gt = hi - 1
        i = lo + 1

        ##3
        while i <= gt:
            if self.less(arr[i], arr[lo]):
                self.exch(arr, lt, i)
                lt += 1
                i += 1
            elif self.less(arr[hi], arr[i]):
                self.exch(arr, i, gt)
                gt -= 1
            else:
                i += 1
        # 4

        lo -= 1

        self.exch(arr, lo, lt)
        gt += 1
        self.exch(arr, hi, gt)
        # 5

        ## recursively sort three subarrays
        self.sor(arr, lo, lt - 1)
        if less(arr[lt], arr[gt]):
            self.sort(arr, lt + 1, gt - 1)
        self.sort(arr, gt + 1, hi)
