"""
State & Moves  (مسؤولية: شخص 2 + شخص 3)

تمثيل الحالة: tuple من 9 أرقام، والصفر = المربع الفاضي.
الـ indexes:
    0 1 2
    3 4 5
    6 7 8
مثال: (1,2,3,4,5,6,7,8,0) هي الحالة الهدف.
"""
import random
from typing import List, Tuple

State = Tuple[int, ...]

GOAL: State = (1, 2, 3, 4, 5, 6, 7, 8, 0)

# الاسم بيوصف حركة "المربع الفاضي"
MOVES = {
    "UP": -3,
    "DOWN": 3,
    "LEFT": -1,
    "RIGHT": 1,
}


def is_goal(state: State) -> bool:
    return state == GOAL


def get_neighbors(state: State) -> List[Tuple[str, State]]:
    """ترجع قائمة (اسم الحركة, الحالة الجديدة) لكل الحركات الممكنة."""
    blank = state.index(0)
    row, col = divmod(blank, 3)
    result = []
    for name, delta in MOVES.items():
        if name == "UP" and row == 0:
            continue
        if name == "DOWN" and row == 2:
            continue
        if name == "LEFT" and col == 0:
            continue
        if name == "RIGHT" and col == 2:
            continue
        new = list(state)
        target = blank + delta
        new[blank], new[target] = new[target], new[blank]
        result.append((name, tuple(new)))
    return result


def count_inversions(state: State) -> int:
    tiles = [t for t in state if t != 0]
    return sum(
        1
        for i in range(len(tiles))
        for j in range(i + 1, len(tiles))
        if tiles[i] > tiles[j]
    )


def is_solvable(state: State) -> bool:
    """في لوحة 3x3: اللغز ليه حل لو عدد الـ inversions زوجي."""
    return count_inversions(state) % 2 == 0


def is_valid(state: State) -> bool:
    """تأكد إن الإدخال فيه الأرقام 0..8 مرة واحدة بس."""
    return len(state) == 9 and sorted(state) == list(range(9))


def random_state(shuffle_moves: int = 50, seed=None) -> State:
    """
    يولد حالة عشوائية *قابلة للحل* بإنه يبدأ من الهدف ويعمل حركات عشوائية.
    كده مضمون إن ليها حل.
    """
    rng = random.Random(seed)
    state = GOAL
    prev = None
    for _ in range(shuffle_moves):
        options = [s for _, s in get_neighbors(state) if s != prev]
        prev, state = state, rng.choice(options)
    return state


def parse_state(text: str) -> State:
    """يحول نص زي '1 2 3 4 5 6 7 8 0' أو '123456780' لـ State."""
    digits = [int(c) for c in text if c.isdigit()]
    state = tuple(digits)
    if not is_valid(state):
        raise ValueError("لازم تدخل الأرقام من 0 لـ 8 مرة واحدة لكل رقم")
    return state


def format_state(state: State) -> str:
    rows = []
    for r in range(3):
        rows.append(" ".join(str(t) if t else "_" for t in state[r * 3:r * 3 + 3]))
    return "\n".join(rows)
