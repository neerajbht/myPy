class Insertion:

    def sort(self, arr):
        for i in range(len(arr)):
            j = i - 1
            while j >= 0 and arr[j] > arr[j + 1]:
                temp = arr[j + 1]
                arr[j + 1] = arr[j]
                arr[j] = temp
                j -= 1
        return arr

    ##efficient replaces manual swaps in above
    def sortE(self, arr):
        for i in range(1, len(arr)):  ## start from 1
            j = i - 1
            key = arr[i]  ## 0th position is assumed then one we swap with

            while j >= 0 and arr[j + 1] < arr[j]:
                ## shift varraibles to right
                arr[j + 1] = arr[j]
                ##position of key moves leftward
                j -= 1
            ## now move key to position
            arr[j + 1] = key


"""
for i in range(1, len(arr)):
        key = arr[i]
        j = i - 1
        
        # Compare key with each element on the left until a smaller element is found
        # or we reach the beginning of the list
        while j >= 0 and key < arr[j]:
            arr[j + 1] = arr[j]  # Shift element to the right
            j -= 1
            
        # Place the key at its correct position
        arr[j + 1] = key
"""
