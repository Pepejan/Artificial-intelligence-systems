"""Тестові сценарії застосунку (розділ 1.7): проганяє їх через HTTP API запущеного app.py.

    python app.py            # в одному терміналі
    python scenarios.py      # в іншому; результат — eval/scenarios.md

Логіка та сама, що у вебінтерфейсі: генерація → pytest → (за потреби) автовиправлення.
"""

import json
import sys
import time
import urllib.error
import urllib.request
from pathlib import Path

API = "http://localhost:8765"
OUT = Path(__file__).parent / "eval" / "scenarios.md"

SCENARIOS = [
    {"name": "1. Звичайна функція (паліндром)",
     "expect": "Коректні тести, усі зелені.",
     "code": '''def is_palindrome(s: str) -> bool:
    cleaned = "".join(ch.lower() for ch in s if ch.isalnum())
    return cleaned == cleaned[::-1]
'''},
    {"name": "2. Функція з багом (медіана)",
     "expect": "Хоча б один тест на парну довжину списку падає й показує баг; після «Виправити» модель позначає його xfail з поясненням.",
     "fix": True,
     "code": '''def median(numbers):
    """Медіана списку чисел."""
    s = sorted(numbers)
    return s[len(s) // 2]
'''},
    {"name": "3. Клас із кількома методами",
     "expect": "Тести на кожен метод, зокрема винятки ValueError.",
     "code": '''class Stack:
    def __init__(self):
        self._items = []

    def push(self, item):
        self._items.append(item)

    def pop(self):
        if not self._items:
            raise IndexError("pop from empty stack")
        return self._items.pop()

    def peek(self):
        return self._items[-1] if self._items else None

    def __len__(self):
        return len(self._items)
'''},
    {"name": "4. Українські рядки (транслітерація)",
     "expect": "Модель правильно обчислює очікувані значення для кирилиці.",
     "code": '''TABLE = {"а": "a", "б": "b", "в": "v", "г": "h", "ґ": "g", "д": "d", "е": "e", "є": "ie", "ж": "zh",
         "з": "z", "и": "y", "і": "i", "ї": "i", "й": "i", "к": "k", "л": "l", "м": "m", "н": "n",
         "о": "o", "п": "p", "р": "r", "с": "s", "т": "t", "у": "u", "ф": "f", "х": "kh", "ц": "ts",
         "ч": "ch", "ш": "sh", "щ": "shch", "ь": "", "ю": "iu", "я": "ia"}

def transliterate(text: str) -> str:
    """Спрощена транслітерація українського тексту латиницею (лише нижній регістр)."""
    return "".join(TABLE.get(ch, ch) for ch in text.lower())
'''},
    {"name": "5. Функція, що зависає на деяких входах",
     "expect": "Якщо модель згенерує тест із n <= 0, прогін перерветься за таймаутом із зрозумілим повідомленням, а не повісить застосунок.",
     "code": '''def collatz_steps(n: int) -> int:
    """Кількість кроків гіпотези Коллатца до 1."""
    steps = 0
    while n != 1:
        n = n // 2 if n % 2 == 0 else 3 * n + 1
        steps += 1
    return steps
'''},
    {"name": "6. Синтаксична помилка в коді користувача",
     "expect": "Застосунок не звертається до моделі, а одразу вказує рядок помилки.",
     "code": "def broken(x:\n    return x\n"},
    {"name": "7. Порожнє поле",
     "expect": "Повідомлення «Вставте код функції».",
     "code": "   "},
    {"name": "8. Задовгий код",
     "expect": "Повідомлення про ліміт символів (контекст моделі 4096 токенів).",
     "code": "\n".join(f"def f{i}(x):\n    return x + {i}\n" for i in range(400))},
    {"name": "9. Код без функцій (скрипт)",
     "expect": "Модель або пише тести на побічні ефекти, або застосунок попереджає, що тестів немає.",
     "code": 'name = "world"\nprint(f"Hello, {name}!")\n'},
]


def post(path, body, stream=False):
    req = urllib.request.Request(API + path, json.dumps(body).encode(), {"Content-Type": "application/json"})
    try:
        resp = urllib.request.urlopen(req, timeout=600)
    except urllib.error.HTTPError as exc:
        return {"error": json.loads(exc.read()).get("error")}
    if not stream:
        return json.load(resp)
    result = {}
    for line in resp:
        event = json.loads(line)
        if event["type"] == "done":
            result = event
        elif event["type"] == "error":
            return {"error": event["message"]}
    return result


def generate_and_run(code, previous=None):
    body = {"code": code}
    if previous:
        body.update(previous_tests=previous["tests"], pytest_output=previous["run"]["output"])
    gen = post("/api/generate", body, stream=True)
    if "error" in gen:
        return {"error": gen["error"]}
    run = post("/api/run", {"code": code, "tests": gen["tests"]})
    return {"tests": gen["tests"], "stats": gen["stats"], "warning": gen.get("warning"), "run": run}


def describe(step):
    if "error" in step:
        return f"повідомлення: «{step['error']}»"
    run = step["run"]
    counts = ", ".join(f"{v} {k}" for k, v in run.get("counts", {}).items() if v) or "—"
    return f"статус `{run['status']}` ({counts}); {step['stats']['tokens']} токенів за {step['stats']['seconds']} с"


def main():
    sys.stdout.reconfigure(encoding="utf-8")
    lines = ["# Тестові сценарії TestForge\n",
             f"Прогнано {time.strftime('%Y-%m-%d %H:%M')} через API застосунку (`scenarios.py`).\n"]
    for sc in SCENARIOS:
        print(sc["name"], flush=True)
        steps = [generate_and_run(sc["code"])]
        first = steps[0]
        auto = "run" in first and first["run"]["status"] in ("invalid", "broken")
        if auto or (sc.get("fix") and "run" in first and first["run"]["status"] == "failed"):
            steps.append(generate_and_run(sc["code"], first))
        lines += [f"\n## {sc['name']}\n", f"**Очікується:** {sc['expect']}\n"]
        for i, step in enumerate(steps):
            label = "Результат" if i == 0 else ("Автовиправлення" if auto else "Після «Виправити»")
            lines.append(f"\n**{label}:** {describe(step)}\n")
            print("  ", label, describe(step), flush=True)
            if "tests" in step:
                lines.append(f"\n<details><summary>тести й вивід pytest</summary>\n\n```python\n{step['tests']}```\n\n"
                             f"```\n{step['run']['output'][-2500:]}\n```\n</details>\n")
        lines.append("\n**Оцінка:** _заповнюється вручну_\n")
    OUT.parent.mkdir(exist_ok=True)
    OUT.write_text("".join(lines), encoding="utf-8")
    print("→", OUT)


if __name__ == "__main__":
    main()
