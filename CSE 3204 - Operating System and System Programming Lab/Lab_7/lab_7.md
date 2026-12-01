# Lab 07: Implementation of FCFS and SJF CPU Scheduling Algorithms

## Objective

To implement and simulate two non-preemptive CPU scheduling algorithms—First Come, First Serve (FCFS) and Shortest Job First (SJF)—using Python. The programs calculate Completion Time (CT), Turnaround Time (TAT), and Waiting Time (WT), and display the scheduling order through Gantt charts.

## Theory

CPU scheduling is the process of selecting a process from the ready queue for execution by the CPU. In non-preemptive scheduling, a process continues its execution until it is completed.

- **FCFS (First Come, First Serve):** Processes are scheduled according to their arrival time. The process that arrives first gets the CPU first.
- **SJF (Shortest Job First):** Among the processes that have already arrived and are ready to execute, the process with the shortest burst time is selected.

Both algorithms are implemented in this experiment to calculate scheduling times and compare their results.

## Important Terms and Formulas

| Term | Meaning / Formula |
|---|---|
| PID | Process ID |
| AT | Arrival Time — the time when a process enters the ready queue |
| BT | Burst Time — the CPU time required by a process |
| CT | Completion Time — the time when a process finishes execution |
| TAT | Turnaround Time — `CT - AT` |
| WT | Waiting Time — `TAT - BT` |
| Average TAT | Sum of all TAT values divided by the number of processes |
| Average WT | Sum of all WT values divided by the number of processes |

## Program 1: FCFS Scheduling Algorithm

### Python Code

```python
processes = []
n = int(input("Enter number of processes: "))

for i in range(n):
    pid = "P" + str(i + 1)
    at = int(input(f"Arrival Time for {pid}: "))
    bt = int(input(f"Burst Time for {pid}: "))
    processes.append([pid, at, bt])

print("\nProcess List:")
print("PID\tAT\tBT")

for p in processes:
    print(f"{p[0]}\t{p[1]}\t{p[2]}")


def fcfs(processes):

    processes.sort(key=lambda x: x[1])

    gantt = []
    current_time = 0

    results = []

    for p in processes:
        pid = p[0]
        at = p[1]
        bt = p[2]

        if current_time < at:
            gantt.append(["Idle", current_time, at])
            current_time = at

        start_time = current_time
        completion_time = start_time + bt

        turnaround_time = completion_time - at
        waiting_time = turnaround_time - bt

        gantt.append([pid, start_time, completion_time])

        results.append([
            pid,
            at,
            bt,
            completion_time,
            turnaround_time,
            waiting_time
        ])

        current_time = completion_time

    print("\nFCFS Scheduling:")
    print("PID\tAT\tBT\tCT\tTAT\tWT")

    total_tat = 0
    total_wt = 0

    for p in results:
        print(f"{p[0]}\t{p[1]}\t{p[2]}\t{p[3]}\t{p[4]}\t{p[5]}")
        total_tat += p[4]
        total_wt += p[5]

    avg_tat = total_tat / len(results)
    avg_wt = total_wt / len(results)

    print(f"\nAverage Turnaround Time: {avg_tat:.2f}")
    print(f"Average Waiting Time: {avg_wt:.2f}")

    print("\nGantt Chart:")

    for p in gantt:
        print(f"| {p[0]} ", end="")
    print("|")

    print(gantt[0][1], end="")

    for p in gantt:
        print(f"    {p[2]}", end="")
    print()

fcfs(processes)
```

### Code Explanation

1. **Process input:** The program asks for the number of processes and takes the Arrival Time (AT) and Burst Time (BT) of each process.
2. **Process list:** Each process is stored as a list containing its PID, AT, and BT.
3. **Sorting:** `processes.sort(key=lambda x: x[1])` sorts the processes by arrival time.
4. **CPU idle time:** If the CPU becomes available before the next process arrives, an `Idle` period is added to the Gantt chart.
5. **Time calculation:** The program calculates start time, CT, TAT, and WT for each process.
6. **Result calculation:** It displays the scheduling table and calculates average TAT and average WT.
7. **Gantt chart:** It displays the process execution order and the corresponding time points.

## Program 2: SJF Scheduling Algorithm

### Python Code

```python
processes = []
n = int(input("Enter number of processes: "))

for i in range(n):
    pid = "P" + str(i + 1)
    at = int(input(f"Arrival Time for {pid}: "))
    bt = int(input(f"Burst Time for {pid}: "))
    processes.append([pid, at, bt])

print("\nProcess List:")
print("PID\tAT\tBT")

for p in processes:
    print(f"{p[0]}\t{p[1]}\t{p[2]}")


def sjf(processes):

    gantt = []
    current_time = 0
    results = []
    remaining = processes.copy()

    while remaining:

        if current_time < min(p[1] for p in remaining):
            next_time = min(p[1] for p in remaining)
            gantt.append(["Idle", current_time, next_time])
            current_time = next_time

        ready = [p for p in remaining if p[1] <= current_time]
        p = min(ready, key=lambda x: x[2])

        remaining.remove(p)

        pid = p[0]
        at = p[1]
        bt = p[2]

        start_time = current_time
        completion_time = start_time + bt

        turnaround_time = completion_time - at
        waiting_time = turnaround_time - bt

        gantt.append([pid, start_time, completion_time])

        results.append([
            pid, at, bt, completion_time,
            turnaround_time, waiting_time
        ])

        current_time = completion_time

    print("\nSJF Scheduling:")
    print("PID\tAT\tBT\tCT\tTAT\tWT")

    total_tat = 0
    total_wt = 0

    for p in results:
        print(f"{p[0]}\t{p[1]}\t{p[2]}\t{p[3]}\t{p[4]}\t{p[5]}")
        total_tat += p[4]
        total_wt += p[5]

    avg_tat = total_tat / len(results)
    avg_wt = total_wt / len(results)

    print(f"\nAverage Turnaround Time: {avg_tat:.2f}")
    print(f"Average Waiting Time: {avg_wt:.2f}")

    print("\nGantt Chart:")

    for p in gantt:
        print(f"| {p[0]} ", end="")
    print("|")

    print(gantt[0][1], end="")

    for p in gantt:
        print(f"    {p[2]}", end="")
    print()


sjf(processes)
```

### Code Explanation

1. **Process input:** The program takes the number of processes and each process's AT and BT.
2. **Remaining processes:** `remaining = processes.copy()` keeps track of processes that have not yet been scheduled.
3. **CPU idle time:** If no process has arrived at the current time, the CPU remains idle until the next process arrives.
4. **Ready queue:** `ready = [p for p in remaining if p[1] <= current_time]` selects the processes that have arrived.
5. **Shortest job selection:** `min(ready, key=lambda x: x[2])` selects the ready process with the smallest burst time.
6. **Time calculation:** After selecting a process, the program calculates CT, TAT, and WT.
7. **Result calculation:** It displays the scheduling table, average TAT, and average WT.
8. **Gantt chart:** It displays the execution sequence, including any CPU idle period.

## Sample Input

The following process data is used in the lab demonstration:

| PID | Arrival Time (AT) | Burst Time (BT) |
|---|---:|---:|
| P1 | 2 | 2 |
| P2 | 0 | 1 |
| P3 | 5 | 3 |
| P4 | 3 | 2 |
| P5 | 4 | 2 |

## Output: FCFS Scheduling

| PID | AT | BT | CT | TAT | WT |
|---|---:|---:|---:|---:|---:|
| P2 | 0 | 1 | 1 | 1 | 0 |
| P1 | 2 | 2 | 4 | 2 | 0 |
| P4 | 3 | 2 | 6 | 3 | 1 |
| P5 | 4 | 2 | 8 | 4 | 2 |
| P3 | 5 | 3 | 11 | 6 | 3 |

- **Average Turnaround Time:** 3.20
- **Average Waiting Time:** 1.20

**Gantt Chart:**

```text
| P2 | Idle | P1 | P4 | P5 | P3 |
0    1      2    4    6    8    11
```

## Output: SJF Scheduling

| PID | AT | BT | CT | TAT | WT |
|---|---:|---:|---:|---:|---:|
| P2 | 0 | 1 | 1 | 1 | 0 |
| P1 | 2 | 2 | 4 | 2 | 0 |
| P4 | 3 | 2 | 6 | 3 | 1 |
| P5 | 4 | 2 | 8 | 4 | 2 |
| P3 | 5 | 3 | 11 | 6 | 3 |

- **Average Turnaround Time:** 3.20
- **Average Waiting Time:** 1.20

**Gantt Chart:**

```text
| P2 | Idle | P1 | P4 | P5 | P3 |
0    1      2    4    6    8    11
```

## Discussion and Conclusion

In this experiment, the FCFS and SJF CPU scheduling algorithms were implemented and simulated using Python. Both programs calculate Completion Time (CT), Turnaround Time (TAT), and Waiting Time (WT), and display the execution sequence through Gantt charts.

For the given sample processes, both algorithms produced an average Turnaround Time of **3.20** and an average Waiting Time of **1.20**. The Gantt charts also showed the CPU idle period between time 1 and time 2. This experiment provided practical understanding of non-preemptive CPU scheduling and performance analysis.
