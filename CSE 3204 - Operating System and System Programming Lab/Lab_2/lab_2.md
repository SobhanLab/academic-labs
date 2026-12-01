# Lab 02: Performing File and Directory Management Using Linux Commands

## Objective

To practice Linux commands for creating, organizing, viewing, editing, copying, and managing files and directories.

## Commands and Their Functions

| Command | Description |
|---|---|
| `mkdir <folder_name>` | Creates a new directory. |
| `mkdir -p <directory_path>` | Creates nested directories recursively, including parent directories when needed. |
| `cd <directory>` | Changes the current working directory. |
| `ls` | Lists files and directories in the current location. |
| `ls -l` | Displays detailed information about files and directories. |
| `ls -a` | Displays all files, including hidden files. |
| `touch <file_name>` | Creates an empty file. |
| `nano <file_name>` | Opens the Nano text editor to create or edit a file. |
| `cat <file_name>` | Displays the contents of a file. |
| `cp <source> <destination>` | Copies a file from one location or name to another. |
| `rm <file_name>` | Removes a file. |
| `tree <directory>` | Displays a directory structure in tree format. |
| `man <command>` | Displays the manual page for a command. |

## Commands Practiced

The following sequence is based on the lab report's Code and Output section:

```bash
mkdir os_lab2
cd os_lab2

mkdir fol1 fol2 fol3
mkdir -p fol1/a/b/c

tree fol1

touch file1.txt code.cpp
nano file1.txt
cat file1.txt

cp file1.txt file2.txt
cat file2.txt

ls
ls -l

touch .test.py
ls -a

man ls
```

## Notes on the Demonstration

- `mkdir os_lab2` created the main working directory, and `cd os_lab2` entered it.
- `mkdir fol1 fol2 fol3` created three directories.
- `mkdir -p fol1/a/b/c` created nested directories inside `fol1`.
- `tree fol1` displayed the nested directory structure. The output showed `fol1/a/b/c`.
- `touch file1.txt code.cpp` created two empty files.
- `nano file1.txt` opened the text editor. The report shows that the following information was entered into `file1.txt`:
  - Name: Abdus Sobhan
  - ID: 241311069
  - Dept of CSE, VU.
- `cat file1.txt` displayed the file contents.
- `cp file1.txt file2.txt` created a copy named `file2.txt`, and `cat file2.txt` displayed the copied contents.
- `ls` listed the visible files and directories.
- `ls -l` displayed detailed file and directory information.
- `touch .test.py` created a hidden file.
- `ls -a` displayed hidden files, including `.test.py`.
- `man ls` opened the manual page for the `ls` command.

## Additional Command in the Theory

The report also includes `rm <file_name>`, which removes a file. This command is listed in the theory section but is not shown in the Code and Output sequence.

## Discussion

In this experiment, we performed various file and directory management operations using Linux commands. We created directories and nested folders, generated files, edited and displayed file contents, copied files, viewed detailed and hidden files, and explored Linux manual pages. These commands are fundamental for efficiently managing the Linux file system and are widely used in system administration, programming, and software development.
