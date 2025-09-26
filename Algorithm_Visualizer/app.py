import tkinter as tk
import random
import time
from sorting.bubble_sort import bubble_sort
from sorting.merge_sort import merge_sort
from sorting.quick_sort import quick_sort
from searching.linear_search import linear_search
from searching.binary_search import binary_search

# Draw function
def draw_data(data, colorArray):
    canvas.delete("all")
    c_height = 380
    c_width = 600
    x_width = c_width / (len(data) + 1)
    offset = 30
    spacing = 10
    normalized_data = [i / max(data) for i in data]

    for i, height in enumerate(normalized_data):
        x0 = i * x_width + offset + spacing
        y0 = c_height - height * 340
        x1 = (i + 1) * x_width + offset
        y1 = c_height
        canvas.create_rectangle(x0, y0, x1, y1, fill=colorArray[i])
        canvas.create_text(x0+2, y0, anchor=tk.SW, text=str(data[i]))

    root.update_idletasks()

# Start algorithm
def start_algorithm():
    global data
    selected_alg = alg_menu.get()
    speed_val = speed_slider.get()
    
    if selected_alg == "Bubble Sort":
        bubble_sort(data, draw_data, speed_val)
    elif selected_alg == "Merge Sort":
        merge_sort(data, 0, len(data)-1, draw_data, speed_val)
    elif selected_alg == "Quick Sort":
        quick_sort(data, 0, len(data)-1, draw_data, speed_val)
    elif selected_alg == "Linear Search":
        target = int(target_entry.get())
        linear_search(data, target, draw_data, speed_val)
    elif selected_alg == "Binary Search":
        data.sort()
        draw_data(data, ['blue' for x in range(len(data))])
        target = int(target_entry.get())
        binary_search(data, target, draw_data, speed_val)

# Generate new array
def generate_array():
    global data
    size = int(size_entry.get())
    data = [random.randint(1, 100) for _ in range(size)]
    draw_data(data, ['blue' for x in range(len(data))])

# Tkinter UI
root = tk.Tk()
root.title("Algorithm Visualizer")
root.config(bg="black")
root.geometry("900x600")

canvas = tk.Canvas(root, width=600, height=380, bg="white")
canvas.grid(row=1, column=0, padx=10, pady=5, columnspan=5)

data = [random.randint(1, 100) for _ in range(25)]
draw_data(data, ['blue' for x in range(len(data))])

# Controls
tk.Label(root, text="Algorithm:", bg="black", fg="white").grid(row=2, column=0, padx=5, pady=5)
alg_menu = tk.StringVar()
alg_dropdown = tk.OptionMenu(root, alg_menu, "Bubble Sort", "Merge Sort", "Quick Sort", "Linear Search", "Binary Search")
alg_menu.set("Bubble Sort")
alg_dropdown.grid(row=2, column=1, padx=5, pady=5)

tk.Label(root, text="Size:", bg="black", fg="white").grid(row=2, column=2)
size_entry = tk.Entry(root)
size_entry.insert(0, "25")
size_entry.grid(row=2, column=3)

tk.Label(root, text="Target (for search):", bg="black", fg="white").grid(row=3, column=0)
target_entry = tk.Entry(root)
target_entry.insert(0, "50")
target_entry.grid(row=3, column=1)

tk.Label(root, text="Speed (sec):", bg="black", fg="white").grid(row=3, column=2)
speed_slider = tk.Scale(root, from_=0.01, to=1.0, resolution=0.01, orient=tk.HORIZONTAL)
speed_slider.set(0.1)
speed_slider.grid(row=3, column=3)

tk.Button(root, text="Generate Array", command=generate_array, bg="orange").grid(row=4, column=1, pady=10)
tk.Button(root, text="Start Algorithm", command=start_algorithm, bg="red", fg="white").grid(row=4, column=2, pady=10)

root.mainloop()
