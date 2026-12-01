# Lab 03: File Manipulation, Permission Management, and Basic Shell Scripting in Linux

## Objective

To practice Linux file manipulation, modify file permissions using the `chmod` command, and create and execute a basic shell script.

## Commands and Their Functions

| Command | Description |
|---|---|
| `mkdir os_lab3` | Creates a new directory named `os_lab3`. |
| `cd os_lab3` | Changes the current working directory to `os_lab3`. |
| `touch file.txt` | Creates an empty text file named `file.txt`. |
| `ls -l` | Displays detailed file information, including permissions, owner, size, and modification date. |
| `chmod u+x file.txt` | Adds execute permission for the owner of `file.txt`. |
| `chmod g-w,o-r file.txt` | Removes write permission from the group and read permission from others. |
| `touch script.sh` | Creates an empty shell script file named `script.sh`. |
| `nano script.sh` | Opens `script.sh` in the Nano text editor for creating or editing the script. |
| `chmod u+x script.sh` | Adds execute permission for the owner of `script.sh`. |
| `./script.sh` | Runs the shell script in the current directory. |
| `touch newfile.txt` | Creates an empty file named `newfile.txt` (in this lab, this command is run by the script). |
| `chmod 721 newfile.txt` | Sets the file permissions to 721 (owner: read, write, execute; group: write; others: execute). |

## Commands Practiced

The following sequence follows the Code and Output section of the lab report:

```bash
mkdir os_lab3
cd os_lab3

touch file.txt
ls -l

chmod u+x file.txt
chmod g-w,o-r file.txt
ls -l

touch script.sh
nano script.sh

./script.sh
# The first attempt displayed: Permission denied

chmod u+x script.sh
./script.sh

ls -l
```

## Shell Script: `script.sh`

The script created in the experiment contains:

```bash
#!/bin/bash
echo "Welcome to the OS Lab 3"
echo "Enter Your Name: "
read name
echo "Welcome $name"

touch newfile.txt
chmod 721 newfile.txt
```

### Script Explanation

- `#!/bin/bash` specifies Bash as the interpreter.
- `echo` displays the given messages in the terminal.
- `read name` accepts the user's name as input and stores it in the variable `name`.
- `echo "Welcome $name"` displays a welcome message using the entered name.
- `touch newfile.txt` creates a new empty file.
- `chmod 721 newfile.txt` assigns the specified permissions to the new file.

## Notes on the Demonstration

- The experiment created the `os_lab3` directory and then created `file.txt` inside it.
- `ls -l` was used to inspect the file's initial permissions.
- `chmod u+x file.txt` added execute permission for the file owner.
- `chmod g-w,o-r file.txt` removed group write permission and others' read permission.
- The `script.sh` file was created and edited using Nano.
- The first attempt to run `./script.sh` resulted in `Permission denied` because the script did not yet have execute permission.
- After running `chmod u+x script.sh`, the script executed successfully.
- During execution, the script asked for a name, displayed a welcome message, created `newfile.txt`, and assigned it permission `721`.
- The final `ls -l` command displayed the files and their permissions.

## Understanding Permission Notation

Linux permissions are commonly represented by three groups:

| Permission group | Applies to |
|---|---|
| `u` | User (owner) |
| `g` | Group |
| `o` | Others |

The permission symbols are `r` (read), `w` (write), and `x` (execute).

For this experiment, `chmod 721 newfile.txt` assigns:

| Digit | Permission | Applies to |
|---|---|---|
| `7` | `rwx` | Owner |
| `2` | `-w-` | Group |
| `1` | `--x` | Others |

## Discussion

In this experiment, Linux file manipulation, permission management, and basic shell scripting were performed. Files were created and their permissions were modified using the `chmod` command. A shell script was then created and executed to accept user input, display a welcome message, create a new file, and assign specific permissions to it. This experiment provided practical knowledge of Linux file handling, permission management, and the basic use of shell scripting for task automation.
