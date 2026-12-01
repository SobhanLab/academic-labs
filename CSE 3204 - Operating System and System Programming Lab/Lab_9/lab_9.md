# Lab 09: Implementation and Safety Analysis of Banker's Algorithm for Deadlock Avoidance

## Objective

To implement Banker's Algorithm using Python and analyze whether a system is in a safe state based on its resource allocation, maximum resource requirements, and available resources. The program calculates the Need matrix and determines a safe sequence, if one exists.

## Theory

Banker's Algorithm is a deadlock avoidance algorithm used by operating systems to ensure that resource allocation does not lead to an unsafe state.

The algorithm uses four data structures:

- **Allocation:** The resources currently allocated to each process.
- **Max:** The maximum resources each process may request.
- **Available:** The resources currently available in the system.
- **Need:** The remaining resources required by each process to complete.

The Need matrix is calculated by subtracting Allocation from Max:

\[
Need = Max - Allocation
\]

The algorithm checks whether the available resources are sufficient to satisfy the remaining needs of a process. If a process can complete, its allocated resources are released and added to the available resources. This continues until all processes are completed or no safe execution sequence can be found.

A system is considered safe if a safe sequence exists in which all processes can complete.

## Python Code

```python
allocation = [
    [0, 1, 0],
    [2, 0, 0],
    [3, 0, 2],
    [2, 1, 1],
    [0, 0, 2]
]

max_need = [
    [7, 5, 3],
    [3, 2, 2],
    [9, 0, 2],
    [2, 2, 2],
    [4, 3, 3]
]

available = [3, 3, 2]

n = len(allocation)
m = len(available)

need = []

for i in range(n):
    need.append([
        max_need[i][j] - allocation[i][j]
        for j in range(m)
    ])

print("Need Matrix:")
for i in range(n):
    print(f"P{i}: {need[i]}")

work = available.copy()
finish = [False] * n
safe_sequence = []

while len(safe_sequence) < n:
    found = False

    for i in range(n):
        if not finish[i] and all(need[i][j] <= work[j] for j in range(m)):
            for j in range(m):
                work[j] += allocation[i][j]

            finish[i] = True
            safe_sequence.append(f"P{i}")
            print(f"{safe_sequence[-1]} -> Work = {work}")

            found = True
            break

    if not found:
        break

if len(safe_sequence) == n:
    print("\nSystem is in a SAFE state.")
    print("Safe Sequence:", " -> ".join(safe_sequence))
else:
    print("\nSystem is in an UNSAFE state.")
```

## Code Explanation

1. **Allocation matrix:** Stores the resources currently allocated to each process.
2. **Max matrix:** Stores the maximum resource requirement of each process.
3. **Available vector:** Stores the number of currently available instances of each resource type.
4. **Number of processes and resources:** `n` stores the number of processes, while `m` stores the number of resource types.
5. **Need matrix calculation:** The nested loop calculates each process's remaining resource requirement using `max_need[i][j] - allocation[i][j]`.
6. **Work initialization:** `work = available.copy()` creates a working copy of the available resources.
7. **Finish list:** `finish` tracks whether each process has completed; initially, all processes are marked `False`.
8. **Safe sequence:** `safe_sequence` stores the order in which processes can safely complete.
9. **Resource check:** The condition `all(need[i][j] <= work[j] for j in range(m))` checks whether the current available resources can satisfy a process's remaining need.
10. **Resource release:** When a process can complete, its allocated resources are returned to `work`.
11. **Completion tracking:** The process is marked as finished and added to the safe sequence.
12. **Safety decision:** If all processes are included in the safe sequence, the system is declared safe. Otherwise, it is declared unsafe.

## Input Data

### Allocation Matrix

| Process | R1 | R2 | R3 |
|---|---:|---:|---:|
| P0 | 0 | 1 | 0 |
| P1 | 2 | 0 | 0 |
| P2 | 3 | 0 | 2 |
| P3 | 2 | 1 | 1 |
| P4 | 0 | 0 | 2 |

### Maximum (Max) Matrix

| Process | R1 | R2 | R3 |
|---|---:|---:|---:|
| P0 | 7 | 5 | 3 |
| P1 | 3 | 2 | 2 |
| P2 | 9 | 0 | 2 |
| P3 | 2 | 2 | 2 |
| P4 | 4 | 3 | 3 |

### Available Resources

| Resource | R1 | R2 | R3 |
|---|---:|---:|---:|
| Available | 3 | 3 | 2 |

## Output

### Need Matrix

| Process | R1 | R2 | R3 |
|---|---:|---:|---:|
| P0 | 7 | 4 | 3 |
| P1 | 1 | 2 | 2 |
| P2 | 6 | 0 | 0 |
| P3 | 0 | 1 | 1 |
| P4 | 4 | 3 | 1 |

### Work Updates and Safe Sequence

```text
Need Matrix:
P0: [7, 4, 3]
P1: [1, 2, 2]
P2: [6, 0, 0]
P3: [0, 1, 1]
P4: [4, 3, 1]
P1 -> Work = [5, 3, 2]
P3 -> Work = [7, 4, 3]
P0 -> Work = [7, 5, 3]
P2 -> Work = [10, 5, 5]
P4 -> Work = [10, 5, 7]
```

<text></text>

**System Status:** SAFE

**Safe Sequence:** `P1 → P3 → P0 → P2 → P4`

## Discussion and Conclusion

In this experiment, Banker's Algorithm was implemented using Python to analyze resource allocation and determine whether the system was in a safe state. The Need matrix was calculated from the Max and Allocation matrices, and the available resources were used to determine a safe execution sequence.

The program identified the safe sequence **P1 → P3 → P0 → P2 → P4**, confirming that the system was in a safe state. The experiment provided practical understanding of deadlock avoidance, resource allocation, Need matrix calculation, and safe sequence determination in operating systems.

## Note

The safe sequence shown in the program output is **P1 → P3 → P0 → P2 → P4**. The written conclusion in the supplied report lists a different order; the sequence documented above follows the program's displayed output.
