import time

def merge_sort(data, left, right, draw_data, speed):
    if left < right:
        mid = (left + right) // 2
        merge_sort(data, left, mid, draw_data, speed)
        merge_sort(data, mid+1, right, draw_data, speed)
        merge(data, left, mid, right, draw_data, speed)

def merge(data, left, mid, right, draw_data, speed):
    L = data[left:mid+1]
    R = data[mid+1:right+1]
    i = j = 0
    k = left
    while i < len(L) and j < len(R):
        if L[i] <= R[j]:
            data[k] = L[i]
            i += 1
        else:
            data[k] = R[j]
            j += 1
        draw_data(data, ['green' if x>=left and x<=right else 'blue' for x in range(len(data))])
        time.sleep(speed)
        k += 1
    while i < len(L):
        data[k] = L[i]
        i += 1; k += 1
    while j < len(R):
        data[k] = R[j]
        j += 1; k += 1
