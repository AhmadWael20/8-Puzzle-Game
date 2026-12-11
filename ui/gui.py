"""
الواجهة الرسومية (Tkinter) - الإدخال + عرض الحل بالتحريك.
الشغل:  python main.py --gui

- Input : كتابة اللغز في 9 خانات (0 = الفاضي)، أو زر Random، أو الضغط على المربعات لتحريكها.
- Solve : اختيار الخوارزمية وزر Solve (بيشتغل في thread عشان الواجهة متهنجش).
- Output: عرض الخطوات بالتحريك (Prev / Next / Play / Pause) + إحصائيات الحل.
"""
import queue
import threading
import tkinter as tk
from tkinter import ttk, messagebox

from algorithms import ALGORITHMS
from puzzle.state import GOAL, get_neighbors, is_solvable, is_valid, random_state

TILE = 100
PAD = 8
COLORS = {"tile": "#4c78a8", "tile_text": "#ffffff", "blank": "#e8e8e8", "bg": "#f5f5f5"}


class App:
    def __init__(self, root):
        self.root = root
        root.title("8 Puzzle Solver")
        root.configure(bg=COLORS["bg"])
        root.resizable(False, False)

        self.state = random_state()
        self.result = None
        self.step = 0
        self.playing = False
        self.after_id = None
        self.results_queue = queue.Queue()

        self._build_widgets()
        self.draw(self.state)
        self._sync_entries(self.state)

    # ---------------------------------------------------------------- widgets
    def _build_widgets(self):
        size = 3 * TILE + 2 * PAD
        self.canvas = tk.Canvas(self.root, width=size, height=size, bg=COLORS["bg"], highlightthickness=0)
        self.canvas.grid(row=0, column=0, rowspan=2, padx=12, pady=12)
        self.canvas.bind("<Button-1>", self.on_click)

        side = tk.Frame(self.root, bg=COLORS["bg"])
        side.grid(row=0, column=1, sticky="n", padx=(0, 12), pady=12)

        # ---- Input
        tk.Label(side, text="Input (0 = blank)", bg=COLORS["bg"], font=("Arial", 11, "bold")).grid(
            row=0, column=0, columnspan=3, sticky="w")
        grid = tk.Frame(side, bg=COLORS["bg"])
        grid.grid(row=1, column=0, columnspan=3, pady=4)
        self.entries = []
        for i in range(9):
            var = tk.StringVar()
            e = tk.Entry(grid, textvariable=var, width=3, justify="center", font=("Arial", 14))
            e.grid(row=i // 3, column=i % 3, padx=2, pady=2)
            self.entries.append(var)

        ttk.Button(side, text="Apply", command=self.apply_input).grid(row=2, column=0, sticky="ew", pady=2)
        ttk.Button(side, text="Random", command=self.randomize).grid(row=2, column=1, sticky="ew", pady=2)
        ttk.Button(side, text="Goal", command=self.set_goal).grid(row=2, column=2, sticky="ew", pady=2)

        # ---- Algorithm
        tk.Label(side, text="Algorithm", bg=COLORS["bg"], font=("Arial", 11, "bold")).grid(
            row=3, column=0, columnspan=3, sticky="w", pady=(12, 0))
        self.algo_var = tk.StringVar(value="A*")
        ttk.Combobox(side, textvariable=self.algo_var, values=list(ALGORITHMS), state="readonly").grid(
            row=4, column=0, columnspan=3, sticky="ew")
        self.solve_btn = ttk.Button(side, text="Solve", command=self.solve)
        self.solve_btn.grid(row=5, column=0, columnspan=3, sticky="ew", pady=6)

        # ---- Playback
        tk.Label(side, text="Playback", bg=COLORS["bg"], font=("Arial", 11, "bold")).grid(
            row=6, column=0, columnspan=3, sticky="w", pady=(8, 0))
        ttk.Button(side, text="< Prev", command=self.prev_step).grid(row=7, column=0, sticky="ew")
        self.play_btn = ttk.Button(side, text="Play", command=self.toggle_play)
        self.play_btn.grid(row=7, column=1, sticky="ew")
        ttk.Button(side, text="Next >", command=self.next_step).grid(row=7, column=2, sticky="ew")
        ttk.Button(side, text="Reset", command=self.reset_playback).grid(
            row=8, column=0, columnspan=3, sticky="ew", pady=2)

        tk.Label(side, text="Speed", bg=COLORS["bg"]).grid(row=9, column=0, sticky="w")
        self.speed = tk.Scale(side, from_=100, to=1000, orient="horizontal", showvalue=False,
                              bg=COLORS["bg"], highlightthickness=0)
        self.speed.set(400)
        self.speed.grid(row=9, column=1, columnspan=2, sticky="ew")

        # ---- Status
        self.info = tk.Label(self.root, text="Enter a puzzle or press Random, then Solve.",
                             bg=COLORS["bg"], justify="left", anchor="w", font=("Arial", 10))
        self.info.grid(row=1, column=1, sticky="nw", padx=(0, 12))

    # ---------------------------------------------------------------- drawing
    def draw(self, state):
        self.canvas.delete("all")
        for i, tile in enumerate(state):
            r, c = divmod(i, 3)
            x0, y0 = PAD + c * TILE, PAD + r * TILE
            x1, y1 = x0 + TILE - 4, y0 + TILE - 4
            if tile == 0:
                self.canvas.create_rectangle(x0, y0, x1, y1, fill=COLORS["blank"], outline="")
            else:
                self.canvas.create_rectangle(x0, y0, x1, y1, fill=COLORS["tile"], outline="")
                self.canvas.create_text((x0 + x1) / 2, (y0 + y1) / 2, text=str(tile),
                                        fill=COLORS["tile_text"], font=("Arial", 36, "bold"))

    def _sync_entries(self, state):
        for var, tile in zip(self.entries, state):
            var.set(str(tile))

    def set_info(self, text):
        self.info.config(text=text)

    # ------------------------------------------------------------------ input
    def apply_input(self):
        try:
            state = tuple(int(v.get()) for v in self.entries)
        except ValueError:
            messagebox.showerror("Invalid input", "Use digits 0-8 only.")
            return
        if not is_valid(state):
            messagebox.showerror("Invalid input", "Each number from 0 to 8 must appear exactly once.")
            return
        if not is_solvable(state):
            messagebox.showwarning("Unsolvable", "This puzzle has no solution (odd number of inversions).")
            return
        self._set_state(state)

    def randomize(self):
        self._set_state(random_state())

    def set_goal(self):
        self._set_state(GOAL)

    def _set_state(self, state):
        self.stop_playback()
        self.state = state
        self.result = None
        self.step = 0
        self.draw(state)
        self._sync_entries(state)
        self.set_info("Ready. Choose an algorithm and press Solve.")

    def on_click(self, event):
        """الضغط على مربع جنب الفاضي بيحركه (تحريك يدوي)."""
        c, r = (event.x - PAD) // TILE, (event.y - PAD) // TILE
        if not (0 <= c < 3 and 0 <= r < 3):
            return
        idx = r * 3 + c
        blank = self.state.index(0)
        if abs(idx - blank) in (1, 3) and not (abs(idx - blank) == 1 and idx // 3 != blank // 3):
            s = list(self.state)
            s[idx], s[blank] = s[blank], s[idx]
            self._set_state(tuple(s))

    # ------------------------------------------------------------------ solve
    def solve(self):
        if not is_valid(self.state) or not is_solvable(self.state):
            messagebox.showwarning("Unsolvable", "This puzzle has no solution.")
            return
        self.stop_playback()
        self.solve_btn.state(["disabled"])
        self.set_info(f"Running {self.algo_var.get()} ...")
        name, start_state = self.algo_var.get(), self.state

        def work():
            self.results_queue.put(ALGORITHMS[name](start_state))

        threading.Thread(target=work, daemon=True).start()
        self.root.after(100, self._poll)

    def _poll(self):
        try:
            result = self.results_queue.get_nowait()
        except queue.Empty:
            self.root.after(100, self._poll)
            return
        self.solve_btn.state(["!disabled"])
        self.result = result
        self.step = 0
        if not result.solved:
            self.set_info(f"{result.algorithm}: no solution found. {result.note or ''}")
            return
        self.set_info(self._stats_text())
        self.draw(result.path[0])
        self.toggle_play()

    def _stats_text(self):
        r = self.result
        return (f"{r.algorithm}  |  moves: {r.cost}  |  nodes: {r.nodes_expanded}\n"
                f"max frontier: {r.max_frontier}  |  time: {r.time_sec * 1000:.1f} ms\n"
                f"step {self.step}/{r.cost}" + (f"  ({r.moves[self.step - 1]})" if self.step else ""))

    # --------------------------------------------------------------- playback
    def _show_step(self):
        self.draw(self.result.path[self.step])
        self.set_info(self._stats_text())

    def next_step(self):
        if self.result and self.result.solved and self.step < self.result.cost:
            self.step += 1
            self._show_step()
        else:
            self.stop_playback()

    def prev_step(self):
        if self.result and self.result.solved and self.step > 0:
            self.stop_playback()
            self.step -= 1
            self._show_step()

    def reset_playback(self):
        if self.result and self.result.solved:
            self.stop_playback()
            self.step = 0
            self._show_step()

    def toggle_play(self):
        if not (self.result and self.result.solved):
            return
        if self.playing:
            self.stop_playback()
            return
        if self.step >= self.result.cost:
            self.step = 0
            self._show_step()
        self.playing = True
        self.play_btn.config(text="Pause")
        self._tick()

    def _tick(self):
        if not self.playing:
            return
        if self.step >= self.result.cost:
            self.stop_playback()
            return
        self.next_step()
        self.after_id = self.root.after(self.speed.get(), self._tick)

    def stop_playback(self):
        self.playing = False
        self.play_btn.config(text="Play")
        if self.after_id:
            self.root.after_cancel(self.after_id)
            self.after_id = None


def run():
    root = tk.Tk()
    App(root)
    root.mainloop()


if __name__ == "__main__":
    run()
