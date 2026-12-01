# Lab 06: Advanced Process Management and System Resource Monitoring in Linux

This file combines all activities covered in Lab 06 into one unified experiment record.

## Objective

To demonstrate parent-child process creation using Python's `os.fork()`, process synchronization, execution of Linux system commands from processes, and basic system resource monitoring. The experiment also demonstrates finding the largest of three integers and creating a file with specific permissions from a child process.

## Commands and Their Functions

| Command | Description |
|---|---|
| `mkdir os_lab6` | Creates a new directory named `os_lab6`. |
| `cd os_lab6` | Changes the current working directory to `os_lab6`. |
| `touch n.py` | Creates an empty Python file named `n.py`. |
| `nano n.py` | Opens `n.py` in the Nano text editor for writing or editing the Python program. |
| `python3 n.py` | Executes `n.py`, demonstrating parent-child process creation, integer input, synchronization, and file permission management. |
| `touch p.py` | Creates an empty Python file named `p.py`. |
| `nano p.py` | Opens `p.py` in the Nano text editor for writing or editing the Python program. |
| `python3 p.py` | Executes `p.py`, demonstrating process creation and system commands such as `free`, `uptime`, and `vmstat`. |
| `ls -l` | Displays files and their permissions in the current directory. |

## Commands Practiced

The following sequence combines the commands shown in both reports:

```bash
mkdir os_lab6
cd os_lab6

touch n.py
nano n.py
python3 n.py

touch p.py
nano p.py
python3 p.py

ls -l
```

## Program 1: `n.py` — Parent-Child Process and File Permission Management

The source code shown in `Lab6(1).pdf` (Figure 2, page 2) is:

```python
import os

pid = os.fork()

if pid > 0:
    print("Parent Process")
    a = int(input("Enter 1st integer: "))
    b = int(input("Enter 2nd integer: "))
    c = int(input("Enter 3rd integer: "))

    largest = max(a, b, c)
    print("Largest number: ", largest)

    os.wait()
    print("Parent process completed.")

else:
    print("Child Process")
    os.execl("/bin/bash", "bash", "-c", "touch child-process; chmod 764 child-process")
```

### Explanation

- `os.fork()` creates a child process.
- `if pid > 0` identifies the parent process in this program.
- The parent accepts three integer inputs using `input()` and converts them to integers using `int()`.
- `max(a, b, c)` finds the largest of the three integers.
- `os.wait()` makes the parent wait for a child process to finish.
- The `else` branch runs in the child process.
- `os.execl()` replaces the child process with Bash and executes the supplied commands.
- `touch child-process` creates a file named `child-process`.
- `chmod 764 child-process` changes the file's permissions to `764`.

### Meaning of Permission `764`

| Digit | Permission | Applies to |
|---|---|---|
| `7` | `rwx` (read, write, execute) | Owner |
| `6` | `rw-` (read, write) | Group |
| `4` | `r--` (read only) | Others |

## Program 2: `p.py` — Process Creation and System Resource Monitoring

The source code shown in `Lab6_Ext.pdf` (Figure 4) is:

```python
import os

pid1 = os.fork()

if pid1 == 0:
    print("Child Process 1")
    os.execl("free", "free")

else:
    print("Parent Process 1")
    os.system("free -h")
    os.wait()

pid2 = os.fork()

if pid2 == 0:
    print("Child Process 2")
    os.execl("uptime", "uptime")

else:
    print("Parent Process 2")
    os.system("vmstat")
    os.wait()
```

### Explanation

- `pid1 = os.fork()` creates the first child process.
- The first child displays `Child Process 1` and executes the `free` command using `os.execl()`.
- The first parent displays `Parent Process 1`, executes `free -h` using `os.system()`, and waits for the child using `os.wait()`.
- `pid2 = os.fork()` creates the second child process after the first parent-child section.
- The second child displays `Child Process 2` and executes the `uptime` command using `os.execl()`.
- The second parent displays `Parent Process 2`, executes `vmstat` using `os.system()`, and waits for the child using `os.wait()`.

## System Commands Demonstrated

| Command | Purpose |
|---|---|
| `free` | Displays memory and swap usage. |
| `free -h` | Displays memory and swap usage in human-readable units. |
| `uptime` | Displays system uptime, logged-in users, and load averages. |
| `vmstat` | Reports information about processes, memory, swap, I/O, and CPU activity. |

## Key Python Functions Used

| Function | Purpose |
|---|---|
| `os.fork()` | Creates a child process from the calling process. |
| `os.wait()` | Makes the parent wait for a child process to finish. |
| `os.execl()` | Replaces the current process with the program specified by the path and arguments. |
| `os.system()` | Executes a command in a subshell. |
| `max()` | Returns the largest value among the supplied values. |

## Notes on the Demonstration

### First Activity

- The `os_lab6` directory was used for the experiment.
- The `n.py` program created parent and child processes.
- The parent process accepted three integer inputs and displayed the largest number.
- The child process created `child-process` and assigned permission `764`.
- The parent used `os.wait()` to synchronize with the child process.

### Extended Activity

- The `p.py` program demonstrated two parent-child process creation sequences.
- In the first sequence, the child executed `free`, while the parent executed `free -h`.
- In the second sequence, the child executed `uptime`, while the parent executed `vmstat`.
- The parent used `os.wait()` after each sequence to wait for the corresponding child process.
- The terminal output showed memory and swap information, system uptime and load averages, and process, memory, swap, I/O, and CPU statistics.

## Discussion

In this experiment, parent and child processes were created using `os.fork()`. In the first program, the parent process accepted three integer inputs and identified the largest number, while the child process created the `child-process` file and changed its permission using `chmod 764`. The `os.wait()` function was used to synchronize the parent and child processes.

In the extended part, another Python program demonstrated process creation and system command execution. The child processes executed `free` and `uptime`, while the parent processes executed `free -h` and `vmstat`. Overall, the experiment provided practical understanding of process creation, synchronization, command execution, file permission management, and basic system resource monitoring in Linux.
