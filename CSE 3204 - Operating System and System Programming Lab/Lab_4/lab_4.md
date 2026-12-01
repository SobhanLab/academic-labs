# Lab 04: Managing Linux Processes and Monitoring System Performance

## Objective

To compile and execute a C program using GCC, run a Python program, and demonstrate process creation in Linux using the `os.fork()` function.

## Commands and Their Functions

| Command | Description |
|---|---|
| `mkdir os_lab4` | Creates a new directory named `os_lab4`. |
| `cd os_lab4` | Changes the current working directory to `os_lab4`. |
| `gcc --version` | Displays the installed GCC compiler version. |
| `touch 1.c` | Creates an empty C source file named `1.c`. |
| `nano 1.c` | Opens `1.c` in the Nano text editor for writing or editing the C program. |
| `chmod u+x 1.c` | Grants execute permission to the owner of `1.c`. |
| `gcc 1.c -o 1 && ./1` | Compiles `1.c` into an executable named `1` and runs it if compilation succeeds. |
| `python3 --version` | Displays the installed Python version. |
| `touch p.py` | Creates an empty Python file named `p.py`. |
| `nano p.py` | Opens `p.py` in the Nano text editor for writing or editing the Python program. |
| `python3 p.py` | Executes the Python program. In this experiment, it demonstrates process creation using `os.fork()`. |

## Commands Practiced

The following sequence is based on the lab report's Code and Output section:

```bash
mkdir os_lab4
cd os_lab4

gcc --version

touch 1.c
nano 1.c
chmod u+x 1.c
gcc 1.c -o 1 && ./1

python3 --version
touch p.py
nano p.py
python3 p.py
```

## C Program: `1.c`

The C source code shown in Figure 2 (page 2) is:

```c
#include <stdio.h>

int main() {
    printf("Abdus Sobhan");
    return 0;
}
```

### Explanation

- `#include <stdio.h>` includes the standard input/output library.
- `int main()` defines the main function, where program execution begins.
- `printf("Abdus Sobhan");` prints the text `Abdus Sobhan`.
- `return 0;` indicates successful program termination.

The command `gcc 1.c -o 1` compiles the source file and creates an executable named `1`. The `&& ./1` part runs that executable only if compilation succeeds.

## Python Program: `p.py`

The Python source code shown in Figure 3 (page 2) is:

```python
import os

print("This is parent before creating child")

pid = os.fork()
print("Hello, World!")
```

### Explanation

- `import os` imports Python's operating-system interface module.
- `print("This is parent before creating child")` displays a message before the child process is created.
- `pid = os.fork()` creates a child process by duplicating the calling process. The returned value is stored in `pid`.
- `print("Hello, World!")` is reached by both the parent and child processes, so the message is displayed twice.

## Notes on the Demonstration

- The working directory `os_lab4` was created and opened.
- `gcc --version` was used to check the installed GCC compiler version.
- The C source file `1.c` was created and edited in Nano, then compiled and executed.
- `python3 --version` displayed Python version `3.12.3` in the report.
- The Python file `p.py` was created and edited in Nano.
- Running `python3 p.py` displayed `This is parent before creating child`, followed by `Hello, World!` twice. This demonstrates that both the parent and child processes continue executing the statement after `os.fork()`.

## Discussion

In this experiment, a C program was compiled and executed using GCC, and a Python program was executed using the Python interpreter. The `os.fork()` function was used to create a child process, resulting in the `Hello, World!` message being displayed twice by the parent and child processes. The experiment provided practical understanding of program execution and basic process creation in Linux.

## Note

Although the experiment title mentions system performance monitoring, the provided report demonstrates C compilation, Python execution, and process creation using `os.fork()`. No separate system performance monitoring command or procedure is shown in the report.
