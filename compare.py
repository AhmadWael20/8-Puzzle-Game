"""
مقارنة أداء الخوارزميات على مجموعة ألغاز عشوائية (نفس الألغاز للكل).
الاستخدام:  python compare.py            # 20 لغز
            python compare.py 40         # عدد ألغاز مختلف
بيطبع جدول متوسطات، وبيحفظ docs/results.csv ورسومات docs/chart_*.png (لو matplotlib موجودة).
"""
import csv
import os
import statistics
import sys

from algorithms import ALGORITHMS
from puzzle.state import random_state, is_solvable

DOCS = os.path.join(os.path.dirname(__file__), "docs")


def make_puzzles(n=20, shuffle_moves=60):
    puzzles = []
    seed = 0
    while len(puzzles) < n:
        s = random_state(shuffle_moves, seed=seed)
        seed += 1
        if s not in puzzles and is_solvable(s):
            puzzles.append(s)
    return puzzles


def run(n=20):
    puzzles = make_puzzles(n)
    rows = []
    for i, p in enumerate(puzzles):
        for name, solver in ALGORITHMS.items():
            r = solver(p)
            rows.append({"puzzle": i + 1, "state": "".join(map(str, p)), "algorithm": name,
                         "solved": r.solved, "moves": r.cost, "nodes": r.nodes_expanded,
                         "max_frontier": r.max_frontier, "time_ms": round(r.time_sec * 1000, 2)})
    return rows


def summarize(rows):
    summary = {}
    for name in ALGORITHMS:
        mine = [r for r in rows if r["algorithm"] == name]
        solved = [r for r in mine if r["solved"]]
        summary[name] = {
            "solved": f"{len(solved)}/{len(mine)}",
            "avg_moves": statistics.mean(r["moves"] for r in solved) if solved else 0,
            "avg_nodes": statistics.mean(r["nodes"] for r in solved) if solved else 0,
            "avg_frontier": statistics.mean(r["max_frontier"] for r in solved) if solved else 0,
            "avg_time_ms": statistics.mean(r["time_ms"] for r in solved) if solved else 0,
        }
    return summary


def print_table(summary):
    print(f"\n{'Algorithm':<16}{'Solved':<9}{'AvgMoves':<10}{'AvgNodes':<11}{'AvgFrontier':<13}{'AvgTime(ms)':<12}")
    for name, s in summary.items():
        print(f"{name:<16}{s['solved']:<9}{s['avg_moves']:<10.1f}{s['avg_nodes']:<11.0f}"
              f"{s['avg_frontier']:<13.0f}{s['avg_time_ms']:<12.1f}")


def save_csv(rows):
    os.makedirs(DOCS, exist_ok=True)
    path = os.path.join(DOCS, "results.csv")
    with open(path, "w", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, fieldnames=list(rows[0]))
        w.writeheader()
        w.writerows(rows)
    print(f"\nاتحفظ: {path}")


def save_charts(summary):
    try:
        import matplotlib
        matplotlib.use("Agg")
        import matplotlib.pyplot as plt
    except ImportError:
        print("(matplotlib مش موجودة، تخطي الرسومات: pip install matplotlib)")
        return
    names = list(summary)
    for key, title, fname in [("avg_nodes", "Average nodes expanded", "chart_nodes.png"),
                              ("avg_time_ms", "Average time (ms)", "chart_time.png"),
                              ("avg_moves", "Average solution length (moves)", "chart_moves.png"),
                              ("avg_frontier", "Average max frontier (memory)", "chart_memory.png")]:
        plt.figure(figsize=(6, 4))
        plt.bar(names, [summary[n][key] for n in names], color=["#4c78a8", "#f58518", "#54a24b", "#b279a2"])
        plt.title(title)
        plt.xticks(rotation=15)
        plt.tight_layout()
        plt.savefig(os.path.join(DOCS, fname), dpi=120)
        plt.close()
    print(f"اتحفظت الرسومات في: {DOCS}")


if __name__ == "__main__":
    n = int(sys.argv[1]) if len(sys.argv) > 1 else 20
    rows = run(n)
    summary = summarize(rows)
    print_table(summary)
    save_csv(rows)
    save_charts(summary)
