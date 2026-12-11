"""
الـ Interface المشترك بين كل الخوارزميات (متفق عليه من أول يوم).

كل خوارزمية لازم تعمل دالة:
    solve(initial: State) -> SolveResult
"""
from dataclasses import dataclass, field
from typing import List, Optional

from .state import State


@dataclass
class SolveResult:
    algorithm: str
    solved: bool
    path: List[State] = field(default_factory=list)   # من الابتدائية للهدف (شاملة الاتنين)
    moves: List[str] = field(default_factory=list)    # أسماء الحركات: UP/DOWN/LEFT/RIGHT
    nodes_expanded: int = 0                           # عدد العقد اللي اتفحصت
    max_frontier: int = 0                             # أكبر حجم للـ frontier (مقياس الذاكرة)
    time_sec: float = 0.0                             # الزمن
    note: Optional[str] = None                        # أي ملاحظة (مثلاً: depth limit)

    @property
    def cost(self) -> int:
        return len(self.moves)
