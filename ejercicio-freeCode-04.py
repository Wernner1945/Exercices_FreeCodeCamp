from collections import deque

def shift_array(arr, n):

    cola = deque(i for i in arr)
    if n > 0:
        for i in range(n):
            cola.rotate(-1)
    else:
        for i in range(abs(n)):
            cola.rotate()

    return list(i for i in cola)

print(shift_array([1,2,3], 1))