# Lab 08: Implementation and Performance Analysis of the Round Robin CPU Scheduling Algorithm

## Objective

To implement and simulate the Round Robin (RR) CPU scheduling algorithm using Python with a fixed time quantum of 3 time units. The program generates a Gantt chart and calculates Completion Time (CT), Turnaround Time (TAT), Waiting Time (WT), average TAT, and average WT.

## Theory

CPU scheduling is an important function of an operating system that determines the order in which processes execute on the CPU.

**Round Robin (RR)** is a preemptive CPU scheduling algorithm in which each process receives a fixed time quantum. If a process is not completed within its allocated time, it is moved to the end of the ready queue to wait for its next turn. This process continues until all processes are completed.

In this experiment, the Round Robin algorithm is simulated using a time quantum of 3 time units.

## Important Terms and Formulas

| Term | Meaning / Formula |
|---|---|
| PID | Process ID |
| AT | Arrival Time — the time when a process enters the ready queue |
| BT | Burst Time — the CPU time required by a process |
| TQ | Time Quantum — the maximum CPU time allocated to a process in one turn |
| CT | Completion Time — the time when a process finishes execution |
| TAT | Turnaround Time — `CT - AT` |
| WT | Waiting Time — `TAT - BT` |
| Average TAT | Sum of all TAT values divided by the number of processes |
| Average WT | Sum of all WT values divided by the number of processes |

## Python Code

```python
from collections import deque

# Input
processes = [
    {"id": "P1", "at": 0, "bt": 10},
    {"id": "P2", "at": 1, "bt": 5},
    {"id": "P3", "at": 2, "bt": 8},
    {"id": "P4", "at": 3, "bt": 6},
    {"id": "P5", "at": 4, "bt": 4},
]

TQ = 3

# Initialization
time = 0
queue = deque()
remaining_bt = {p["id"]: p["bt"] for p in processes}
arrival_map = {p["id"]: p["at"] for p in processes}
completed = {}
gantt = []

# Sort by arrival time
processes.sort(key=lambda x: x["at"])
i = 0

# Start simulation
while i < len(processes) or queue:
    
    # Add arriving processes
    while i < len(processes) and processes[i]["at"] <= time:
        queue.append(processes[i]["id"])
        i += 1

    if not queue:
        time += 1
        continue

    current = queue.popleft()
    
    start = time
    exec_time = min(TQ, remaining_bt[current])
    time += exec_time
    remaining_bt[current] -= exec_time
    
    gantt.append((current, start, time))

    # Add newly arrived processes during execution
    while i < len(processes) and processes[i]["at"] <= time:
        queue.append(processes[i]["id"])
        i += 1

    # If not finished, re-add to queue
    if remaining_bt[current] > 0:
        queue.append(current)
    else:
        completed[current] = time

# Calculate metrics
print("\nGantt Chart:")
for p in gantt:
    print(f"| {p[0]} ", end="")
print("|")

print(gantt[0][1], end="")
for p in gantt:
    print(f"    {p[2]}", end="")

print("\n")

total_tat = 0
total_wt = 0

print("\nProcess Details:")
print("P\tAT\tBT\tCT\tTAT\tWT")

for p in processes:
    pid = p["id"]
    at = p["at"]
    bt = p["bt"]
    ct = completed[pid]
    tat = ct - at
    wt = tat - bt

    total_tat += tat
    total_wt += wt

    print(f"{pid}\t{at}\t{bt}\t{ct}\t{tat}\t{wt}")

n = len(processes)
print(f"\nAverage TAT = {total_tat/n:.2f}")
print(f"Average WT  = {total_wt/n:.2f}")
```

## Code Explanation

1. **Importing deque:** `from collections import deque` imports the queue structure used to manage the ready queue efficiently.
2. **Process information:** The program defines five processes (P1–P5), each with an ID, Arrival Time (AT), and Burst Time (BT).
3. **Time quantum:** `TQ = 3` sets the fixed time quantum to 3 time units.
4. **Initialization:** The program initializes the current time, ready queue, remaining burst times, arrival-time map, completion-time dictionary, and Gantt chart list.
5. **Arrival-time sorting:** `processes.sort(key=lambda x: x["at"])` sorts processes according to their arrival times.
6. **Adding arrived processes:** Processes whose arrival time is less than or equal to the current time are added to the ready queue.
7. **CPU idle handling:** If the ready queue is empty, the simulation time is advanced until a process arrives.
8. **Process execution:** `queue.popleft()` selects the first process in the ready queue. The process executes for the smaller of the time quantum and its remaining burst time.
9. **Updating remaining time:** The executed time is subtracted from the process's remaining burst time, and the execution interval is added to the Gantt chart.
10. **Re-queueing:** Newly arrived processes are added to the ready queue. If the current process is not finished, it is placed at the end of the queue; otherwise, its completion time is recorded.
11. **Performance calculation:** The program calculates CT, TAT, and WT for every process, then calculates average TAT and average WT.
12. **Gantt chart:** The program displays the process execution sequence and the corresponding time points.

## Input Process Information

The program uses the following predefined process data:

| Process | Arrival Time (AT) | Burst Time (BT) |
|---|---:|---:|
| P1 | 0 | 10 |
| P2 | 1 | 5 |
| P3 | 2 | 8 |
| P4 | 3 | 6 |
| P5 | 4 | 4 |

**Time Quantum (TQ):** 3 time units

## Output

### Gantt Chart

```text
| P1 | P2 | P3 | P4 | P1 | P5 | P2 | P3 | P4 | P1 | P5 | P3 | P1 |
0    3    6    9    12    15    18    20    23    26    29    30    32    33
```

### Process Details

| Process | AT | BT | CT | TAT | WT |
|---|---:|---:|---:|---:|---:|
| P1 | 0 | 10 | 33 | 33 | 23 |
| P2 | 1 | 5 | 20 | 19 | 14 |
| P3 | 2 | 8 | 32 | 30 | 22 |
| P4 | 3 | 6 | 26 | 23 | 17 |
| P5 | 4 | 4 | 30 | 26 | 22 |

- **Average Turnaround Time:** 26.20
- **Average Waiting Time:** 19.60

## Discussion and Conclusion

In this experiment, the Round Robin CPU scheduling algorithm was implemented and simulated using Python with a time quantum of 3 time units. The Gantt chart illustrated the execution sequence of the processes, while the program calculated Completion Time (CT), Turnaround Time (TAT), and Waiting Time (WT) for each process.

For the given processes, the average Turnaround Time was **26.20** and the average Waiting Time was **19.60** time units. These metrics were used to evaluate the scheduling performance. The experiment provided practical understanding of preemptive CPU scheduling, ready-queue management, time-quantum-based execution, and scheduling performance analysis.
