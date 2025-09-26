import time

def quick_sort(data, low, high, draw_data, speed):
    if low < high:
        pi = partition(data, low, high, draw_data, speed)
        quick_sort(data, low, pi-1, draw_data, speed)
        quick_sort(data, pi+1, high, draw_data, speed)

def partition(data, low, high, draw_data, speed):
    pivot = data[high]
    i = low - 1
    for j in range(low, high):
        if data[j] < pivot:
            i += 1
            data[i], data[j] = data[j], data[i]
        draw_data(data, ['red' if x==j or x==i else 'blue' for x in range(len(data))])
        time.sleep(speed)
    data[i+1], data[high] = data[high], data[i+1]
    return i+1
