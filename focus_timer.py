import tkinter as tk
import time
import threading
import pygame

class PomodoroTimer:
    def __init__(self):
        self.work_time = 25 * 60
        self.break_time = 5 * 60
        self.current_time = self.work_time
        self.is_running = False
        self.is_work_mode = True
        pygame.mixer.init()

    def toggle_timer(self):
        self.is_running = not self.is_running
        if self.is_running:
            try:
                pygame.mixer.music.load("ambient.mp3")
                pygame.mixer.music.play(-1)
            except:
                pass

    def tick(self):
        if self.is_running and self.current_time > 0:
            self.current_time -= 1
            return True
        elif self.current_time == 0:
            self.is_running = False
            pygame.mixer.music.fadeout(2000)
            return False
        return False

class PomodoroApp:
    def __init__(self, root):
        self.logic = PomodoroTimer()
        self.root = root
        self.root.title("Pomodoro")
        self.root.geometry("300x400")
        self.root.configure(bg="#1a1a1a")

        self.label = tk.Label(
            root, text="25:00", font=("Helvetica", 48),
            bg="#1a1a1a", fg="#b0b0b0"
        )
        self.label.pack(pady=50)

        self.status_label = tk.Label(
            root, text="FOCUS", font=("Helvetica", 12),
            bg="#1a1a1a", fg="#3d4451"
        )
        self.status_label.pack()

        self.btn = tk.Button(
            root, text="START", command=self.logic.toggle_timer,
            bg="#2d2d2d", fg="#b0b0b0", borderwidth=0, 
            padx=20, pady=10, activebackground="#3d4451"
        )
        self.btn.pack(pady=40)

        self.update_thread = threading.Thread(target=self.run_timer, daemon=True)
        self.update_thread.start()

    def run_timer(self):
        while True:
            if self.logic.is_running:
                self.logic.tick()
                mins, secs = divmod(self.logic.current_time, 60)
                self.label.config(text=f"{mins:02d}:{secs:02d}")
                self.btn.config(text="PAUSE" if self.logic.is_running else "START")
            time.sleep(1)

if __name__ == "__main__":
    root = tk.Tk()
    app = PomodoroApp(root)
    root.mainloop()