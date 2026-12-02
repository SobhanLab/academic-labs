import tkinter as tk
import re
import os
from tkinter import ttk, messagebox
from collections import deque
from threading import Condition, Lock, Semaphore

try:
    from matplotlib.figure import Figure
    from matplotlib.backends.backend_tkagg import FigureCanvasTkAgg
    MATPLOTLIB = True
except ImportError:
    MATPLOTLIB = False

BG = '#FFFFFF'
CARD = '#F3F3F3'
INK = '#1F1F1F'
MUTED = '#616161'
BLUE = '#007ACC'
PALE = '#DCEEFF'
GREEN = '#16825D'
RED = '#C72E0F'

def format_table(headers, rows):
    """Return a readable bordered text table with aligned columns."""
    values = [[str(x) for x in row] for row in rows]
    heads = [str(x) for x in headers]
    widths = [max(len(heads[i]), *(len(row[i]) for row in values)) if values else len(heads[i])
              for i in range(len(heads))]
    border = '+' + '+'.join('-' * (w + 2) for w in widths) + '+'
    def render(row):
        return '| ' + ' | '.join(str(row[i]).ljust(widths[i]) for i in range(len(widths))) + ' |'
    return '\n'.join([border, render(heads), border] + [render(row) for row in values] + [border])

MODULES = {
    '1': ('CPU Scheduling', ['FCFS', 'SJF', 'Round Robin', 'Priority Scheduling']),
    '2': ('Memory Management', ['First Fit', 'Best Fit', 'Worst Fit']),
    '3': ('Page Replacement', ['FIFO', 'LRU', 'Optimal']),
    '4': ('Process Synchronization', ['Producer-Consumer', 'Reader-Writer']),
    '5': ('Deadlock Handling', ["Banker's Algorithm"]),
    '6': ('File Management', ['Sequential Allocation', 'Indexed Allocation']),
}

class BoundedBufferMonitor:
    """Monitor-style wrapper that protects the shared bounded buffer."""
    def __init__(self, capacity):
        self.capacity = capacity
        self.buffer = deque()
        self.condition = Condition(Lock())

    def put(self, item):
        # Monitor entry procedure: wait while the bounded buffer is full.
        with self.condition:
            while len(self.buffer) >= self.capacity:
                self.condition.wait()
            self.buffer.append(item)
            self.condition.notify_all()

    def get(self):
        # Monitor entry procedure: wait while the bounded buffer is empty.
        with self.condition:
            while not self.buffer:
                self.condition.wait()
            item = self.buffer.popleft()
            self.condition.notify_all()
            return item


HELP = {
    ('1','FCFS'): 'Enter one process per line: PID Arrival_Time Burst_Time Priority. Lower priority number means higher priority. Example:\nPID   AT  BT  Priority\nP1    0   8   2\nP2    1   2   1\nP3    2   4   3\nP4    3   1   2',
    ('1','SJF'): 'Enter one process per line: PID Arrival_Time Burst_Time Priority. Priority is accepted for the required process input; SJF selects by shortest burst. Example:\nP1  0  8  2\nP2  1  2  1\nP3  2  4  3\nP4  3  1  2',
    ('1','Round Robin'): 'Enter one process per line: PID Arrival_Time Burst_Time Priority. Time quantum must be a positive integer. Example:\nP1  2  10  2\nP2  0  5   1\nP3  1  8   3',
    ('1','Priority Scheduling'): 'Enter one process per line: PID Arrival_Time Burst_Time Priority. Non-preemptive priority scheduling; lower numeric value means higher priority. Example:\nP1  0  8  2\nP2  1  2  1\nP3  2  4  3\nP4  3  1  2',
    ('2','First Fit'): 'Enter memory block sizes and process sizes in KB, separated by spaces.',
    ('2','Best Fit'): 'Enter memory block sizes and process sizes in KB, separated by spaces.',
    ('2','Worst Fit'): 'Enter memory block sizes and process sizes in KB, separated by spaces.',
    ('3','FIFO'): 'Enter page numbers separated by spaces. Number of frames must be a positive integer.',
    ('3','LRU'): 'Enter page numbers separated by spaces. Number of frames must be a positive integer.',
    ('3','Optimal'): 'Enter page numbers separated by spaces. Number of frames must be a positive integer. Optimal replaces the page whose next use is farthest in the future.',
    ('4','Producer-Consumer'): 'Set a positive buffer capacity. Enter items separated by spaces. Demonstrates bounded-buffer synchronization using mutex and empty/full semaphores.',
    ('4','Reader-Writer'): 'Reader count: positive integer\nWriter count: positive integer\nThis demonstrates the reader-preference solution using a mutex and shared resource lock.',
    ('5',"Banker's Algorithm"): 'Enter one process per row. Separate resource values with spaces. Allocation and Maximum matrices must have matching dimensions. Available vector: enter resource values separated by spaces.',
    ('6','Sequential Allocation'): 'Enter one file per line as: filename number_of_blocks. Use spaces between values.',
    ('6','Indexed Allocation'): 'Enter one file per line as: filename number_of_data_blocks. Use spaces between values.',
}

class ResultWindow(tk.Toplevel):
    def __init__(self, master, title, report, chart=None):
        super().__init__(master)
        self.title(title)
        self.result_title = title
        self.result_report = report
        self.configure(bg=BG)
        # Use the real operating-system window frame. A custom title bar made
        # with overrideredirect() bypasses Windows window management and caused
        # the popup to maximize and the fake minimize button to fail.
        # A normal Toplevel gives Windows a genuine minimize/restore control.
        sw, sh = self.winfo_screenwidth(), self.winfo_screenheight()
        win_w = min(sw - 60, max(760, int(sw * 0.72)))
        win_h = min(sh - 100, max(560, int(sh * 0.74)))
        pos_x = max(10, (sw - win_w) // 2)
        pos_y = max(10, (sh - win_h) // 2)
        self.geometry(f'{win_w}x{win_h}+{pos_x}+{pos_y}')
        self.minsize(min(700, win_w), min(500, win_h))
        self.resizable(True, True)

        top = tk.Frame(self, bg=CARD, padx=22, pady=12)
        top.pack(fill='x', padx=14, pady=(14,8))

        heading_row = tk.Frame(top, bg=CARD)
        heading_row.pack(fill='x')
        tk.Label(heading_row, text=title, bg=CARD, fg=INK,
                 font=('Segoe UI',16,'bold')).pack(side='left', anchor='w')

        actions = tk.Frame(heading_row, bg=CARD)
        actions.pack(side='right')
        tk.Button(
            actions, text='Save Screenshot', command=self.save_chart,
            bg=BLUE, fg='#1F1F1F', activebackground=BLUE,
            activeforeground='#1F1F1F', bd=0, padx=14, pady=7,
            font=('Segoe UI',9,'bold'), cursor='hand2'
        ).pack(side='left', padx=(0,8))
        tk.Button(
            actions, text='Copy Screenshot', command=self.copy_chart,
            bg='#E8E8E8', fg=INK, activebackground='#D6EBFF',
            bd=0, padx=14, pady=7, font=('Segoe UI',9,'bold'),
            cursor='hand2'
        ).pack(side='left')

        tk.Label(top, text='Simulation results', bg=CARD, fg=MUTED,
                 font=('Segoe UI',9)).pack(anchor='w', pady=(2,0))

        body = tk.Frame(self, bg=CARD, padx=14, pady=12)
        body.pack(fill='both', expand=True, padx=14, pady=(0,14))

        # Size the report Text widget to its actual content whenever it fits.
        # The previous hard cap of 15 lines forced a scrollbar even when the
        # maximized result window had substantial unused vertical space.
        report_lines = max(1, len(report.rstrip().splitlines()))
        # Use the compact popup's height, leaving room for its header and chart.
        popup_h = min(self.winfo_screenheight() - 100,
                      max(560, int(self.winfo_screenheight() * 0.74)))
        reserved_px = 365 if chart and MATPLOTLIB else 190
        line_px = 19
        max_visible_lines = max(6, int((popup_h - reserved_px) / line_px))
        report_height = min(max(report_lines, 5), max_visible_lines)
        report_frame = tk.Frame(body, bg=CARD)
        report_frame.pack(fill='x', expand=False)
        text = tk.Text(report_frame, wrap='none', height=report_height,
                       font=('Consolas',11), bg='#FFFFFF', fg=INK,
                       relief='flat', padx=10, pady=8)
        text.pack(side='left', fill='x', expand=True)
        if report_lines > report_height:
            sy = ttk.Scrollbar(report_frame, orient='vertical', command=text.yview)
            text.configure(yscrollcommand=sy.set)
            sy.pack(side='right', fill='y')
        text.insert('1.0', report)
        text.configure(state='disabled')

        self.figure = None
        self.chart_frame = None
        self.chart_widget = None
        self.chart_visible = True
        if chart and MATPLOTLIB:
            # Keep the chart and its controls together in a half-screen panel.
            # The controls sit directly above the plot, like Matplotlib's toolbar.
            panel_width = max(560, int(self.winfo_screenwidth() * 0.52))
            self.chart_frame = tk.Frame(body, bg=CARD, width=panel_width, height=270)
            self.chart_frame.pack(anchor='w', fill='none', expand=False, pady=(8,0))
            self.chart_frame.pack_propagate(False)

            self.figure = Figure(figsize=(6.2,2.05), dpi=100)
            ax = self.figure.add_subplot(111)
            chart(ax)
            self.figure.set_facecolor(BG)
            ax.set_facecolor(CARD)
            ax.title.set_color(INK)
            ax.xaxis.label.set_color(MUTED)
            ax.yaxis.label.set_color(MUTED)
            ax.tick_params(colors=MUTED)
            for spine in ax.spines.values():
                spine.set_color('#B8B8B8')
            self.figure.tight_layout(pad=1.0)
            canvas = FigureCanvasTkAgg(self.figure, master=self.chart_frame)
            canvas.draw()
            self.chart_widget = canvas.get_tk_widget()
            self.chart_widget.pack(side='top', fill='both', expand=True)

    def capture_result_screenshot(self):
        """Render the complete result report and chart to one image.

        Do not use screen-coordinate capture here: Windows DPI scaling and the
        visible window viewport can crop the bottom of the chart. Instead,
        compose the report text and the Matplotlib figure at their full sizes.
        """
        from PIL import Image, ImageDraw, ImageFont
        from io import BytesIO

        self.update_idletasks()
        width = max(1100, self.winfo_screenwidth())
        margin = 28
        gap = 18
        titlebar_h = 42
        header_h = 112
        report_pad_x = 22
        report_pad_y = 18

        def get_font(name, size):
            candidates = [
                rf"C:\\Windows\\Fonts\\{name}",
                f"/usr/share/fonts/truetype/dejavu/{name}",
            ]
            for candidate in candidates:
                try:
                    return ImageFont.truetype(candidate, size)
                except Exception:
                    pass
            return ImageFont.load_default()

        title_font = get_font("segoeuib.ttf", 28)
        subtitle_font = get_font("segoeui.ttf", 17)
        report_font = get_font("consola.ttf", 19)
        titlebar_font = get_font("segoeui.ttf", 16)

        # Measure report lines so every line is included in the exported image.
        lines = self.result_report.splitlines() or [""]
        line_height = max(25, report_font.getbbox("Ag")[3] + 7)
        report_width = width - margin * 2
        report_h = report_pad_y * 2 + len(lines) * line_height

        chart_image = None
        chart_w = chart_h = 0
        if self.figure is not None:
            buf = BytesIO()
            # Keep the chart at approximately half the screen width, as requested.
            dpi = 130
            fig_w = max(6.0, (width * 0.52) / dpi)
            original_size = self.figure.get_size_inches().copy()
            try:
                self.figure.set_size_inches(fig_w, 2.25, forward=False)
                self.figure.savefig(buf, format="png", dpi=dpi,
                                    bbox_inches="tight", facecolor="#F3F3F3")
            finally:
                self.figure.set_size_inches(*original_size, forward=False)
            buf.seek(0)
            chart_image = Image.open(buf).convert("RGB")
            chart_w, chart_h = chart_image.size

        chart_gap = 20 if chart_image is not None else 0
        total_h = (titlebar_h + 12 + header_h + gap + report_h +
                   chart_gap + chart_h + margin)
        canvas = Image.new("RGB", (width, total_h), "#FFFFFF")
        draw = ImageDraw.Draw(canvas)

        # Title bar and title/header area.
        draw.rectangle((0, 0, width, titlebar_h), fill="#E8E8E8")
        draw.text((margin, 10), self.result_title, font=titlebar_font,
                  fill="#1F1F1F")
        y = titlebar_h + 12
        draw.rectangle((margin, y, width-margin, y+header_h), fill="#F3F3F3")
        draw.text((margin+24, y+18), self.result_title, font=title_font,
                  fill="#1F1F1F")
        draw.text((margin+24, y+66), "Simulation results",
                  font=subtitle_font, fill="#616161")

        # Full report card.
        y += header_h + gap
        draw.rectangle((margin, y, width-margin, y+report_h), fill="#FFFFFF")
        ty = y + report_pad_y
        for line in lines:
            draw.text((margin+report_pad_x, ty), line,
                      font=report_font, fill="#1F1F1F")
            ty += line_height

        # Full chart, not just the part currently visible in the window.
        if chart_image is not None:
            y += report_h + chart_gap
            canvas.paste(chart_image, (margin+10, y))

        return canvas

    def save_chart(self):
        # Kept under the existing callback name; now saves the full result-window screenshot.
        try:
            screenshot = self.capture_result_screenshot()
            from tkinter import filedialog
            # Use the module number and the algorithm's position within that
            # module, e.g. Module 1 / FCFS -> 1.1_FCFS.png.
            match = re.match(r'\s*Module\s+(\d+)\s*[•-]\s*(.+?)\s*$', self.result_title, re.I)
            if match:
                module_no, algorithm_name = match.groups()
                module_key = str(int(module_no))
                algorithms = MODULES.get(module_key, (None, []))[1]
                algorithm_index = next(
                    (i for i, item in enumerate(algorithms, 1)
                     if item.casefold() == algorithm_name.casefold()),
                    1
                )
                safe_algorithm = re.sub(r'[^A-Za-z0-9_-]+', '_', algorithm_name).strip('_')
                suggested_name = f'{module_no}.{algorithm_index}_{safe_algorithm}.png'
            else:
                suggested_name = 'simulation_result_screenshot.png'

            path = filedialog.asksaveasfilename(
                parent=self, title='Save full result screenshot',
                defaultextension='.png',
                filetypes=[('PNG image','*.png'),('JPEG image','*.jpg')],
                initialfile=suggested_name)
            if not path:
                return
            screenshot.save(path)
            messagebox.showinfo('Saved', f'Full result screenshot saved:\n{path}', parent=self)
        except Exception as exc:
            messagebox.showerror('Save failed', str(exc), parent=self)

    def copy_chart(self):
        # Copy the entire result window to the Windows clipboard.
        try:
            import ctypes
            import struct
            im = self.capture_result_screenshot()
            width, height = im.size
            row_bytes = width * 3
            padding = (4 - row_bytes % 4) % 4
            pixels = b''.join(
                im.crop((0, y, width, y+1)).tobytes() + b'\x00' * padding
                for y in range(height-1, -1, -1))
            header = struct.pack('<IiiHHIIiiII', 40, width, height, 1, 24,
                                 0, len(pixels), 0, 0, 0, 0)
            dib = header + pixels

            if os.name != 'nt':
                raise RuntimeError('Copying screenshots to clipboard is supported on Windows.')
            user32 = ctypes.windll.user32
            kernel32 = ctypes.windll.kernel32
            GMEM_MOVEABLE = 0x0002
            CF_DIB = 8
            kernel32.GlobalAlloc.restype = ctypes.c_void_p
            kernel32.GlobalAlloc.argtypes = [ctypes.c_uint, ctypes.c_size_t]
            kernel32.GlobalLock.restype = ctypes.c_void_p
            kernel32.GlobalLock.argtypes = [ctypes.c_void_p]
            kernel32.GlobalUnlock.argtypes = [ctypes.c_void_p]
            kernel32.GlobalFree.argtypes = [ctypes.c_void_p]
            user32.OpenClipboard.argtypes = [ctypes.c_void_p]
            user32.SetClipboardData.argtypes = [ctypes.c_uint, ctypes.c_void_p]
            user32.SetClipboardData.restype = ctypes.c_void_p

            handle = kernel32.GlobalAlloc(GMEM_MOVEABLE, len(dib))
            if not handle:
                raise RuntimeError('Could not allocate clipboard memory.')
            ptr = kernel32.GlobalLock(handle)
            if not ptr:
                kernel32.GlobalFree(handle)
                raise RuntimeError('Could not lock clipboard memory.')
            ctypes.memmove(ptr, dib, len(dib))
            kernel32.GlobalUnlock(handle)

            if not user32.OpenClipboard(self.winfo_id()):
                kernel32.GlobalFree(handle)
                raise RuntimeError('Could not open the clipboard.')
            try:
                user32.EmptyClipboard()
                if not user32.SetClipboardData(CF_DIB, handle):
                    kernel32.GlobalFree(handle)
                    raise RuntimeError('Could not copy the screenshot.')
                handle = None  # Clipboard owns the memory now.
            finally:
                user32.CloseClipboard()
            messagebox.showinfo('Copied', 'Full result screenshot copied to clipboard.', parent=self)
        except Exception as exc:
            messagebox.showerror('Copy failed', str(exc), parent=self)

class MiniOSApp(tk.Tk):
    def __init__(self):
        super().__init__()
        self.title('Mini OS Simulator by Abdus Sobhan')
        self.geometry('1320x900')
        self.minsize(1120,760)
        self.configure(bg=BG)
        self.style = ttk.Style(self)
        try: self.style.theme_use('clam')
        except tk.TclError: pass
        self.style.configure('TCombobox', padding=7, fieldbackground='#FFFFFF', background='#E8E8E8', foreground='#1F1F1F', arrowcolor='#616161')
        self.style.configure('Treeview', rowheight=34, font=('Segoe UI',11), background='#FFFFFF', foreground='#1F1F1F', fieldbackground='#FFFFFF')
        self.style.map('Treeview', background=[('selected', '#DCEEFF')], foreground=[('selected', '#1F1F1F')])
        self.style.configure('Treeview.Heading', font=('Segoe UI',11,'bold'))
        self.selected_module = '1'
        self.selected_algorithm = 'FCFS'
        self.build_shell()
        self.show_module('1')

    def build_shell(self):
        header = tk.Frame(self, bg=CARD, height=76, padx=26)
        header.pack(fill='x'); header.pack_propagate(False)
        tk.Label(header, text='◈  MINI OS SIMULATOR  |  Abdus Sobhan', bg=CARD, fg=INK, font=('Segoe UI',18,'bold')).pack(side='left', pady=18)
        shell = tk.Frame(self, bg=BG)
        shell.pack(fill='both', expand=True)
        self.sidebar = tk.Frame(shell, bg='#F3F3F3', width=245, padx=14, pady=18)
        self.sidebar.pack(side='left', fill='y'); self.sidebar.pack_propagate(False)
        tk.Label(self.sidebar, text='SIMULATION MODULES', bg='#F3F3F3', fg=MUTED, font=('Segoe UI',9,'bold')).pack(anchor='w', padx=10, pady=(4,14))
        self.nav_buttons = {}
        for key,(name,_) in MODULES.items():
            b = tk.Button(self.sidebar, text=f'{key}   {name}', anchor='w', padx=12, pady=12, bd=0, relief='flat', bg='#F3F3F3', fg=INK, activebackground=PALE, activeforeground=BLUE, font=('Segoe UI',10,'bold'), command=lambda k=key:self.show_module(k), cursor='hand2')
            b.pack(fill='x', pady=3); self.nav_buttons[key] = b
        identity = tk.Frame(self.sidebar, bg='#FFFFFF', padx=12, pady=14,
                            highlightbackground='#D4D4D4', highlightthickness=1)
        identity.pack(side='bottom', fill='x', padx=2, pady=(12,4))
        tk.Label(identity, text='STUDENT INFORMATION', bg='#FFFFFF', fg=BLUE,
                 font=('Segoe UI',8,'bold')).pack(anchor='w', pady=(0,8))
        tk.Label(identity, text='Name: Abdus Sobhan', bg='#FFFFFF', fg=INK,
                 font=('Segoe UI',9,'bold'), anchor='w', justify='left').pack(anchor='w')
        tk.Label(identity, text='ID: 241311069', bg='#FFFFFF', fg=MUTED,
                 font=('Segoe UI',9), anchor='w').pack(anchor='w', pady=(4,0))
        self.content = tk.Frame(shell, bg=BG, padx=28, pady=24)
        self.content.pack(side='left', fill='both', expand=True)

    def show_module(self, key):
        self.selected_module = key
        for k,b in self.nav_buttons.items(): b.configure(bg=PALE if k==key else '#F3F3F3', fg=BLUE if k==key else INK)
        for w in self.content.winfo_children(): w.destroy()
        name, algorithms = MODULES[key]
        tk.Label(self.content, text=f'Module {key}', bg=BG, fg=BLUE, font=('Segoe UI',10,'bold')).pack(anchor='w')
        tk.Label(self.content, text=name, bg=BG, fg=INK, font=('Segoe UI',28,'bold')).pack(anchor='w', pady=(3,3))
        tk.Label(self.content, text='Choose an algorithm, provide input values, and run the simulation.', bg=BG, fg=MUTED, font=('Segoe UI',10)).pack(anchor='w', pady=(0,20))
        # Pack the action footer first with side='bottom' so it reserves visible space.
        # This prevents tall forms (especially Banker's Algorithm) from pushing Run off-screen.
        bottom = tk.Frame(self.content, bg=BG)
        bottom.pack(side='bottom', fill='x', pady=(10,0))
        tk.Button(bottom, text='↻  Reset Inputs', command=self.render_inputs, bg='#E8E8E8', fg=INK, bd=0, padx=22, pady=12, font=('Segoe UI',11,'bold'), cursor='hand2').pack(side='left')
        tk.Button(bottom, text='▶  Run Simulation', command=self.run_simulation, bg=BLUE, fg='#1F1F1F', activebackground='#005A9E', activeforeground='#1F1F1F', bd=0, padx=28, pady=12, font=('Segoe UI',12,'bold'), cursor='hand2').pack(side='right')

        panel = tk.Frame(self.content, bg=CARD, padx=28, pady=26, highlightbackground='#D4D4D4', highlightthickness=1)
        panel.pack(fill='both', expand=True)
        tk.Label(panel, text='ALGORITHM', bg=CARD, fg=MUTED, font=('Segoe UI',11,'bold')).pack(anchor='w')
        self.algorithm_var = tk.StringVar(value=algorithms[0])
        combo = ttk.Combobox(panel, textvariable=self.algorithm_var, values=algorithms, state='readonly', width=42, font=('Segoe UI',12))
        combo.pack(anchor='w', pady=(7,18)); combo.bind('<<ComboboxSelected>>', self.algorithm_changed)
        self.input_frame = tk.Frame(panel, bg=CARD)
        self.input_frame.pack(fill='both', expand=True)
        self.fields = {}
        self.render_inputs()

    def algorithm_changed(self, _=None): self.render_inputs()

    def render_inputs(self):
        for w in self.input_frame.winfo_children():
            w.destroy()
        self.fields = {}
        key = (self.selected_module, self.algorithm_var.get())
        help_text = HELP[key]
        tk.Label(self.input_frame, text='INPUT PARAMETERS', bg=CARD, fg=MUTED,
                 font=('Segoe UI',11,'bold')).pack(anchor='w', pady=(0,10))
        specs = self.input_specs(key)

        if self.selected_module == '1' and self.algorithm_var.get() == 'Round Robin':
            # Put the process table and time quantum side by side to avoid pushing the latter
            # below the visible area on standard laptop displays.
            columns = tk.Frame(self.input_frame, bg=CARD)
            columns.pack(fill='x', expand=False)
            for index, (label, default, height) in enumerate(specs):
                wrap = tk.Frame(columns, bg=CARD)
                wrap.pack(side='left', fill='both', expand=(index == 0), padx=(0,14))
                tk.Label(wrap, text=label, bg=CARD, fg=INK, font=('Segoe UI',10,'bold'),
                         justify='left', anchor='w', wraplength=460).pack(anchor='w', pady=(0,6))
                if height > 1:
                    widget = tk.Text(wrap, width=48, height=8, wrap='none',
                                     font=('Consolas',12), bg='#FFFFFF', fg=INK,
                                     relief='solid', bd=1, padx=9, pady=8)
                    widget.insert('1.0', default)
                    widget.pack(anchor='w', fill='x', expand=True)
                else:
                    widget = tk.Entry(wrap, width=18, font=('Segoe UI',13),
                                      bg='#FFFFFF', fg=INK, relief='solid', bd=1)
                    widget.insert(0, default)
                    widget.pack(anchor='w', ipady=11)
                self.fields[label] = widget
        elif self.selected_module == '5':
            # Banker inputs use a 2x2 grid to keep all four inputs visible.
            columns = tk.Frame(self.input_frame, bg=CARD)
            columns.pack(fill='x', expand=False)
            for index, (label, default, height) in enumerate(specs):
                row, col = divmod(index, 2)
                wrap = tk.Frame(columns, bg=CARD)
                wrap.grid(row=row, column=col, sticky='nsew', padx=(0,12), pady=(0,10))
                columns.grid_columnconfigure(col, weight=1)
                tk.Label(wrap, text=label, bg=CARD, fg=INK, font=('Segoe UI',10,'bold'),
                         justify='left', anchor='w', wraplength=440, height=2).pack(anchor='w', fill='x', pady=(0,6))
                if height > 1:
                    widget = tk.Text(wrap, width=34, height=5, wrap='none',
                                     font=('Consolas',11), bg='#FFFFFF', fg=INK,
                                     relief='solid', bd=1, padx=8, pady=8)
                    widget.insert('1.0', default)
                    widget.pack(anchor='w', fill='x', expand=True)
                else:
                    widget = tk.Entry(wrap, width=34, font=('Segoe UI',12),
                                      bg='#FFFFFF', fg=INK, relief='solid', bd=1)
                    widget.insert(0, default)
                    widget.pack(anchor='w', fill='x', ipady=8)
                self.fields[label] = widget
        else:
            for label, default, height in specs:
                wrap = tk.Frame(self.input_frame, bg=CARD)
                wrap.pack(fill='x', pady=5)
                tk.Label(wrap, text=label, bg=CARD, fg=INK,
                         font=('Segoe UI',11,'bold')).pack(anchor='w', pady=(0,6))
                if height > 1:
                    widget = tk.Text(wrap, width=52, height=height, wrap='none',
                                     font=('Consolas',13), bg='#FFFFFF', fg=INK,
                                     relief='solid', bd=1, padx=10, pady=8)
                    widget.insert('1.0', default)
                    widget.pack(anchor='w')
                else:
                    widget = tk.Entry(wrap, width=52, font=('Segoe UI',13),
                                      bg='#FFFFFF', fg=INK, relief='solid', bd=1)
                    widget.insert(0, default)
                    widget.pack(anchor='w', ipady=11)
                self.fields[label] = widget

        tk.Label(self.input_frame, text=help_text, bg='#F0F6FC', fg=MUTED,
                 justify='left', anchor='w', padx=16, pady=13,
                 font=('Segoe UI',11), wraplength=max(500, self.winfo_width()-420)).pack(fill='x', pady=(10,0))

    def input_specs(self, key):
        k, a = key
        if k=='1':
            base=[('Processes — Arrival Time (AT), Burst Time (BT), and Priority', 'PID  AT  BT  Priority\nP1   0   8   2\nP2   1   2   1\nP3   2   4   3\nP4   3   1   2', 9)]
            if a=='Round Robin': base.append(('Time quantum', '3', 1))
            return base
        if k=='2': return [('Memory blocks (KB) — separate sizes with spaces', '100  500  200  300  600', 1), ('Process sizes (KB) — separate sizes with spaces', '212  417  112  426', 1)]
        if k=='3': return [('Reference string — separate page numbers with spaces', '1  2  3  4  1  2  5  1  2  3  4  5', 2), ('Number of frames', '3', 1)]
        if k=='4':
            if a=='Producer-Consumer': return [('Buffer capacity','3',1),('Items to produce — separate items with spaces','A  B  C  D  E',2)]
            return [('Reader count','3',1),('Writer count','2',1)]
        if k=='5': return [
            ('Allocation matrix — one process per line; resource values separated by spaces','0  1  0\n2  0  0\n3  0  2\n2  1  1\n0  0  2',7),
            ('Maximum matrix — same row and column order as Allocation matrix','7  5  3\n3  2  2\n9  0  2\n2  2  2\n4  3  3',7),
            ('Available vector — separate resource values with spaces','3  3  2',1),
            ('Current Request matrix — outstanding requests; same dimensions as Allocation','0  0  0\n0  0  0\n0  0  0\n0  0  0\n0  0  0',7)
        ]
        return [('Disk size (blocks)','32',1),('Files — one file per line: filename number_of_blocks','FileA  4\nFileB  3\nFileC  2',7)]

    def get(self, label):
        w=self.fields[label]
        return w.get('1.0','end').strip() if isinstance(w,tk.Text) else w.get().strip()

    @staticmethod
    def ints(s): return [int(x) for x in re.split(r'[\s,]+', s.strip()) if x]
    @staticmethod
    def rows(s, ncols=None):
        out=[]
        for line in s.splitlines():
            if not line.strip(): continue
            row=[int(x) for x in re.split(r'[\s,]+', line.strip()) if x]
            if ncols is not None and len(row)!=ncols: raise ValueError('Matrix rows must have the same number of resource columns.')
            out.append(row)
        return out

    def run_simulation(self):
        try:
            k=self.selected_module; a=self.algorithm_var.get()
            report, chart = self.compute(k,a)
            ResultWindow(self, f'Module {k} • {a}', report, chart)
        except Exception as e:
            messagebox.showerror('Input / Simulation Error', str(e), parent=self)

    def compute(self,k,a):
        if k=='1': return self.cpu(a)
        if k=='2': return self.memory(a)
        if k=='3': return self.pages(a)
        if k=='4': return self.sync(a)
        if k=='5': return self.banker()
        if k=='6': return self.filesim(a)

    def cpu(self,a):
        procs=[]
        raw=self.get('Processes — Arrival Time (AT), Burst Time (BT), and Priority')
        for line in raw.splitlines():
            if not line.strip(): continue
            parts=[x for x in re.split(r'[\s,]+', line.strip()) if x]
            if parts and parts[0].upper() in ('AT','PID','PN','PROCESS','PROCESSES'): continue
            if parts and all(set(token) <= {'-'} for token in parts): continue
            if len(parts) != 4:
                raise ValueError('Every process must include PID, Arrival Time, Burst Time, and Priority. Example: P1 0 8 2.')
            pid=parts[0].rstrip(':'); at,bt,priority=int(parts[1]),int(parts[2]),int(parts[3])
            if at<0 or bt<=0 or priority<0: raise ValueError('Arrival time and priority must be >= 0; burst time must be > 0.')
            procs.append({'id':pid,'at':at,'bt':bt,'priority':priority})
        if not procs: raise ValueError('Enter at least one process.')
        if len({p['id'] for p in procs})!=len(procs): raise ValueError('Process IDs must be unique.')
        remaining={p['id']:p['bt'] for p in procs}; completion={}; gantt=[]; time=0
        if a in ('FCFS','SJF','Priority Scheduling'):
            waiting=procs.copy()
            while waiting:
                ready=[p for p in waiting if p['at']<=time]
                if not ready:
                    nxt=min(p['at'] for p in waiting); gantt.append(('Idle',time,nxt)); time=nxt; continue
                if a=='FCFS': p=min(ready,key=lambda x:(x['at'],procs.index(x)))
                elif a=='SJF': p=min(ready,key=lambda x:(x['bt'],x['at'],procs.index(x)))
                else: p=min(ready,key=lambda x:(x['priority'],x['at'],procs.index(x)))
                waiting.remove(p); st=time; time+=p['bt']; completion[p['id']]=time; gantt.append((p['id'],st,time))
        else:
            tq=int(self.get('Time quantum'))
            if tq<=0: raise ValueError('Time quantum must be greater than zero.')
            ordered=sorted(procs,key=lambda x:x['at']); q=deque(); i=0
            while i<len(ordered) or q:
                if not q and i<len(ordered) and time<ordered[i]['at']:
                    gantt.append(('Idle',time,ordered[i]['at'])); time=ordered[i]['at']
                while i<len(ordered) and ordered[i]['at']<=time: q.append(ordered[i]['id']); i+=1
                if not q: continue
                pid=q.popleft(); st=time; run=min(tq,remaining[pid]); time+=run; remaining[pid]-=run; gantt.append((pid,st,time))
                while i<len(ordered) and ordered[i]['at']<=time: q.append(ordered[i]['id']); i+=1
                if remaining[pid]>0: q.append(pid)
                else: completion[pid]=time
        rows=[]; tats=[]; wts=[]
        for pr in procs:
            ct=completion[pr['id']]; tat=ct-pr['at']; wt=tat-pr['bt']; tats.append(tat); wts.append(wt)
            rows.append([pr['id'],pr['at'],pr['bt'],pr['priority'],ct,tat,wt])
        lines=[f'{a.upper()} PROCESS RESULTS',format_table(['PID','AT','BT','PRIORITY','CT','TURNAROUND TIME','WAITING TIME'],rows)]
        lines += ['',f'Average Turnaround Time: {sum(tats)/len(tats):.2f}',f'Average Waiting Time: {sum(wts)/len(wts):.2f}','','GANTT CHART']
        lines.append(' | '.join(x[0] for x in gantt)); lines.append('   '.join(str(gantt[0][1]) if i==0 else str(x[2]) for i,x in enumerate(gantt)))
        def chart(ax):
            for pid,st,en in gantt:
                ax.barh(0,en-st,left=st,edgecolor='#1F1F1F',color='#007ACC' if pid!='Idle' else '#D6EBFF'); ax.text((st+en)/2,0,pid,ha='center',va='center',fontsize=9)
            bounds=sorted({v for _,st,en in gantt for v in (st,en)}); ax.set_xticks(bounds); ax.set_xlim(min(bounds),max(bounds) if max(bounds)>min(bounds) else min(bounds)+1); ax.set_yticks([]); ax.set_xlabel('CPU time'); ax.set_title('Gantt Chart'); ax.grid(axis='x',alpha=.2)
        return '\n'.join(lines),chart

    def memory(self,a):
        blocks=self.ints(self.get('Memory blocks (KB) — separate sizes with spaces')); sizes=self.ints(self.get('Process sizes (KB) — separate sizes with spaces'))
        if not blocks or not sizes or any(x<=0 for x in blocks+sizes): raise ValueError('Block and process sizes must be positive.')
        free=blocks.copy(); alloc=[]; frag=0; rows=[]; lines=[f'{a.upper()} ALLOCATION']
        for i,size in enumerate(sizes):
            candidates=[j for j,b in enumerate(free) if b>=size]
            if not candidates: alloc.append(None); rows.append([f'P{i+1}',size,'Not allocated','-']); continue
            if a=='First Fit': j=candidates[0]
            elif a=='Best Fit': j=min(candidates,key=lambda x:free[x])
            else: j=max(candidates,key=lambda x:free[x])
            rem=free[j]-size; frag+=rem; alloc.append((j,size,rem)); free[j]=0
            rows.append([f'P{i+1}',size,f'B{j+1}',f'{rem} KB'])
        lines.append(format_table(['PROCESS','SIZE (KB)','BLOCK','INTERNAL FRAGMENTATION'],rows))
        lines += ['',f'Total internal fragmentation (unused space in allocated blocks): {frag} KB','', 'MEMORY BLOCK STATUS']
        status_rows=[]
        for i,b in enumerate(blocks):
            found=next((x for x in alloc if x and x[0]==i),None)
            status_rows.append([f'B{i+1}',f'{b} KB',f'P{alloc.index(found)+1}' if found else '-',f'{found[2]} KB' if found else '-', 'ALLOCATED' if found else 'FREE'])
        lines.append(format_table(['BLOCK','CAPACITY','PROCESS','UNUSED','STATUS'],status_rows))
        def chart(ax):
            left=0
            for i,b in enumerate(blocks):
                used=next((x for x in alloc if x and x[0]==i),None); color='#16825D' if used else '#D4D4D4'
                ax.barh(0,b,left=left,color=color,edgecolor='#1F1F1F'); ax.text(left+b/2,0,f'B{i+1}\n{b} KB',ha='center',va='center',fontsize=8); left+=b
            ax.set_yticks([]); ax.set_xlabel('Memory size (KB)'); ax.set_title('Memory Block Visualization')
        return '\n'.join(lines),chart

    def pages(self,a):
        refs=self.ints(self.get('Reference string — separate page numbers with spaces')); n=int(self.get('Number of frames'))
        if not refs or n<=0: raise ValueError('Reference string cannot be empty and frame count must be positive.')
        frames=[]; history=[]; faults=hits=0; last={}; fifo_queue=deque()
        for i,page in enumerate(refs):
            hit=page in frames
            if hit: hits+=1
            else:
                faults+=1
                if len(frames)<n:
                    frames.append(page)
                    if a=='FIFO': fifo_queue.append(page)
                else:
                    if a=='FIFO': victim_page=fifo_queue.popleft(); victim=frames.index(victim_page); fifo_queue.append(page)
                    elif a=='LRU': victim=min(range(len(frames)),key=lambda j:last.get(frames[j],-1))
                    else:
                        next_use={f: next((j for j in range(i+1,len(refs)) if refs[j]==f),float('inf')) for f in frames}
                        victim=max(range(len(frames)),key=lambda j:next_use[frames[j]])
                    frames[victim]=page
            last[page]=i; history.append((page,frames.copy(),hit))
        lines=[f'{a} PAGE REPLACEMENT']
        page_rows=[]
        for row in range(n): page_rows.append([f'Frame {row+1}']+[str(h[1][row]) if row<len(h[1]) else '-' for h in history])
        page_rows.append(['Status']+['HIT' if h[2] else 'FAULT' for h in history])
        lines.append(format_table(['FRAME / REF']+[str(p) for p in refs],page_rows))
        lines += ['',f'Total references: {len(refs)}',f'Page faults: {faults}',f'Page hits: {hits}',f'Hit ratio: {hits/len(refs)*100:.2f}%',f'Fault ratio: {faults/len(refs)*100:.2f}%']
        def chart(ax):
            ax.axis('off')
            cell_text=[[str(h[1][row]) if row<len(h[1]) else '-' for h in history] for row in range(n)]
            cell_text.append(['HIT' if h[2] else 'FAULT' for h in history])
            row_labels=[f'Frame {i+1}' for i in range(n)]+['Status']
            table=ax.table(cellText=cell_text,rowLabels=row_labels,colLabels=[str(x) for x in refs],
                           cellLoc='center',rowLoc='center',loc='center')
            table.auto_set_font_size(False); table.set_fontsize(8); table.scale(1.0,1.5)
            ax.set_title(f'{a} Frame Table  |  Faults: {faults}  |  Hits: {hits}',pad=14)
        return '\n'.join(lines),chart

    def sync(self,a):
        states=[]; events=[]; resource=[]
        if a=='Producer-Consumer':
            cap=int(self.get('Buffer capacity')); items=[x.strip() for x in re.split(r'[\s,]+',self.get('Items to produce — separate items with spaces').strip()) if x.strip()]
            if cap<=0 or not items: raise ValueError('Capacity must be positive and at least one item is required.')
            monitor=BoundedBufferMonitor(cap); consumed=[]; empty=Semaphore(cap); full=Semaphore(0); mutex=Lock()
            events=['PRODUCER-CONSUMER (BOUNDED BUFFER)','Synchronization primitives: empty/full are threading.Semaphore; mutex is threading.Lock; BoundedBufferMonitor encapsulates the shared buffer and condition checks.','']
            for item in items:
                if not empty.acquire(blocking=False):
                    full.acquire(); mutex.acquire()
                    old=monitor.get(); mutex.release(); empty.release(); consumed.append(old)
                    events.append(f'Consumer: RUNNING; wait(full), acquire(mutex), consumes {old}, release(mutex), signal(empty); buffer={list(monitor.buffer)}')
                    empty.acquire()
                events.append('Producer: READY -> RUNNING; wait(empty), acquire(mutex)')
                mutex.acquire(); monitor.put(item); mutex.release(); full.release()
                events.append(f'Producer: inserted {item}; release(mutex), signal(full); buffer={list(monitor.buffer)}')
                states.append(('Producer','Running')); states.append(('Consumer','Waiting' if not monitor.buffer else 'Ready')); resource.append(len(monitor.buffer))
            while monitor.buffer:
                full.acquire(); mutex.acquire(); old=monitor.get(); mutex.release(); empty.release()
                consumed.append(old); events.append(f'Consumer: RUNNING; consumes {old}; release(mutex), signal(empty); buffer={list(monitor.buffer)}'); resource.append(len(monitor.buffer))
            buf=monitor.buffer
            events += ['',f'Consumed order: {", ".join(consumed)}',f'Final buffer: {list(buf)}',f'Final semaphore values: empty={empty}, full={full}', 'Process states: Producer=Completed; Consumer=Completed']
            title='Buffer occupancy / resource usage'
        else:
            r=int(self.get('Reader count')); w=int(self.get('Writer count'))
            if r<0 or w<0 or r+w==0: raise ValueError('Reader/writer counts must be non-negative and not both zero.')
            events=['READER-WRITER (READER-PREFERENCE MODEL)','Educational monitor model: a mutex protects the reader count and a resource lock grants shared-reader / exclusive-writer access.','']
            for i in range(1,r+1):
                events.append(f'Reader R{i}: READY -> RUNNING; mutex protects read_count; shared read access granted.')
                states.append((f'Reader R{i}','Reading')); resource.append(i)
            events.append('Readers complete: RUNNING -> COMPLETED; last reader releases resource semaphore.')
            for i in range(1,w+1):
                events += [f'Writer W{i}: READY -> WAITING until readers release resource.',f'Writer W{i}: RUNNING; exclusive resource access (mutex/resource lock).',f'Writer W{i}: COMPLETED; releases resource semaphore.']
                states.append((f'Writer W{i}','Writing')); resource.append(0)
            events += ['', 'Monitor concept: shared-resource access is serialized by the monitor-style controller; writers wait until the active-reader count reaches zero.', 'Note: This is a deterministic educational schedule; it uses real synchronization primitives for the bounded-buffer operations, not concurrent worker threads.']
            title='Active readers / resource usage'
        events += ['', 'PROCESS STATE TABLE', format_table(['PROCESS','STATE'], states)]
        report='\n'.join(events)
        def chart(ax):
            if resource:
                ax.plot(range(1,len(resource)+1),resource,marker='o',linewidth=2); ax.set_xlabel('Simulation event'); ax.set_ylabel('Occupied slots / active readers'); ax.set_title(title); ax.grid(alpha=.25)
        return report,chart

    def banker(self):
        alloc = self.rows(self.get('Allocation matrix — one process per line; resource values separated by spaces'))
        mx = self.rows(self.get('Maximum matrix — same row and column order as Allocation matrix'))
        avail = self.ints(self.get('Available vector — separate resource values with spaces'))
        request = self.rows(self.get('Current Request matrix — outstanding requests; same dimensions as Allocation'))
        if not alloc or len(alloc) != len(mx) or len(alloc) != len(request) or not avail:
            raise ValueError('Allocation, maximum, and request matrices must have the same non-zero number of rows.')
        m = len(avail)
        if any(len(row) != m for row in alloc + mx + request):
            raise ValueError('Every matrix row must have the same number of resource columns as the available vector.')
        if any(v < 0 for row in alloc + mx + request for v in row) or any(v < 0 for v in avail):
            raise ValueError('Allocation, maximum, request, and available values cannot be negative.')
        if any(alloc[i][j] > mx[i][j] for i in range(len(alloc)) for j in range(m)):
            raise ValueError('Allocation cannot exceed maximum claim.')
        if any(request[i][j] > mx[i][j] - alloc[i][j]
               for i in range(len(alloc)) for j in range(m)):
            raise ValueError('A current request cannot exceed that process remaining declared need (Maximum - Allocation).')

        # Banker safety algorithm: determine whether the current allocation
        # state is safe and, if so, produce a safe execution sequence.
        need = [[mx[i][j] - alloc[i][j] for j in range(m)] for i in range(len(alloc))]
        work = avail.copy()
        finish = [False] * len(alloc)
        safe_seq = []
        trace = []
        while len(safe_seq) < len(alloc):
            progressed = False
            for i in range(len(alloc)):
                if not finish[i] and all(need[i][j] <= work[j] for j in range(m)):
                    before = work.copy()
                    work = [work[j] + alloc[i][j] for j in range(m)]
                    finish[i] = True
                    safe_seq.append(f'P{i}')
                    trace.append(f'P{i} can finish: Need={need[i]}, Work {before} -> {work}')
                    progressed = True
            if not progressed:
                break

        # Separate deadlock-detection algorithm using the CURRENT outstanding
        # Request matrix (not Maximum-Allocation). Processes with no allocation
        # can be considered finished for detection purposes.
        detect_work = avail.copy()
        detect_finish = [not any(row) for row in alloc]
        detect_seq = [f'P{i}' for i, done in enumerate(detect_finish) if done]
        detect_trace = []
        while True:
            progressed = False
            for i in range(len(alloc)):
                if not detect_finish[i] and all(request[i][j] <= detect_work[j] for j in range(m)):
                    before = detect_work.copy()
                    detect_work = [detect_work[j] + alloc[i][j] for j in range(m)]
                    detect_finish[i] = True
                    detect_seq.append(f'P{i}')
                    detect_trace.append(f'P{i} request {request[i]} can be satisfied: Work {before} -> {detect_work}')
                    progressed = True
            if not progressed:
                break
        deadlocked = [f'P{i}' for i, done in enumerate(detect_finish) if not done]

        lines = [
            "BANKER'S ALGORITHM",
            'RESOURCE ALLOCATION TABLE',
            format_table(['PID','ALLOCATION','MAXIMUM','NEED'],
                         [[f'P{i}',alloc[i],mx[i],need[i]] for i in range(len(alloc))]),
            '',
            'CURRENT REQUEST TABLE',
            format_table(['PID','CURRENT REQUEST'], [[f'P{i}',request[i]] for i in range(len(request))]),
            '',
            f'AVAILABLE: {avail}',
            '',
            'BANKER SAFETY CHECK'
        ] + trace + ['']
        if len(safe_seq) == len(alloc):
            lines += ['SYSTEM STATE: SAFE', 'Safe sequence: ' + ' -> '.join(safe_seq)]
        else:
            lines += ['SYSTEM STATE: UNSAFE',
                      'No complete safe sequence exists for the supplied state.',
                      'Processes that could not finish: ' +
                      ', '.join(f'P{i}' for i, done in enumerate(finish) if not done)]
        lines += ['', 'DEADLOCK DETECTION (CURRENT REQUEST MATRIX)'] + detect_trace
        if deadlocked:
            lines += ['DEADLOCK DETECTED: YES',
                      'Processes remaining blocked: ' + ', '.join(deadlocked)]
        else:
            lines += ['DEADLOCK DETECTED: NO',
                      'All allocated processes can complete under the supplied current requests.',
                      'Detection completion order: ' + (' -> '.join(detect_seq) if detect_seq else 'None')]
        return '\n'.join(lines), None

    def filesim(self,a):
        disk=int(self.get('Disk size (blocks)')); specs=[]
        for line in self.get('Files — one file per line: filename number_of_blocks').splitlines():
            if line.strip():
                p=[x for x in re.split(r'[\s,]+', line.strip()) if x]
                if len(p)!=2: raise ValueError('Each file line must contain: filename number_of_blocks.')
                name,count=p[0],int(p[1])
                if count<=0: raise ValueError('Each file must request at least one data block.')
                specs.append((name,count))
        if len({name.casefold() for name,_ in specs}) != len(specs): raise ValueError('File names must be unique (case-insensitive).')
        if disk<=0 or not specs: raise ValueError('Disk size must be positive and at least one file is required.')
        used=set(); records=[]; lines=[a.upper(),'Disk blocks are numbered from 0.']
        for name,count in specs:
            if a=='Sequential Allocation':
                start=next((s for s in range(disk-count+1) if all(b not in used for b in range(s,s+count))),None)
                if start is None: records.append((name,[])); lines.append(f'{name}: NOT ALLOCATED (no contiguous run of {count} blocks)'); continue
                blocks=list(range(start,start+count)); used.update(blocks); records.append((name,blocks)); lines.append(f'{name}: start={start}, length={count}, blocks={blocks}')
            else:
                need=count+1
                free=[b for b in range(disk) if b not in used]
                if len(free)<need: records.append((name,[])); lines.append(f'{name}: NOT ALLOCATED (needs {count} data blocks + 1 index block)'); continue
                index=free[0]; data=free[1:count+1]; used.add(index); used.update(data); records.append((name,[index]+data)); lines.append(f'{name}: index block={index}, data blocks={data}')
        lines += ['', 'FILE ALLOCATION TABLE']
        file_rows=[]
        for name,bs in records:
            if not bs: file_rows.append([name,a,'-','-','NOT ALLOCATED'])
            elif a=='Indexed Allocation': file_rows.append([name,a,bs[0],bs[1:],'ALLOCATED'])
            else: file_rows.append([name,a,'-',bs,'ALLOCATED'])
        lines.append(format_table(['FILE','ALLOCATION TYPE','INDEX BLOCK','ALLOCATED BLOCKS','STATUS'],file_rows))
        lines += ['',f'Disk capacity: {disk} blocks',f'Used blocks: {len(used)}',f'Free blocks: {disk-len(used)}','', 'DISK BLOCK MAP']
        mapping={}
        for name,bs in records:
            for b in bs: mapping[b]=name+(' [INDEX]' if a=='Indexed Allocation' and b==bs[0] else '')
        # Print disk blocks in short rows so the map stays readable on screen.
        blocks_per_row = 8
        for start in range(0, disk, blocks_per_row):
            row = '    '.join(f'{i}:{mapping.get(i,"FREE")}' for i in range(start, min(start + blocks_per_row, disk)))
            lines.append(row)
        def chart(ax):
            colors=[]
            for i in range(disk): colors.append('#16825D' if i in used else '#D4D4D4')
            ax.bar(range(disk),[1]*disk,color=colors,edgecolor='#1F1F1F'); ax.set_yticks([]); ax.set_xlabel('Disk block number'); ax.set_title('Disk Block Visualization')
            if disk>40: ax.tick_params(axis='x',labelsize=7)
        return '\n'.join(lines),chart

if __name__=='__main__':
    app=MiniOSApp(); app.mainloop()
