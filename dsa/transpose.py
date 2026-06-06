arr = [[1, 2, 4], [3, 5, 7], [6, 8, 9]]


def transpose(arr):
    rows = len(arr)
    cols = len(arr[0])
    trans = [row[:] for row in arr]
    for row in range(rows):
        for col in range(cols):
            trans[col][row] = arr[row][col]

    print(trans)


print(f"oringnal arr", arr)

print(f"transpose arr")


transpose(arr)
