import tkinter as tk
import random
import time

class InteractiveLavaLamp:
    def __init__(self, master, cycles=4, duration=4):
        self.master = master
        self.master.title("Interactive Lava Lamp Box Breathing")
        self.cycles = cycles
        self.duration = duration
        self.phase = 0
        self.cycle = 1
        self.running = False

        # Canvas for lava lamp
        self.canvas = tk.Canvas(master, width=400, height=400, bg="black")
        self.canvas.pack(pady=20)
        
        # Lava lamp blobs
        self.blobs = []
        for _ in range(15):
            self.create_blob()

        # Breathing orb (always on top)
        self.circle = self.canvas.create_oval(150, 150, 250, 250, fill="white", outline="")
        self.canvas.tag_raise(self.circle)

        # Phase label
        self.label = tk.Label(master, text="Press Start to Begin", font=("Helvetica", 16), fg="white", bg="black")
        self.label.pack(pady=10)
        
        # Buttons
        self.start_btn = tk.Button(master, text="Start", command=self.start)
        self.start_btn.pack(pady=5)
        self.reset_btn = tk.Button(master, text="Reset", command=self.reset)
        self.reset_btn.pack(pady=5)
        
        self.animate_lava()

    def create_blob(self):
        blob = {
            'x': random.randint(0, 400),
            'y': random.randint(0, 400),
            'size': random.randint(50, 120),
            'dx': random.uniform(-1, 1),
            'dy': random.uniform(-0.5, 0.5),
            'color': random.choice(["#FF6B6B", "#FFD93D", "#6BCB77", "#4D96FF", "#845EC2"])
        }
        blob['id'] = self.canvas.create_oval(blob['x'], blob['y'],
                                             blob['x']+blob['size'], blob['y']+blob['size'],
                                             fill=blob['color'], outline="")
        # Bind click to pop
        self.canvas.tag_bind(blob['id'], "<Button-1>", lambda e, b=blob: self.pop_blob(b))
        self.blobs.append(blob)

    def pop_blob(self, blob):
        """Remove blob and optionally respawn a new one."""
        self.canvas.delete(blob['id'])
        if blob in self.blobs:
            self.blobs.remove(blob)
        # Respawn new blob after a short delay
        self.master.after(1000, self.create_blob)

    def animate_lava(self):
        for blob in self.blobs:
            blob['x'] += blob['dx']
            blob['y'] += blob['dy']

            # Bounce around edges
            if blob['x'] < -blob['size'] or blob['x'] > 400:
                blob['dx'] *= -1
            if blob['y'] < -blob['size'] or blob['y'] > 400:
                blob['dy'] *= -1

            self.canvas.coords(blob['id'], blob['x'], blob['y'], blob['x']+blob['size'], blob['y']+blob['size'])

        # Ensure breathing orb stays on top
        self.canvas.tag_raise(self.circle)
        self.master.after(50, self.animate_lava)

    def start(self):
        if not self.running:
            self.running = True
            self.start_btn.config(state="disabled")
            self.breathe()

    def reset(self):
        self.running = False
        self.start_btn.config(state="normal")
        self.canvas.itemconfig(self.circle, fill="white")
        self.label.config(text="Press Start to Begin")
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
        
        if phases[current_phase] == "Inhale":
            self.animate_circle(expand=True)
        elif phases[current_phase] == "Exhale":
            self.animate_circle(expand=False)
        
        self.phase += 1
        self.master.after(self.duration * 1000, self.breathe)

    def animate_circle(self, expand=True):
        steps = 20
        for i in range(steps):
            self.master.update()
            if expand:
                self.canvas.coords(self.circle, 150-i, 150-i, 250+i, 250+i)
            else:
                self.canvas.coords(self.circle, 150+i, 150+i, 250-i, 250-i)
            self.canvas.tag_raise(self.circle)
            time.sleep(self.duration / steps)

if __name__ == "__main__":
    root = tk.Tk()
    root.configure(bg="black")
    app = InteractiveLavaLamp(root, cycles=4, duration=4)
    root.mainloop()
