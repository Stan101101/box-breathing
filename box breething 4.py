import tkinter as tk
import random

class InteractiveLavaLamp:
    def __init__(self, master, duration=4):
        self.master = master
        self.master.title("Interactive Lava Lamp Box Breathing")
        self.duration = duration  # seconds per phase
        self.phase = 0
        self.cycle = 1
        self.running = False

        # Canvas
        self.canvas = tk.Canvas(master, width=400, height=400, bg="black")
        self.canvas.pack(pady=20)

        # Lava blobs
        self.blobs = []
        for _ in range(15):
            self.create_blob()

        # Breathing orb
        self.base_size = 100
        self.max_expand = 60
        self.circle = self.canvas.create_oval(
            150, 150, 250, 250, fill="white", outline=""
        )
        self.canvas.tag_raise(self.circle)

        # Label
        self.label = tk.Label(
            master,
            text="Press Start to Begin",
            font=("Helvetica", 16),
            fg="white",
            bg="black",
        )
        self.label.pack(pady=10)

        # Buttons
        self.start_btn = tk.Button(master, text="Start", command=self.start)
        self.start_btn.pack(pady=5)

        self.reset_btn = tk.Button(master, text="Reset", command=self.reset)
        self.reset_btn.pack(pady=5)

        self.animate_lava()

    # ---------------- Lava Lamp ---------------- #

    def create_blob(self):
        blob = {
            "x": random.randint(0, 400),
            "y": random.randint(0, 400),
            "size": random.randint(50, 120),
            "dx": random.uniform(-1, 1),
            "dy": random.uniform(-0.5, 0.5),
            "color": random.choice(
                ["#FF6B6B", "#FFD93D", "#6BCB77", "#4D96FF", "#845EC2"]
            ),
        }

        blob["id"] = self.canvas.create_oval(
            blob["x"],
            blob["y"],
            blob["x"] + blob["size"],
            blob["y"] + blob["size"],
            fill=blob["color"],
            outline="",
        )

        self.canvas.tag_bind(
            blob["id"], "<Button-1>", lambda e, b=blob: self.pop_blob(b)
        )

        self.blobs.append(blob)

    def pop_blob(self, blob):
        self.canvas.delete(blob["id"])
        if blob in self.blobs:
            self.blobs.remove(blob)
        self.master.after(1000, self.create_blob)

    def animate_lava(self):
        for blob in self.blobs:
            blob["x"] += blob["dx"]
            blob["y"] += blob["dy"]

            if blob["x"] < -blob["size"] or blob["x"] > 400:
                blob["dx"] *= -1
            if blob["y"] < -blob["size"] or blob["y"] > 400:
                blob["dy"] *= -1

            self.canvas.coords(
                blob["id"],
                blob["x"],
                blob["y"],
                blob["x"] + blob["size"],
                blob["y"] + blob["size"],
            )

        self.canvas.tag_raise(self.circle)
        self.master.after(50, self.animate_lava)

    # ---------------- Breathing Logic ---------------- #

    def start(self):
        if not self.running:
            self.running = True
            self.start_btn.config(state="disabled")
            self.phase = 0
            self.cycle = 1
            self.breathe()

    def reset(self):
        self.running = False
        self.start_btn.config(state="normal")
        self.label.config(text="Press Start to Begin")
        self.canvas.itemconfig(self.circle, fill="white")
        self.canvas.coords(self.circle, 150, 150, 250, 250)
        self.phase = 0
        self.cycle = 1

    def breathe(self):
        if not self.running:
            return

        phases = ["Inhale", "Hold", "Exhale", "Hold"]
        colors = ["#A8D5BA", "#F7DC6F", "#F1948A", "#85C1E9"]

        current_phase = self.phase
        self.label.config(
            text=f"Cycle {self.cycle} - {phases[current_phase]}"
        )
        self.canvas.itemconfig(self.circle, fill=colors[current_phase])

        if phases[current_phase] == "Inhale":
            self.animate_circle(expand=True)
        elif phases[current_phase] == "Exhale":
            self.animate_circle(expand=False)

        self.phase += 1

        # After 4 phases → reset phase + increment cycle
        if self.phase >= 4:
            self.phase = 0
            self.cycle += 1

        self.master.after(self.duration * 1000, self.breathe)

    # ---------------- Smooth Non-Blocking Animation ---------------- #

    def animate_circle(self, expand=True):
        steps = 40
        interval = int((self.duration * 1000) / steps)

        def step(i):
            if not self.running:
                return

            progress = i / steps
            if not expand:
                progress = 1 - progress

            size = self.base_size + (self.max_expand * progress)

            center_x = 200
            center_y = 200
            half = size / 2

            self.canvas.coords(
                self.circle,
                center_x - half,
                center_y - half,
                center_x + half,
                center_y + half,
            )

            self.canvas.tag_raise(self.circle)

            if i < steps:
                self.master.after(interval, lambda: step(i + 1))

        step(0)


if __name__ == "__main__":
    root = tk.Tk()
    root.configure(bg="black")
    app = InteractiveLavaLamp(root, duration=4)
    root.mainloop()
