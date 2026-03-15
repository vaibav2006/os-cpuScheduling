# CPU Scheduling Simulator (OS Project)

A graphical simulation of common **CPU Scheduling Algorithms** implemented in **Python using Tkinter**.
This project demonstrates how different scheduling techniques manage processes and how they affect waiting time and turnaround time.

## 📌 Features

* GUI-based simulation using **Tkinter**
* Implementation of major **CPU Scheduling Algorithms**
* Visual execution of processes
* Displays scheduling metrics:

  * Waiting Time
  * Turnaround Time
  * Completion Time
* Interactive process input

## ⚙️ Algorithms Implemented

The simulator includes the following CPU scheduling algorithms:

1. **First Come First Serve (FCFS)**
2. **Shortest Job First (SJF)**
3. **Priority Scheduling**
4. **Round Robin Scheduling**

Each algorithm schedules processes differently and demonstrates the behavior of the CPU scheduler.

## 🛠️ Technologies Used

* Python
* Tkinter (GUI)
* Threading
* Time module

## 📂 Project Structure

```
cpu-scheduling-simulator
│
├── scheduler.py          # Main program containing scheduling algorithms
├── README.md             # Project documentation
├── requirements.txt      # Python dependencies
└── screenshots           # Optional screenshots of the GUI
```

## ▶️ How to Run the Project

1. Clone the repository

```bash
git clone https://github.com/yourusername/os-cpuScheduling.git
```

2. Navigate to the project folder

```bash
cd cpu-scheduling-simulator
```

3. Run the program

```bash
python scheduler.py
```

The GUI window will open where you can add processes and simulate scheduling algorithms.

## 📊 Output

The simulator calculates:

* Process execution order
* Waiting Time
* Turnaround Time
* Completion Time

These values help analyze the performance of each scheduling algorithm.

## 🎓 Academic Purpose

This project was developed as part of an **Operating Systems mini project** to understand and visualize CPU scheduling techniques.

## 👨‍💻 Author

Developed for Operating Systems coursework.

---

⭐ If you find this project useful, consider giving it a star on GitHub.
