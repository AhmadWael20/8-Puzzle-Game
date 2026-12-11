# 8 Puzzle Solver — مشروع الذكاء الاصطناعي

حل لعبة الـ 8 Puzzle (لوحة 3×3، أرقام 1-8 ومربع فاضي) بـ 3 خوارزميات بحث:
**BFS** و **DFS** و **A\*** (بـ heuristic: Manhattan و Misplaced Tiles) مع واجهة رسومية ومقارنة أداء.

## التشغيل (Python 3.8+، من غير أي مكتبات خارجية)
```bash
python main.py            # Console: بيحل اللغز بكل الخوارزميات ويطبع جدول مقارنة
python main.py --gui      # الواجهة الرسومية (Tkinter)
python compare.py         # مقارنة على 20 لغز (+ رسومات لو matplotlib متسطبة)
python -m unittest discover -s tests -t .    # الاختبارات
```

## هيكل المشروع
```
puzzle8/
├── main.py              # نقطة التشغيل (Console أو --gui)
├── compare.py           # مقارنة الأداء → docs/results.csv + docs/chart_*.png
├── puzzle/
│   ├── state.py         # الحالة، الحركات، Goal test، Solvability، لغز عشوائي
│   └── result.py        # SolveResult: الشكل الموحد لنتيجة أي خوارزمية
├── algorithms/
│   ├── bfs.py           # Breadth-First Search
│   ├── dfs.py           # Depth-First Search + depth limit
│   └── astar.py         # A* + Manhattan + Misplaced
├── ui/
│   ├── cli.py           # واجهة Console
│   └── gui.py           # واجهة Tkinter (إدخال + تحريك الحل)
├── tests/               # اختبارات الحالة والخوارزميات
└── docs/                # نتايج المقارنة والرسومات
```

## الأفكار الأساسية
- **الحالة**: tuple من 9 أرقام، `0` = المربع الفاضي. الهدف `(1,2,3,4,5,6,7,8,0)`.
- **الحركات**: تحريك الفاضي (UP / DOWN / LEFT / RIGHT) على حسب مكانه.
- **قابلية الحل**: اللغز ليه حل لو عدد الـ inversions زوجي (نص الحالات العشوائية مالهاش حل).
- **الـ Interface**: كل خوارزمية `solve(initial_state) -> SolveResult` (المسار، الحركات، العقد، الذاكرة، الوقت).

## النتايج (متوسط 20 لغز عشوائي)
| Algorithm | Avg moves | Avg nodes | Avg max frontier | Avg time (ms) |
|---|---|---|---|---|
| BFS | 22.2 | 96,446 | 20,724 | 157.6 |
| DFS (limit 30) | 29.5 | 200,822 | 27 | 285.9 |
| A* (Manhattan) | 22.2 | 1,540 | 838 | 5.9 |
| A* (Misplaced) | 22.2 | 15,618 | 6,913 | 64.4 |

(الأرقام بتتغير حسب الجهاز، النسب هي المهمة.)
