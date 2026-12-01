# Lab 05: Advanced Process Management and System Resource Monitoring in Linux

## Objective

To demonstrate process creation and management in Linux using Python's `os` module, identify parent and child processes by their PIDs, execute a Linux command from a child process, and synchronize the parent and child processes.

## Commands and Their Functions

| Command | Description |
|---|---|
| `mkdir os_lab5` | Creates a new directory named `os_lab5`. |
| `cd os_lab5` | Changes the current working directory to `os_lab5`. |
| `touch p.py` | Creates an empty Python file named `p.py`. |
| `nano p.py` | Opens `p.py` in the Nano text editor for writing or editing the Python program. |
| `python3 p.py` | Executes `p.py`, demonstrating process creation using `os.fork()` and displaying the parent and child process PIDs. |
| `touch n.py` | Creates an empty Python file named `n.py`. |
| `nano n.py` | Opens `n.py` in the Nano text editor for writing or editing the Python program. |
| `python3 n.py` | Executes `n.py`, demonstrating process creation, parent-child synchronization using `os.waitpid()`, and execution of `ls -l` using `os.execl()`. |

## Commands Practiced

```bash
mkdir os_lab5
cd os_lab5

touch p.py
nano p.py
python3 p.py

touch n.py
nano n.py
python3 n.py
```

## Program 1: `p.py` — Process Creation and PID Identification

The source code shown in Figure 2 (page 2) is:

```python
import os

pid = os.fork()

if pid == 0:
    print("This is a child process")
    print("Child process PID: ", os.getpid())

else:
    print("This is a parent process")
    print("Parent process PID: ", os.getpid())
```

### Explanation

- `import os` imports Python's operating-system interface module.
- `pid = os.fork()` creates a child process. The return value is stored in `pid`.
- `if pid == 0` identifies the child process.
- `os.getpid()` returns the PID of the process in which it is called.
- The child and parent branches print their respective process descriptions and PIDs.

## Program 2: `n.py` — Process Execution and Synchronization

The source code shown in Figure 3 (page 2) is:

```python
import os

pid = os.fork()

if pid == 0:
    print("Child is running")
    os.execl("/bin/ls", "ls", "-l")

else:
    print("This is parent")
    os.waitpid(pid, 0)
```

### Explanation

- `os.fork()` creates a child process.
- `if pid == 0` checks whether the code is running in the child process.
- `print("Child is running")` displays a message from the child process.
- `os.execl("/bin/ls", "ls", "-l")` replaces the child process's program with `/bin/ls` and runs the `ls -l` command.
- In the parent process, `os.waitpid(pid, 0)` waits for the specified child process to finish.

## Notes on the Demonstration

- The `os_lab5` directory was created and opened.
- The first program, `p.py`, was created and executed to demonstrate parent and child process creation and display their PIDs.
- The second program, `n.py`, was created and executed to demonstrate execution of `ls -l` from the child process.
- The parent process used `os.waitpid(pid, 0)` to wait for the child process to complete.

## Key Functions Used

| Function | Purpose |
|---|---|
| `os.fork()` | Creates a child process from the calling process. |
| `os.getpid()` | Returns the PID of the current process. |
| `os.execl()` | Replaces the current process with the program specified by the path and arguments. |
| `os.waitpid()` | Waits for a specified child process to change state; in this experiment, it is used to wait for the child to finish. |

## Discussion

In this experiment, two Python programs were executed to demonstrate process management in Linux. The `p.py` program created a child process using `fork()` and displayed the PIDs of both parent and child processes, while `n.py` used `execl()` to execute `ls -l` and `waitpid()` to synchronize the parent and child processes. The experiment provided practical understanding of process creation, execution, and parent-child synchronization.

## Note

Although the experiment title mentions system resource monitoring, the provided report demonstrates process creation, process execution, PID identification, and parent-child synchronization. It does not show a separate system resource monitoring command or procedure.
