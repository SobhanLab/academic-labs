# Lab 10: Simulation of Contiguous Memory Allocation Techniques

## Objective

To implement and compare four contiguous memory allocation techniques—First Fit, Best Fit, Worst Fit, and Next Fit—using Python. The experiment allocates processes to available memory blocks and calculates the total internal fragmentation produced by each algorithm.

## Theory

Contiguous memory allocation is a memory management technique in which each process is assigned a single continuous block of memory. The operating system uses different allocation strategies to select a suitable memory block for each process.

- **First Fit:** Selects the first available memory block that is large enough for the process.
- **Best Fit:** Selects the smallest available memory block that is large enough for the process.
- **Worst Fit:** Selects the largest available memory block that is large enough for the process.
- **Next Fit:** Similar to First Fit, but the search continues from the position of the previous allocation.

In this experiment, all four techniques are implemented and compared based on process allocation and the resulting memory fragmentation.

## Python Code

```python
import matplotlib.pyplot as plt

# Memory Block Class
class MemoryBlock:
    def __init__(self, size):
        self.size = size
        self.free = True
        self.process = None


# Display Memory
def display_memory(memory):
    for i, b in enumerate(memory):
        status = "FREE" if b.free else f"Process {b.process}"
        print(f"Block {i+1}: {b.size} KB -> {status}")


# First Fit
def first_fit(memory, size, name, start=0):
    for b in memory:
        if b.free and b.size >= size:
            b.free = False
            b.process = name
            return b.size - size, start
    return None, start


# Best Fit
def best_fit(memory, size, name, start=0):
    blocks = [b for b in memory if b.free and b.size >= size]

    if blocks:
        b = min(blocks, key=lambda x: x.size)
        b.free = False
        b.process = name
        return b.size - size, start

    return None, start


# Worst Fit
def worst_fit(memory, size, name, start=0):
    blocks = [b for b in memory if b.free and b.size >= size]

    if blocks:
        b = max(blocks, key=lambda x: x.size)
        b.free = False
        b.process = name
        return b.size - size, start

    return None, start


# Next Fit
def next_fit(memory, size, name, start):
    n = len(memory)

    for k in range(n):
        i = (start + k) % n
        b = memory[i]

        if b.free and b.size >= size:
            b.free = False
            b.process = name
            return b.size - size, (i + 1) % n

    return None, start


# Main Program
memory_sizes = [100, 500, 200, 300, 600]
processes = [212, 417, 112, 426]

names = ["First Fit", "Best Fit", "Worst Fit", "Next Fit"]
functions = [first_fit, best_fit, worst_fit, next_fit]

memories = [
    [MemoryBlock(s) for s in memory_sizes]
    for _ in range(4)
]

fragments = []
start = 0

# Execute All Algorithms
for name, memory, func in zip(names, memories, functions):

    print(f"\n========== {name.upper()} ==========")
    total = 0

    for i, p in enumerate(processes):
        result, start = func(memory, p, f"P{i+1}", start)

        if result is not None:
            total += result
            print(f"P{i+1} allocated")
        else:
            print(f"P{i+1} cannot be allocated")

    fragments.append(total)
    display_memory(memory)

# Figure 1: Four Allocation Visualizations
fig, axes = plt.subplots(4, 1, figsize=(10, 8))

for ax, memory, name in zip(axes, memories, names):
    left = 0

    for i, b in enumerate(memory):
        color = "lightgray" if b.free else "orange"

        ax.barh(0, b.size, left=left, color=color,
                edgecolor="black")

        label = f"B{i+1}\n{b.process or 'FREE'}"
        ax.text(left + b.size/2, 0, label,
                ha="center", va="center")

        left += b.size

    ax.set_title(name)
    ax.set_xlim(0, sum(memory_sizes))
    ax.set_yticks([])
    ax.set_xlabel("Memory Size (KB)")

plt.tight_layout()


# Figure 2: Fragmentation Comparison
plt.figure(figsize=(8, 5))
plt.bar(names, fragments)

plt.title("Fragmentation Comparison")
plt.xlabel("Algorithms")
plt.ylabel("Total Fragmentation (KB)")
plt.tight_layout()

plt.show()


# Final Analysis
print("\n========= FINAL ANALYSIS =========")

for name, value in zip(names, fragments):
    print(f"{name} Fragmentation: {value} KB")
```

## Code Explanation

### 1. Memory Block Class

The `MemoryBlock` class represents an individual memory block. It stores:
- `size`: The size of the memory block in KB.
- `free`: Indicates whether the block is available.
- `process`: Stores the name of the process allocated to the block.

### 2. Display Memory Function

The `display_memory()` function displays each memory block's number, size, and current status. A block is shown as `FREE` if it has not been allocated; otherwise, the allocated process name is displayed.

### 3. First Fit

The `first_fit()` function checks memory blocks sequentially. It allocates the process to the first free block whose size is equal to or greater than the process size.

### 4. Best Fit

The `best_fit()` function identifies all free blocks that can accommodate the process. It selects the smallest suitable block using `min()`.

### 5. Worst Fit

The `worst_fit()` function identifies all suitable free blocks and selects the largest one using `max()`.

### 6. Next Fit

The `next_fit()` function starts searching from the position stored in `start`. It uses modulo arithmetic to continue the search circularly through the memory blocks. After a successful allocation, the next search begins from the following block.

### 7. Main Program

The main program defines the memory block sizes and process sizes, creates separate memory layouts for the four algorithms, and executes each allocation function. It records the fragmentation produced by each algorithm and displays the final memory allocation.

### 8. Visualization

The program uses Matplotlib to generate:
- Four memory allocation diagrams, one for each algorithm.
- A bar chart comparing the total fragmentation produced by the four algorithms.

## Input Data

### Memory Blocks

| Block | Size (KB) |
|---|---:|
| B1 | 100 |
| B2 | 500 |
| B3 | 200 |
| B4 | 300 |
| B5 | 600 |
| **Total** | **1,700** |

### Processes

| Process | Memory Required (KB) |
|---|---:|
| P1 | 212 |
| P2 | 417 |
| P3 | 112 |
| P4 | 426 |

## Output and Analysis

### 1. First Fit

| Block | Size (KB) | Allocation |
|---|---:|---|
| B1 | 100 | FREE |
| B2 | 500 | P1 |
| B3 | 200 | P3 |
| B4 | 300 | FREE |
| B5 | 600 | P2 |

- P1, P2, and P3 are allocated.
- P4 cannot be allocated.
- **Total fragmentation: 559 KB**

### 2. Best Fit

| Block | Size (KB) | Allocation |
|---|---:|---|
| B1 | 100 | FREE |
| B2 | 500 | P2 |
| B3 | 200 | P3 |
| B4 | 300 | P1 |
| B5 | 600 | P4 |

- All four processes are allocated.
- **Total fragmentation: 433 KB**

### 3. Worst Fit

| Block | Size (KB) | Allocation |
|---|---:|---|
| B1 | 100 | FREE |
| B2 | 500 | P2 |
| B3 | 200 | FREE |
| B4 | 300 | P3 |
| B5 | 600 | P1 |

- P1, P2, and P3 are allocated.
- P4 cannot be allocated.
- **Total fragmentation: 659 KB**

### 4. Next Fit

| Block | Size (KB) | Allocation |
|---|---:|---|
| B1 | 100 | FREE |
| B2 | 500 | P1 |
| B3 | 200 | P3 |
| B4 | 300 | FREE |
| B5 | 600 | P2 |

- P1, P2, and P3 are allocated.
- P4 cannot be allocated.
- **Total fragmentation: 559 KB**

## Console Output

The following is the console output generated by the Python program:

```text
========== FIRST FIT ==========
P1 allocated
P2 allocated
P3 allocated
P4 cannot be allocated
Block 1: 100 KB -> FREE
Block 2: 500 KB -> Process P1
Block 3: 200 KB -> Process P3
Block 4: 300 KB -> FREE
Block 5: 600 KB -> Process P2

========== BEST FIT ==========
P1 allocated
P2 allocated
P3 allocated
P4 allocated
Block 1: 100 KB -> FREE
Block 2: 500 KB -> Process P2
Block 3: 200 KB -> Process P3
Block 4: 300 KB -> Process P1
Block 5: 600 KB -> Process P4

========== WORST FIT ==========
P1 allocated
P2 allocated
P3 allocated
P4 cannot be allocated
Block 1: 100 KB -> FREE
Block 2: 500 KB -> Process P2
Block 3: 200 KB -> FREE
Block 4: 300 KB -> Process P3
Block 5: 600 KB -> Process P1

========== NEXT FIT ==========
P1 allocated
P2 allocated
P3 allocated
P4 cannot be allocated
Block 1: 100 KB -> FREE
Block 2: 500 KB -> Process P1
Block 3: 200 KB -> Process P3
Block 4: 300 KB -> FREE
Block 5: 600 KB -> Process P2

========= FINAL ANALYSIS =========
First Fit Fragmentation: 559 KB
Best Fit Fragmentation: 433 KB
Worst Fit Fragmentation: 659 KB
Next Fit Fragmentation: 559 KB
```

## Fragmentation Comparison

| Algorithm | Total Fragmentation (KB) | Processes Allocated |
|---|---:|---:|
| First Fit | 559 | 3 |
| Best Fit | 433 | 4 |
| Worst Fit | 659 | 3 |
| Next Fit | 559 | 3 |

**Best Fit** produces the lowest total fragmentation (433 KB) and successfully allocates all four processes. **Worst Fit** produces the highest total fragmentation (659 KB).

## Figures

- **Figure 1: Memory Allocation Visualization** — Shows the allocation of processes to memory blocks under First Fit, Best Fit, Worst Fit, and Next Fit. The diagrams distinguish allocated and free blocks.
- **Figure 2: Fragmentation Comparison** — A bar chart comparing the total fragmentation of the four algorithms.

## Discussion and Conclusion

In this experiment, First Fit, Best Fit, Worst Fit, and Next Fit memory allocation algorithms were implemented and compared using Python. For the given memory blocks and process sizes, First Fit and Next Fit allocated three processes each, while P4 could not be allocated. Worst Fit also allocated three processes, whereas Best Fit successfully allocated all four processes.

The fragmentation comparison showed that Best Fit produced the lowest total fragmentation of 433 KB, followed by First Fit and Next Fit with 559 KB each, while Worst Fit produced the highest fragmentation of 659 KB. The memory allocation diagrams helped visualize how different strategies selected memory blocks and affected memory utilization. Overall, the experiment demonstrated that allocation strategies produce different memory allocation outcomes and fragmentation levels depending on the process and memory block sizes.
