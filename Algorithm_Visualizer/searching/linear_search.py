import time

def linear_search(data, target, draw_data, speed):
    for i in range(len(data)):
        draw_data(data, ['red' if x==i else 'blue' for x in range(len(data))])
        time.sleep(speed)
        if data[i] == target:
            draw_data(data, ['green' if x==i else 'blue' for x in range(len(data))])
            return i
    return -1
