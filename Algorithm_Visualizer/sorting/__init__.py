import time

def binary_search(data, target, draw_data, speed):
    left = 0
    right = len(data) - 1
    while left <= right:
        mid = (left + right) // 2
        draw_data(data, ['red' if x==mid else 'blue' for x in range(len(data))])
        time.sleep(speed)
        if data[mid] == target:
            draw_data(data, ['green' if x==mid else 'blue' for x in range(len(data))])
            return mid
        elif data[mid] < target:
            left = mid + 1
        else:
            right = mid - 1
    return -1
