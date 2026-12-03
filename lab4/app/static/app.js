// TestForge — фронтенд: стрімінг тестів від /api/generate і прогін через /api/run.

const EXAMPLES = {
  "is_palindrome": `def is_palindrome(s: str) -> bool:
    """True, якщо рядок читається однаково в обидва боки (без урахування регістру й пробілів)."""
    cleaned = "".join(ch.lower() for ch in s if ch.isalnum())
    return cleaned == cleaned[::-1]
`,
  "fizzbuzz": `def fizzbuzz(n: int) -> str:
    if n <= 0:
        raise ValueError("n must be positive")
    if n % 15 == 0:
        return "FizzBuzz"
    if n % 3 == 0:
        return "Fizz"
    if n % 5 == 0:
        return "Buzz"
    return str(n)
`,
  "median (з багом)": `def median(numbers):
    """Медіана списку чисел."""
    s = sorted(numbers)
    return s[len(s) // 2]
`,
  "parse_duration": `def parse_duration(text: str) -> int:
    """'1h 30m 15s' -> кількість секунд. Порядок частин довільний, кожна частина необовʼязкова."""
    import re
    units = {"h": 3600, "m": 60, "s": 1}
    parts = re.findall(r"(\\d+)\\s*([hms])", text.lower())
    if not parts:
        raise ValueError(f"cannot parse duration: {text!r}")
    return sum(int(value) * units[unit] for value, unit in parts)
`,
};

const $ = (id) => document.getElementById(id);
const state = { tests: "", output: "", controller: null, autoFixed: false };

function show(el, visible) { el.hidden = !visible; }
function setError(msg) { $("error").textContent = msg || ""; show($("error"), !!msg); }
function setWarning(msg) { $("warning").textContent = msg || ""; show($("warning"), !!msg); }

function setBusy(busy) {
  $("generate").disabled = busy;
  show($("stop"), busy);
  $("run").disabled = busy || !state.tests;
  $("fix").disabled = busy || !state.tests || !state.output;
  $("copy").disabled = $("download").disabled = busy || !state.tests;
}

async function checkHealth() {
  const box = $("status");
  try {
    const r = await (await fetch("/api/health")).json();
    box.className = "status " + (r.ok ? "ok" : "bad");
    $("status-text").textContent = r.ok ? `модель ${r.model} готова` : "модель недоступна";
    box.title = r.ok ? r.base_url : r.error;
    if (!r.ok) setError(r.error);
    else if ($("error").textContent.includes("модел")) setError("");
  } catch {
    box.className = "status bad";
    $("status-text").textContent = "бекенд не відповідає";
    setError("Бекенд TestForge не відповідає. Перевірте, що запущено `python app.py`.");
  }
}

async function generate({ fix = false } = {}) {
  const code = $("code").value;
  setError(""); setWarning("");
  if (!code.trim()) return setError("Вставте код функції.");
  const body = { code };
  if (fix) Object.assign(body, { previous_tests: state.tests, pytest_output: state.output });

  const out = $("tests");
  out.textContent = ""; out.classList.add("cursor");
  $("stats").textContent = fix ? "Надсилаю моделі вивід pytest…" : "Чекаю на перший токен…";
  state.tests = ""; if (!fix) { state.output = ""; state.autoFixed = false; show($("result-panel"), false); }
  state.controller = new AbortController();
  setBusy(true);

  let text = "";
  try {
    const resp = await fetch("/api/generate", {
      method: "POST", headers: { "Content-Type": "application/json" },
      body: JSON.stringify(body), signal: state.controller.signal,
    });
    if (!resp.ok) {
      const err = await resp.json().catch(() => ({}));
      throw new Error(err.error || `Помилка сервера ${resp.status}`);
    }
    const reader = resp.body.getReader();
    const decoder = new TextDecoder();
    let buffer = "";
    for (;;) {
      const { value, done } = await reader.read();
      if (done) break;
      buffer += decoder.decode(value, { stream: true });
      let nl;
      while ((nl = buffer.indexOf("\n")) >= 0) {
        const line = buffer.slice(0, nl); buffer = buffer.slice(nl + 1);
        if (!line.trim()) continue;
        const ev = JSON.parse(line);
        if (ev.type === "token") {
          text += ev.text; out.textContent = text; out.scrollTop = out.scrollHeight;
          $("stats").textContent = "Генерую…";
        } else if (ev.type === "error") {
          throw new Error(ev.message);
        } else if (ev.type === "done") {
          state.tests = ev.tests; out.textContent = ev.tests;
          const s = ev.stats;
          $("stats").textContent = `TTFT ${s.ttft ?? "—"} с · ${s.tokens ?? "?"} токенів · ${s.tokens_per_s ?? "—"} tok/s · усього ${s.seconds} с` +
            (s.fixed_parametrize ? ` · автоматично додано параметри parametrize у ${s.fixed_parametrize} функц.` : "");
          setWarning(ev.warning);
        }
      }
    }
    if (!state.tests && text) throw new Error("Стрім обірвався до завершення відповіді. Спробуйте ще раз.");
  } catch (e) {
    if (e.name === "AbortError") { $("stats").textContent = "Зупинено."; state.tests = ""; }
    else { setError(e.message); $("stats").textContent = ""; if (!text) out.innerHTML = '<span class="muted">Тестів немає.</span>'; }
  } finally {
    out.classList.remove("cursor");
    state.controller = null;
    setBusy(false);
  }
  if (!state.tests) return;
  const warning = $("warning").textContent;
  if (warning.includes("некоректний Python")) {
    state.output = warning;
    autoFix("тести не компілюються");
  } else if (!warning.includes("функції test_")) {
    runTests();
  }
}

// Один автоматичний повтор: якщо тести не компілюються або pytest не може їх зібрати,
// надсилаємо моделі помилку — це виправляє більшість зламаних відповідей (див. eval/after-final.md).
function autoFix(reason) {
  if (state.autoFixed) return false;
  state.autoFixed = true;
  setWarning(`Автовиправлення: ${reason}, прошу модель виправити…`);
  generate({ fix: true });
  return true;
}

const HINTS = {
  passed: "Усі тести пройшли.",
  failed: "Частина тестів впала. Це або баг у вашому коді, або модель помилилася в очікуваному значенні — " +
          "прочитайте вивід. Кнопка «Виправити» попросить модель розібратися: помилкові тести вона виправить, " +
          "а справжні баги позначить xfail з поясненням.",
  invalid: "Тести некоректні — запустити їх не вдалося.",
  broken: "pytest не зміг зібрати файл тестів (найчастіше — помилка в @pytest.mark.parametrize), жоден тест не запустився.",
  timeout: "Прогін перервано за таймаутом.",
};

async function runTests() {
  setError("");
  $("run").disabled = true;
  $("result-hint").textContent = "Запускаю pytest…"; $("result").textContent = ""; $("badges").innerHTML = "";
  show($("result-panel"), true);
  try {
    const resp = await fetch("/api/run", {
      method: "POST", headers: { "Content-Type": "application/json" },
      body: JSON.stringify({ code: $("code").value, tests: state.tests }),
    });
    const r = await resp.json();
    state.output = r.output || "";
    $("result").textContent = r.output || "";
    $("result-hint").textContent = HINTS[r.status] || "";
    for (const [key, n] of Object.entries(r.counts || {})) {
      if (n) $("badges").insertAdjacentHTML("beforeend", `<span class="badge ${key}">${n} ${key}</span>`);
    }
    if (!$("badges").children.length) $("badges").innerHTML = `<span class="badge info">${r.status}</span>`;
    var broken = r.status === "broken" || r.status === "invalid";
  } catch (e) {
    setError("Не вдалося запустити тести: " + e.message);
  } finally {
    setBusy(false);
  }
  if (broken) autoFix("pytest не зміг зібрати тести");
}

$("generate").onclick = () => generate();
$("fix").onclick = () => generate({ fix: true });
$("run").onclick = runTests;
$("stop").onclick = () => state.controller?.abort();
$("copy").onclick = async () => { await navigator.clipboard.writeText(state.tests); $("copy").textContent = "Скопійовано"; setTimeout(() => ($("copy").textContent = "Копіювати"), 1500); };
$("download").onclick = () => {
  const a = Object.assign(document.createElement("a"), { href: URL.createObjectURL(new Blob([state.tests], { type: "text/x-python" })), download: "test_solution.py" });
  a.click(); URL.revokeObjectURL(a.href);
};
$("code").addEventListener("input", () => { $("code-info").textContent = `${$("code").value.length} / 6000 символів`; });
$("code").addEventListener("keydown", (e) => {
  if (e.key === "Tab") { e.preventDefault(); document.execCommand("insertText", false, "    "); }
  if (e.key === "Enter" && (e.ctrlKey || e.metaKey)) generate();
});

for (const name of Object.keys(EXAMPLES)) $("examples").add(new Option(name, name));
$("examples").onchange = (e) => {
  if (!e.target.value) return;
  $("code").value = EXAMPLES[e.target.value]; e.target.value = "";
  $("code").dispatchEvent(new Event("input"));
};

checkHealth();
setInterval(checkHealth, 15000);
