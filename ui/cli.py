"""
UI - Input / Output  (مسؤولية: شخص 7 و 8)
واجهة Console بسيطة للتجربة. الأشخاص 7 و 8 يبنوا GUI (Tkinter/Pygame) فوقها.
"""
import time

from puzzle.state import format_state, parse_state, random_state, is_solvable
from puzzle.result import SolveResult


def read_state():
    text = input("ادخل اللغز (مثال: 1 2 3 4 0 6 7 5 8) أو اكتب r لعشوائي: ").strip()
    if text.lower() == "r":
        return random_state()
    state = parse_state(text)
    if not is_solvable(state):
        raise ValueError("اللغز ده ملوش حل (inversions فردي)")
    return state


def show_solution(result: SolveResult, delay: float = 0.4):
    if not result.solved:
        print(f"[{result.algorithm}] ملقاش حل. {result.note or ''}")
        return
    for i, state in enumerate(result.path):
        print(f"\nخطوة {i}" + (f"  ({result.moves[i-1]})" if i else ""))
        print(format_state(state))
        time.sleep(delay)


def print_summary(results):
    print(f"\n{'Algorithm':<10}{'Solved':<8}{'Moves':<8}{'Nodes':<10}{'MaxFrontier':<13}{'Time(s)':<8}")
    for r in results:
        print(f"{r.algorithm:<10}{str(r.solved):<8}{r.cost:<8}{r.nodes_expanded:<10}"
              f"{r.max_frontier:<13}{r.time_sec:.4f}")
