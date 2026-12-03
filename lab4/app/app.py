"""TestForge — генератор pytest-тестів на локальній мовній моделі.

Запуск (докладніше в README.md):
    pip install openai pytest
    ollama pull qwen2.5-coder:3b
    python app.py            # відкрийте http://localhost:8765

Налаштування через змінні середовища:
    LLM_BASE_URL  адреса OpenAI-сумісного API (за замовчуванням Ollama: http://localhost:11434/v1)
    LLM_MODEL     назва моделі на сервері
    PORT          порт вебінтерфейсу (8765)

Бекенд написано на стандартній бібліотеці Python, без Flask: він віддає сторінку, стрімить
відповідь моделі й запускає згенеровані тести через pytest у тимчасовій теці.
"""

import ast
import builtins
import json
import os
import re
import subprocess
import sys
import tempfile
import time
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path

import openai
from openai import OpenAI

from prompts import FIX_PROMPT, build_messages

BASE_URL = os.environ.get("LLM_BASE_URL", "http://localhost:11434/v1")
MODEL = os.environ.get("LLM_MODEL", "qwen3-4b-testforge")
PORT = int(os.environ.get("PORT", "8765"))

# Параметри генерації (обґрунтування — у README.md):
TEMPERATURE = 0.2        # код має бути передбачуваним; невелика випадковість дає змогу перегенерувати інший варіант
MAX_TOKENS = 1200        # 6–15 тестів вміщаються в ~400–900 токенів; ліміт захищає від зациклення
MAX_CODE_CHARS = 6000    # ≈ 2000 токенів коду: разом із промптом (~700) і відповіддю (1200) вкладаємося в контекст 4096
REQUEST_TIMEOUT = 180    # секунд на один запит до моделі
PYTEST_TIMEOUT = 30      # секунд на прогін тестів

STATIC = Path(__file__).parent / "static"
client = OpenAI(base_url=BASE_URL, api_key="local", timeout=REQUEST_TIMEOUT, max_retries=0)


def extract_code(text):
    """Витягує вміст першого блоку ```python ... ``` (або весь текст, якщо блоку немає)."""
    match = re.search(r"```(?:python|py)?\s*\n(.*?)```", text, re.S)
    if match:
        return match.group(1).strip() + "\n"
    if "```" in text:  # блок відкрито, але не закрито — відповідь обрізана лімітом токенів
        return text.split("```", 1)[1].split("\n", 1)[-1].strip() + "\n"
    return text.strip() + "\n"


def friendly_error(exc):
    """Перетворює виняток клієнта OpenAI на зрозуміле користувачу повідомлення."""
    if isinstance(exc, openai.APIConnectionError) and not isinstance(exc, openai.APITimeoutError):
        return f"Не вдалося підключитися до моделі за адресою {BASE_URL}. Запустіть рантайм (наприклад, `ollama serve`)."
    if isinstance(exc, openai.APITimeoutError):
        return f"Модель не відповіла за {REQUEST_TIMEOUT} с. Спробуйте коротший код або меншу модель."
    if "repeat limit" in str(exc):  # Ollama обриває генерацію, коли модель повторює ті самі токени
        return "Модель зациклилася (повторювала той самий фрагмент), і рантайм перервав генерацію. Натисніть «Згенерувати» ще раз."
    if isinstance(exc, openai.NotFoundError):
        return f"Модель «{MODEL}» не знайдена на сервері. Створіть її: `ollama create {MODEL} -f Modelfile` (див. README)."
    if isinstance(exc, openai.APIStatusError):
        return f"Сервер моделі повернув помилку {exc.status_code}: {exc.message}"
    return f"Неочікувана помилка: {exc}"


def fix_parametrize(tests):
    """Додає в тестові функції параметри з @pytest.mark.parametrize, яких модель забула.

    Мала модель систематично пише `@parametrize("a, b", ...)` над `def test_x():` без аргументів —
    pytest тоді не може зібрати весь файл. Помилка механічна, тож виправляємо її кодом, а не моделлю.
    Повертає (тести, кількість виправлених функцій).
    """
    try:
        tree = ast.parse(tests)
    except SyntaxError:
        return tests, 0
    lines = tests.splitlines(keepends=True)
    edits = []
    for node in ast.walk(tree):
        if not isinstance(node, ast.FunctionDef) or node.args.vararg or node.args.kwarg:
            continue
        have = [a.arg for a in node.args.args]
        missing = []
        for dec in node.decorator_list:
            if (isinstance(dec, ast.Call) and getattr(dec.func, "attr", "") == "parametrize" and dec.args
                    and isinstance(dec.args[0], ast.Constant) and isinstance(dec.args[0].value, str)):
                for name in dec.args[0].value.split(","):
                    name = name.strip()
                    if name.isidentifier() and name not in have and name not in missing:
                        missing.append(name)
        if missing:
            edits.append((node, missing))
    for node, missing in sorted(edits, key=lambda e: -e[0].lineno):  # з кінця, щоб не зсувати рядки
        i = node.lineno - 1
        line = lines[i]
        start = line.find("(", line.find("def " + node.name))
        end = line.find(")", start)
        if start < 0 or end < 0:
            continue
        inside = line[start + 1:end].strip()
        lines[i] = line[:start + 1] + ", ".join(([inside] if inside else []) + missing) + line[end:]
    return "".join(lines), len(edits)


def check_tests(tests, code=None):
    """Перевіряє, що відповідь моделі — коректний Python із тестами; повертає текст проблеми або None."""
    try:
        tree = ast.parse(tests)
    except SyntaxError as exc:
        return f"Модель повернула некоректний Python (рядок {exc.lineno}: {exc.msg}). Натисніть «Виправити» або «Згенерувати» ще раз."
    names = [n.name for n in ast.walk(tree) if isinstance(n, (ast.FunctionDef, ast.AsyncFunctionDef))]
    if not any(name.startswith("test") for name in names):
        return "У відповіді моделі немає жодної функції test_… — це не pytest-тести. Спробуйте ще раз."
    missing = undefined_calls(tree, code) if code else []
    if missing:
        return (f"Тести викликають функції, яких немає у вашому коді: {', '.join(missing)} "
                "(описка в назві або функція з прикладу в промпті).")
    return None


def defined_names(tree):
    """Усі імена, які модуль сам визначає: функції, класи, імпорти, присвоєння, параметри."""
    found = set()
    for n in ast.walk(tree):
        if isinstance(n, (ast.FunctionDef, ast.AsyncFunctionDef, ast.ClassDef)):
            found.add(n.name)
        elif isinstance(n, (ast.Import, ast.ImportFrom)):
            found.update((a.asname or a.name).split(".")[0] for a in n.names)
        elif isinstance(n, ast.Name) and isinstance(n.ctx, ast.Store):
            found.add(n.id)
        elif isinstance(n, ast.arg):
            found.add(n.arg)
        elif isinstance(n, ast.ExceptHandler) and n.name:
            found.add(n.name)
    return found


def undefined_calls(tests_tree, code):
    """Імена, які тести викликають, але ніхто не визначає (ні тести, ні код користувача, ні builtins).
    Типовий випадок — модель копіює функцію safe_div з few-shot прикладу."""
    try:
        known = defined_names(ast.parse(code))
    except SyntaxError:
        return []
    known |= defined_names(tests_tree) | set(dir(builtins))
    calls = {n.func.id for n in ast.walk(tests_tree) if isinstance(n, ast.Call) and isinstance(n.func, ast.Name)}
    return sorted(calls - known)


def run_pytest(code, tests):
    """Записує код і тести в тимчасову теку й запускає pytest; повертає підсумок і вивід."""
    with tempfile.TemporaryDirectory(prefix="testforge_") as tmp:
        Path(tmp, "solution.py").write_text(code, encoding="utf-8")
        Path(tmp, "test_solution.py").write_text(tests, encoding="utf-8")
        cmd = [sys.executable, "-m", "pytest", "test_solution.py", "-q", "--tb=short", "--no-header",
               "-p", "no:cacheprovider", "-p", "no:anyio", "-o", "console_output_style=classic"]
        try:
            proc = subprocess.run(cmd, cwd=tmp, capture_output=True, text=True, encoding="utf-8",
                                  errors="replace", timeout=PYTEST_TIMEOUT)
        except subprocess.TimeoutExpired:
            return {"status": "timeout", "output": f"Тести не завершилися за {PYTEST_TIMEOUT} с — "
                                                   "можливо, у коді або тестах нескінченний цикл."}
        output = (proc.stdout + proc.stderr).strip()
        counts = {key: int(num) for num, key in re.findall(r"(\d+) (passed|failed|error|errors|xfailed|xpassed|skipped)", output)}
        counts["error"] = counts.pop("errors", 0) + counts.get("error", 0)
        if "error during collection" in output or "ERROR collecting" in output:
            status = "broken"  # файл тестів не зібрався (напр. неправильний parametrize) — жоден тест не запустився
        else:
            status = "passed" if proc.returncode == 0 else "failed"
        return {"status": status, "counts": counts, "output": output[-6000:]}


def needs_repair(result):
    """Чи варто автоматично попросити модель виправити тести: вони не компілюються або не збираються."""
    return result["status"] in ("invalid", "broken")


class Handler(BaseHTTPRequestHandler):
    protocol_version = "HTTP/1.1"

    def log_message(self, fmt, *args):
        sys.stderr.write("[%s] %s\n" % (time.strftime("%H:%M:%S"), fmt % args))

    # ---------- допоміжне ----------
    def send_json(self, data, status=200):
        body = json.dumps(data, ensure_ascii=False).encode()
        self.send_response(status)
        self.send_header("Content-Type", "application/json; charset=utf-8")
        self.send_header("Content-Length", str(len(body)))
        self.end_headers()
        self.wfile.write(body)

    def read_json(self):
        length = int(self.headers.get("Content-Length", 0))
        return json.loads(self.rfile.read(length) or b"{}")

    def send_event(self, **event):
        """Одна подія стріму: рядок JSON (NDJSON), відправлений окремим chunk'ом."""
        data = (json.dumps(event, ensure_ascii=False) + "\n").encode()
        self.wfile.write(b"%x\r\n%s\r\n" % (len(data), data))
        self.wfile.flush()

    # ---------- маршрути ----------
    def do_GET(self):
        if self.path == "/api/health":
            return self.health()
        name = "index.html" if self.path in ("/", "/index.html") else self.path.lstrip("/")
        file = (STATIC / name).resolve()
        if STATIC.resolve() not in file.parents or not file.is_file():
            return self.send_json({"error": "not found"}, 404)
        types = {".html": "text/html", ".js": "text/javascript", ".css": "text/css"}
        body = file.read_bytes()
        self.send_response(200)
        self.send_header("Content-Type", types.get(file.suffix, "application/octet-stream") + "; charset=utf-8")
        self.send_header("Content-Length", str(len(body)))
        self.end_headers()
        self.wfile.write(body)

    def do_POST(self):
        try:
            data = self.read_json()
        except json.JSONDecodeError:
            return self.send_json({"error": "Некоректний JSON у запиті."}, 400)
        if self.path == "/api/generate":
            return self.generate(data)
        if self.path == "/api/run":
            return self.run_tests(data)
        self.send_json({"error": "not found"}, 404)

    def health(self):
        try:
            models = [m.id for m in client.with_options(timeout=5).models.list()]
        except Exception as exc:  # noqa: BLE001 — показуємо будь-яку причину користувачу
            return self.send_json({"ok": False, "error": friendly_error(exc), "model": MODEL})
        if MODEL not in models and f"{MODEL}:latest" not in models:
            return self.send_json({"ok": False, "model": MODEL,
                                   "error": f"Модель «{MODEL}» не знайдена в рантаймі. Створіть її командою "
                                            f"`ollama create {MODEL} -f Modelfile` (див. README) або завантажте `ollama pull {MODEL}`."})
        self.send_json({"ok": True, "model": MODEL, "base_url": BASE_URL})

    def generate(self, data):
        code = (data.get("code") or "").strip()
        if not code:
            return self.send_json({"error": "Вставте код функції."}, 400)
        if len(code) > MAX_CODE_CHARS:
            return self.send_json({"error": f"Код задовгий ({len(code)} символів, максимум {MAX_CODE_CHARS}): "
                                            "мала модель з контекстом 4096 токенів його не вмістить. Вставте одну функцію."}, 400)
        try:
            user_tree = ast.parse(code)
        except SyntaxError as exc:
            return self.send_json({"error": f"У вашому коді синтаксична помилка (рядок {exc.lineno}: {exc.msg})."}, 400)
        no_defs = not any(isinstance(n, (ast.FunctionDef, ast.AsyncFunctionDef, ast.ClassDef)) for n in user_tree.body)

        history = []
        if data.get("previous_tests") and data.get("pytest_output"):  # запит «Виправити»
            history = [{"role": "assistant", "content": "```python\n" + data["previous_tests"] + "```"},
                       {"role": "user", "content": FIX_PROMPT.format(output=data["pytest_output"][-3000:])}]

        self.send_response(200)
        self.send_header("Content-Type", "application/x-ndjson; charset=utf-8")
        self.send_header("Transfer-Encoding", "chunked")
        self.send_header("Cache-Control", "no-cache")
        self.end_headers()

        start, first, text, usage, finish = time.perf_counter(), None, "", None, None
        try:
            stream = client.chat.completions.create(
                model=MODEL, messages=build_messages(code, history), stream=True,
                temperature=TEMPERATURE, max_tokens=MAX_TOKENS, stream_options={"include_usage": True},
            )
            for chunk in stream:
                if chunk.choices:
                    delta = chunk.choices[0].delta.content or ""
                    finish = chunk.choices[0].finish_reason or finish
                    if delta:
                        first = first or time.perf_counter()
                        text += delta
                        self.send_event(type="token", text=delta)
                if chunk.usage:
                    usage = chunk.usage
        except (BrokenPipeError, ConnectionResetError):
            return  # користувач натиснув «Зупинити» або закрив сторінку
        except Exception as exc:  # noqa: BLE001
            self.send_event(type="error", message=friendly_error(exc))
            return self.end_stream()

        end = time.perf_counter()
        tests, fixed = fix_parametrize(extract_code(text))
        tokens = usage.completion_tokens if usage else None
        stats = {"ttft": round(first - start, 2) if first else None, "tokens": tokens, "seconds": round(end - start, 1),
                 "tokens_per_s": round((tokens - 1) / (end - first), 1) if tokens and first and end > first else None,
                 "fixed_parametrize": fixed}
        problem = check_tests(tests, code) if text.strip() else "Модель повернула порожню відповідь. Спробуйте ще раз."
        if finish == "length":
            problem = (f"Відповідь обрізано на ліміті {MAX_TOKENS} токенів — тести можуть бути неповними. " + (problem or "")).strip()
        if no_defs and not problem:
            problem = ("У коді немає жодної функції чи класу — модель тестує скрипт «наосліп», тести можуть бути "
                       "беззмістовними. Загорніть логіку у функцію.")
        self.send_event(type="done", tests=tests, stats=stats, warning=problem)
        self.end_stream()

    def end_stream(self):
        try:
            self.wfile.write(b"0\r\n\r\n")
            self.wfile.flush()
        except OSError:
            pass

    def run_tests(self, data):
        code, tests = data.get("code") or "", data.get("tests") or ""
        problem = check_tests(tests, code)
        if problem:
            return self.send_json({"status": "invalid", "output": problem})
        self.send_json(run_pytest(code, tests))


def main():
    server = ThreadingHTTPServer(("127.0.0.1", PORT), Handler)
    print(f"TestForge: http://localhost:{PORT}  (модель {MODEL} на {BASE_URL})")
    try:
        server.serve_forever()
    except KeyboardInterrupt:
        print("\nЗупинено.")


if __name__ == "__main__":
    main()
