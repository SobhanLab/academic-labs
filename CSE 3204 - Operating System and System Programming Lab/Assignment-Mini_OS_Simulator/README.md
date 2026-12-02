# Mini OS Simulator — Light Edition

Course: CSE 3203 — Operating System and System Programming

Student: Abdus Sobhan  
ID: 241311069

## Run on Windows

```bash
py -m pip install -r requirements.txt
py main.py
```

If `py` is unavailable, use `python` instead. Tkinter is included with most standard Python installations.

## Modules

1. CPU Scheduling: FCFS, SJF, Round Robin, Priority Scheduling.
2. Memory Management: First Fit, Best Fit, Worst Fit.
3. Page Replacement: FIFO, LRU, Optimal.
4. Process Synchronization: Producer-Consumer and Reader-Writer.
5. Deadlock Handling: Banker safety algorithm plus a separate deadlock-detection pass.
6. File Management: Sequential and Indexed Allocation.

This is a dark-theme clone of the completed Mini OS Simulator. The simulation logic, input layout, result reports, charting, screenshot capture, and numbered screenshot filenames are retained. Only the visual theme and student identity have been changed.

## Dependencies

- Python 3.10+
- Tkinter
- Matplotlib
- Pillow

The GUI should be run on Windows to verify local display and screenshot behavior.
