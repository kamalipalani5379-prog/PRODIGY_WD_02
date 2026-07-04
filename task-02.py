import tkinter as tk
import time

class Stopwatch:
    def __init__(self, root):
        self.root = root
        self.root.title("Stopwatch")
        self.root.geometry("450x500")
        self.root.resizable(False, False)

        self.running = False
        self.start_time = 0
        self.elapsed_time = 0

        self.time_label = tk.Label(
            root,
            text="00:00:00",
            font=("Arial", 40, "bold"),
            fg="blue"
        )
        self.time_label.pack(pady=20)

        button_frame = tk.Frame(root)
        button_frame.pack(pady=10)

        start_btn = tk.Button(button_frame, text="Start", width=10, command=self.start)
        start_btn.grid(row=0, column=0, padx=5)

        pause_btn = tk.Button(button_frame, text="Pause", width=10, command=self.pause)
        pause_btn.grid(row=0, column=1, padx=5)

        reset_btn = tk.Button(button_frame, text="Reset", width=10, command=self.reset)
        reset_btn.grid(row=0, column=2, padx=5)

        lap_btn = tk.Button(button_frame, text="Lap", width=10, command=self.lap)
        lap_btn.grid(row=0, column=3, padx=5)

        tk.Label(root, text="Lap Times", font=("Arial", 14, "bold")).pack(pady=10)

        self.lap_list = tk.Listbox(root, width=35, height=12)
        self.lap_list.pack()

        self.update_time()

    def start(self):
        if not self.running:
            self.running = True
            self.start_time = time.time() - self.elapsed_time

    def pause(self):
        if self.running:
            self.running = False
            self.elapsed_time = time.time() - self.start_time

    def reset(self):
        self.running = False
        self.elapsed_time = 0
        self.time_label.config(text="00:00:00")
        self.lap_list.delete(0, tk.END)

    def lap(self):
        if self.running:
            self.lap_list.insert(tk.END, self.time_label.cget("text"))

    def update_time(self):
        if self.running:
            self.elapsed_time = time.time() - self.start_time

        minutes = int(self.elapsed_time // 60)
        seconds = int(self.elapsed_time % 60)
        centiseconds = int((self.elapsed_time * 100) % 100)

        self.time_label.config(
            text=f"{minutes:02}:{seconds:02}:{centiseconds:02}"
        )

        self.root.after(10, self.update_time)


# Main Program
root = tk.Tk()
app = Stopwatch(root)
root.mainloop()