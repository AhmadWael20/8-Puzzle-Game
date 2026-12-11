"""
تشغيل المشروع:
    python main.py          # واجهة Console (بتقارن كل الخوارزميات)
    python main.py --gui    # الواجهة الرسومية
"""
import sys

from algorithms import ALGORITHMS
from puzzle.state import format_state


def run_cli():
    from ui.cli import read_state, show_solution, print_summary
    state = read_state()
    print("\nالحالة الابتدائية:")
    print(format_state(state))

    results = [solver(state) for solver in ALGORITHMS.values()]
    print_summary(results)
    best = next((r for r in results if r.solved), None)
    if best:
        print(f"\nعرض حل {best.algorithm}:")
        show_solution(best)


if __name__ == "__main__":
    if "--gui" in sys.argv:
        from ui.gui import run
        run()
    else:
        run_cli()
