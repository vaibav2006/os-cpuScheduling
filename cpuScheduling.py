import tkinter as tk
from tkinter import ttk
import time
import threading

class Process:
    def __init__(self, pid, burst, priority=0):
        self.pid = pid
        self.burst = burst
        self.remaining = burst
        self.priority = priority
        self.start_time = -1
        self.completion_time = -1
        self.wait_time = 0
        self.turnaround_time = 0

def fcfs(processes, update_ui):
    time_elapsed = 0
    for index, p in enumerate(processes):
        p.start_time = time_elapsed
        time_elapsed += p.burst
        p.completion_time = time_elapsed
        p.turnaround_time = p.completion_time
        p.wait_time = p.turnaround_time - p.burst
        update_ui(p, index, time_elapsed)
        time.sleep(1)

def sjf(processes, update_ui):
    processes.sort(key=lambda x: x.burst)
    time_elapsed = 0
    for index, p in enumerate(processes):
        p.start_time = time_elapsed
        time_elapsed += p.burst
        p.completion_time = time_elapsed
        p.turnaround_time = p.completion_time
        p.wait_time = p.turnaround_time - p.burst
        update_ui(p, index, time_elapsed)
        time.sleep(1)

def round_robin(processes, quantum, update_ui):
    queue = processes[:]
    time_elapsed = 0
    index = 0
    while queue:
        p = queue.pop(0)
        if p.remaining > 0:
            #if p.start_time == -1:
            p.start_time = time_elapsed
            if p.remaining > quantum:
                time_elapsed += quantum
                p.remaining -= quantum

                queue.append(p)
            else:
                time_elapsed += p.remaining
                p.remaining = 0
                p.completion_time = time_elapsed
                p.turnaround_time = p.completion_time
                p.wait_time = p.turnaround_time - p.burst
            update_ui(p, index, time_elapsed)
            index += 1
            time.sleep(1)

def priority_scheduling(processes, update_ui):
    processes.sort(key=lambda x: x.priority)
    time_elapsed = 0
    for index, p in enumerate(processes):
        p.start_time = time_elapsed
        time_elapsed += p.burst
        p.completion_time = time_elapsed
        p.turnaround_time = p.completion_time
        p.wait_time = p.turnaround_time - p.burst
        update_ui(p, index, time_elapsed)
        time.sleep(1)

def radix(processes, update_ui, bucket_ranges):
    time_elapsed = 0
    draw_index = 0
    for i, bucket_range in enumerate(bucket_ranges):
        bucket = [p for p in processes if bucket_range[0] <= p.burst <= bucket_range[1]]
        for p in bucket:
            p.start_time = time_elapsed
            time_elapsed += p.burst
            p.completion_time = time_elapsed
            p.turnaround_time = p.completion_time
            p.wait_time = p.turnaround_time - p.burst
            update_ui(p, draw_index, time_elapsed, label=f"Bucket {i + 1}")
            draw_index += 1
            time.sleep(1)

def mlfq(processes, update_ui):
    queue1 = []
    queue2 = []
    queue3 = []
    for p in processes:
        queue1.append(p)
    time_elapsed = 0
    index = 0
    quantum1 = 2
    quantum2 = 4

    while queue1 or queue2 or queue3:
        if queue1:
            current = queue1.pop(0)
            if current.start_time == -1:
                current.start_time = time_elapsed
            if current.remaining > quantum1:
                time_elapsed += quantum1
                current.remaining -= quantum1
                queue2.append(current)
            else:
                time_elapsed += current.remaining
                current.remaining = 0
                current.completion_time = time_elapsed
                current.turnaround_time = current.completion_time
                current.wait_time = current.turnaround_time - current.burst
            update_ui(current, index, time_elapsed)
            index += 1
        elif queue2:
            current = queue2.pop(0)
            current.start_time = time_elapsed
            if current.remaining > quantum2:
                time_elapsed += quantum2
                current.remaining -= quantum2
                queue3.append(current)
            else:
                time_elapsed += current.remaining
                current.remaining = 0
                current.completion_time = time_elapsed
                current.turnaround_time = current.completion_time
                current.wait_time = current.turnaround_time - current.burst
            update_ui(current, index, time_elapsed)
            index += 1
        elif queue3:
            current = queue3.pop(0)
            #if current.start_time == -1:
            current.start_time = time_elapsed
            time_elapsed += current.remaining
            current.remaining = 0
            current.completion_time = time_elapsed
            current.turnaround_time = current.completion_time
            current.wait_time = current.turnaround_time - current.burst
            update_ui(current, index, time_elapsed)
            index += 1
        time.sleep(1)

def update_ui(p, index, time_elapsed, label=None):
    boxes_per_row = 7
    box_width = 200
    box_height = 50
    padding = 10
    canvas_width = canvas.winfo_width()

    x = padding + (index % boxes_per_row) * (box_width + padding)
    y = padding + (index // boxes_per_row) * (box_height + padding)

    if x + box_width > canvas_width:
        x = padding
        y += box_height + padding

    canvas.create_rectangle(x, y, x + box_width, y + box_height, outline="black", width=2)
    canvas.create_text(x + 10, y + 25, text=f"{p.start_time}", anchor="w", font=("Arial", 12))
    canvas.create_text(x + 190, y + 25, text=f"{time_elapsed}", anchor="e", font=("Arial", 12))
    canvas.create_text(x + 100, y + 25, text=f"P{p.pid}", font=("Arial", 14, "bold"))

    if label is not None:
        canvas.create_text(x + 100, y + box_height + 12, text=label, font=("Arial", 10), fill="green")

def start_simulation():
    global processes, bucket_ranges
    if not processes:
        result_label.config(text="No processes added!")
        return
    canvas.delete("all")
    algorithm = algo_var.get()
    quantum = int(quantum_entry.get()) if algorithm == "Round Robin" else None
    if algorithm == "Radix":
        try:
            raw = bucket_entry.get()
            bucket_ranges = [tuple(map(int, r.split('-'))) for r in raw.split(',')]
        except:
            result_label.config(text="Invalid bucket range format!")
            return
    t = threading.Thread(target=run_scheduler, args=(algorithm, quantum))
    t.start()

def run_scheduler(algorithm, quantum=None):
    if algorithm == "FCFS":
        fcfs(processes, update_ui)
    elif algorithm == "SJF":
        sjf(processes, update_ui)
    elif algorithm == "Round Robin":
        round_robin(processes, quantum, update_ui)
    elif algorithm == "Priority":
        priority_scheduling(processes, update_ui)
    elif algorithm == "Radix":
        radix(processes, update_ui, bucket_ranges)
    elif algorithm == "MLFQ":
        mlfq(processes, update_ui)
    calculate_avg_times()

def input_processes():
    global processes
    processes = []
    num = int(num_entry.get())
    for i in range(num):
        burst = int(burst_entries[i].get())
        priority = int(priority_entries[i].get()) if algo_var.get() == "Priority" else 0
        processes.append(Process(i + 1, burst, priority))
    result_label.config(text="Processes Submitted Successfully!")

def create_process_inputs():
    global burst_entries, priority_entries
    if not num_entry.get(): return
    num = int(num_entry.get())
    for widget in input_frame.winfo_children():
        widget.destroy()
    burst_entries, priority_entries = [], []
    for i in range(num):
        ttk.Label(input_frame, text=f"P{i + 1} Burst:").grid(row=i, column=20)
        entry_b = ttk.Entry(input_frame)
        entry_b.grid(row=i, column=1)
        burst_entries.append(entry_b)
        if algo_var.get() == "Priority":
            ttk.Label(input_frame, text=f"Priority:").grid(row=i, column=2)
            entry_p = ttk.Entry(input_frame)
            entry_p.grid(row=i, column=3)
            priority_entries.append(entry_p)
    ttk.Button(input_frame, text="Submit", command=input_processes).grid(row=num, columnspan=4)
def create_arrival_burst():
    global burst_entries, priority_entries
    if not num_entry.get(): return
    num = int(num_entry.get())
    for widget in input_frame.winfo_children():
        widget.destroy()
    burst_entries, priority_entries = [], []
    for i in range(num):
        ttk.Label(input_frame, text=f"P{i + 1} Arrival:").grid(row=i, column=0)
        entry_b = ttk.Entry(input_frame)
        entry_b.grid(row=i, column=1)
        burst_entries.append(entry_b)
        if algo_var.get() == "Priority":
            ttk.Label(input_frame, text=f"Priority:").grid(row=i, column=2)
            entry_p = ttk.Entry(input_frame)
            entry_p.grid(row=i, column=3)
            priority_entries.append(entry_p)
    ttk.Button(input_frame, text="Submit", command=input_processes).grid(row=num, columnspan=4)

def calculate_avg_times():
    total_wait = sum(p.wait_time for p in processes)
    total_turnaround = sum(p.turnaround_time for p in processes)
    avg_wait_time = total_wait / len(processes)
    avg_turnaround_time = total_turnaround / len(processes)
    result_label.config(text=f"Avg WT: {avg_wait_time:.2f}   |   Avg TAT: {avg_turnaround_time:.2f}")

def add_scrollbars(canvas, frame):
    v_scrollbar = tk.Scrollbar(frame, orient="vertical", command=canvas.yview)
    h_scrollbar = tk.Scrollbar(frame, orient="horizontal", command=canvas.xview)
    canvas.configure(yscrollcommand=v_scrollbar.set, xscrollcommand=h_scrollbar.set)
    v_scrollbar.pack(side="right", fill="y")
    h_scrollbar.pack(side="bottom", fill="x")
    canvas.pack(side="left", fill="both", expand=True)

def open_dynamic_input():
    popup = tk.Toplevel(root)
    popup.title("Add New Process")
    ttk.Label(popup, text="Burst Time:").grid(row=0, column=0)
    burst_entry = ttk.Entry(popup)
    burst_entry.grid(row=0, column=1)
    ttk.Label(popup, text="Priority:").grid(row=1, column=0)
    priority_entry = ttk.Entry(popup)
    priority_entry.grid(row=1, column=1)

    def submit():
        try:
            burst = int(burst_entry.get())
            priority = int(priority_entry.get()) if algo_var.get() == "Priority" else 0
            new_pid = len(processes) + 1
            new_process = Process(new_pid, burst, priority)
            processes.append(new_process)
            canvas.delete("all")
            run_scheduler(algo_var.get(), int(quantum_entry.get()) if algo_var.get() == "Round Robin" else None)
            popup.destroy()
        except:
            result_label.config(text="Invalid input for new process!")

    ttk.Button(popup, text="Submit", command=submit).grid(row=2, columnspan=2)

root = tk.Tk()
root.title("CPU Scheduling Animation")
algo_var = tk.StringVar()

frame = ttk.Frame(root, padding=10)
frame.grid(row=0, column=0, sticky="w")

# Inputs
ttk.Label(frame, text="Select Algorithm:").grid(row=0, column=0)
algo_menu = ttk.Combobox(frame, textvariable=algo_var,
                         values=["FCFS", "SJF", "Round Robin", "Priority", "Radix", "MLFQ"])
algo_menu.grid(row=0, column=1)

ttk.Label(frame, text="Time Quantum (RR):").grid(row=1, column=0)
quantum_entry = ttk.Entry(frame)
quantum_entry.grid(row=1, column=1)

ttk.Label(frame, text="Bucket Ranges (Radix: 0-3,4-7,...):").grid(row=2, column=0)
bucket_entry = ttk.Entry(frame, width=30)
bucket_entry.grid(row=2, column=1)

ttk.Label(frame, text="Number of Processes:").grid(row=3, column=0)
num_entry = ttk.Entry(frame)
num_entry.grid(row=3, column=1)

# Buttons
ttk.Button(frame, text="Create Inputs", command=create_process_inputs).grid(row=4, columnspan=2)
ttk.Button(frame, text="Start", command=start_simulation).grid(row=5, columnspan=2, pady=5)
ttk.Button(frame, text="Add Process Dynamically", command=open_dynamic_input).grid(row=6, columnspan=2, pady=5)

# Inputs Frame
input_frame = ttk.Frame(root, padding=10)
input_frame.grid(row=1, column=0, sticky="w")

# Canvas with Scrollbars
canvas_frame = ttk.Frame(root)
canvas_frame.grid(row=2, column=0)

canvas = tk.Canvas(canvas_frame, width=1800, height=600, bg="white")
add_scrollbars(canvas, canvas_frame)

# Result Label Top Right
result_label = ttk.Label(root, text="", font=("Arial", 14, "bold"), foreground="blue")
result_label.place(relx=1.0, y=10, anchor="ne")

root.mainloop()
