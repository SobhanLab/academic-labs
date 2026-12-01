# Lab 01: Introduction to Basic Bash Commands and File System Management

## Objective

To learn and practice basic Bash commands for navigating directories, creating and managing files and folders, viewing file contents, and deleting files or directories.

## Commands and Their Functions

| Command | Description |
|---|---|
| `whoami` | Displays the username of the currently logged-in user. |
| `pwd` | Shows the current working directory. |
| `ls` | Lists files and directories in the current location. |
| `cd <directory>` | Changes the current directory to the specified directory. |
| `cd ..` | Moves one level up to the parent directory. |
| `mkdir <folder_name>` | Creates a new directory. |
| `touch <file_name>` | Creates an empty file. |
| `cat <file_name>` | Displays the contents of a file. |
| `nano <file_name>` | Opens the Nano text editor to create or edit a file. |
| `rm <file_name>` | Deletes a file. |
| `rmdir <folder_name>` | Removes an empty directory. |
| `rm -rf <folder_name>` | Forcefully removes a directory and all its contents recursively. |

## Commands Practiced

The following sequence is taken from the lab report's Code and Output section:

```bash
whoami
pwd

mkdir lab_1
cd lab_1

mkdir fol1 fol2
ls

touch lab1.txt
nano lab1.txt
cat lab1.txt

rmdir fol1
cd ..
rm -rf lab_1

ls
```

## Notes on the Demonstration

- `whoami` displayed the logged-in username: `sobhan`.
- `pwd` displayed the home directory: `/home/sobhan`.
- `mkdir lab_1` created the `lab_1` directory.
- `mkdir fol1 fol2` created two directories inside `lab_1`.
- `touch lab1.txt` created an empty text file.
- `nano lab1.txt` opened the file in the Nano editor. The report then displayed the text `This txt file is created for OS lab report 1.` using `cat lab1.txt`.
- `rmdir fol1` removed the empty `fol1` directory.
- `rm -rf lab_1` removed the `lab_1` directory and its remaining contents.

> **Caution:** `rm -rf` deletes a directory and its contents recursively and forcefully. Check the target path carefully before running it.

## Discussion

In this experiment, we learned basic Linux commands for navigating directories, creating and deleting files and folders, viewing file contents, and editing files. These commands form the foundation of working in the Linux command-line environment and are useful for system administration, programming, and software development.
