import tkinter as tk
import time

class BoxBreathingApp:
    def __init__(self, master, cycles=4, duration=4):
        self.master = master
        self.master.title("Box Breathing App")
        self.cycles = cycles
        self.duration = duration
        self.phase = 0
        self.cycle = 1
        self.running = False
        
        self.canvas = tk.Canvas(master, width=300, height=300, bg="lightblue")
        self.canvas.pack(pady=20)
        self.circle = self.canvas.create_oval(100, 100, 200, 200, fill="white")
        
        self.label = tk.Label(master, text="Press Start to begin", font=("Helvetica", 16))
        self.label.pack(pady=10)
        
        self.start_btn = tk.Button(master, text="Start", command=self.start)
        self.start_btn.pack(pady=5)
        
        self.reset_btn = tk.Button(master, text="Reset", command=self.reset)
        self.reset_btn.pack(pady=5)
        
    def start(self):
        if not self.running:
            self.running = True
            self.start_btn.config(state="disabled")
            self.breathe()
    
    def reset(self):
        self.running = False
        self.start_btn.config(state="normal")
        self.canvas.itemconfig(self.circle, fill="white")
        self.label.config(text="Press Start to begin")
        self.phase = 0
        self.cycle = 1

    def breathe(self):
        if self.cycle > self.cycles:
            self.label.config(text="🎉 Box Breathing Complete! Relax.")
            self.canvas.itemconfig(self.circle, fill="white")
            self.running = False
            self.start_btn.config(state="normal")
            return

        phases = ["Inhale", "Hold", "Exhale", "Hold"]
        colors = ["#A8D5BA", "#F7DC6F", "#F1948A", "#85C1E9"]
        
        current_phase = self.phase % 4
        self.label.config(text=f"Cycle {self.cycle}/{self.cycles} - {phases[current_phase]}")
        self.canvas.itemconfig(self.circle, fill=colors[current_phase])
        
        # Animate circle size for inhale/exhale
        if phases[current_phase] == "Inhale":
            self.animate_circle(expand=True)
        elif phases[current_phase] == "Exhale":
            self.animate_circle(expand=False)
        
        self.phase += 1
        self.master.after(self.duration * 1000, self.breathe)

    def animate_circle(self, expand=True):
        # Animate circle size smoothly
        steps = 20
        for i in range(steps):
            self.master.update()
            if expand:
                self.canvas.coords(self.circle, 100-i, 100-i, 200+i, 200+i)
            else:
                self.canvas.coords(self.circle, 100+i, 100+i, 200-i, 200-i)
            time.sleep(self.duration / steps)

if __name__ == "__main__":
    root = tk.Tk()
    app = BoxBreathingApp(root, cycles=4, duration=4)
    root.mainloop()
