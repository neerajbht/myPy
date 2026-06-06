import copy


class MergeX:
    CUTOFF = 7  # Optimization: Switch to insertion sort for small chunks

    @staticmethod
    def sort(a):
        # We need a clone of the original to act as the auxiliary/source buffer
        aux = copy.copy(a)
        # In Python, we pass the lists and they are modified in-place
        MergeX._sort(aux, a, 0, len(a) - 1)

    @staticmethod
    def _sort(src, dst, lo, hi):
        # Optimization: Small array cutoff to Insertion Sort
        if hi <= lo + MergeX.CUTOFF:
            MergeX._insertion_sort(dst, lo, hi)
            return

        mid = lo + (hi - lo) // 2

        # Recursively sort, but SWAP src and dst to avoid copying
        # dst becomes the source, and src becomes the destination
        #
        # The "Ping-Pong" Swap: Notice the call _sort(dst, src, lo, mid).   we swap the arguments.
        #  This ensures that when the recursion hits the _merge step, the data it needs is already sitting in the src list.
        # #
        MergeX._sort(dst, src, lo, mid)
        MergeX._sort(dst, src, mid + 1, hi)

        # Optimization: If the two halves are already in order,
        # just copy them to the destination.
        if not (src[mid + 1] < src[mid]):
            dst[lo : hi + 1] = src[lo : hi + 1]
            return

        MergeX._merge(src, dst, lo, mid, hi)

    @staticmethod
    def _merge(src, dst, lo, mid, hi):
        i = lo
        j = mid + 1

        for k in range(lo, hi + 1):
            if i > mid:
                dst[k] = src[j]
                j += 1
            elif j > hi:
                dst[k] = src[i]
                i += 1
            elif src[j] < src[i]:  # Comparison check
                dst[k] = src[j]
                j += 1
            else:
                dst[k] = src[i]
                i += 1

    @staticmethod
    def _insertion_sort(a, lo, hi):
        for i in range(lo, hi + 1):
            j = i
            while j > lo and a[j] < a[j - 1]:
                a[j], a[j - 1] = a[j - 1], a[j]  # Pythonic swap
                j -= 1


# --- Test the implementation ---
if __name__ == "__main__":
    data = [4, 4, 3, 1, 6, 2, 8, 10, 0, 5]
    print(f"Before sort: {data}")
    MergeX.sort(data)
    print(f"After sort:  {data}")
