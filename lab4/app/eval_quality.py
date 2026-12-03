"""Перевірка якості: проганяє 10 запитів з eval_cases.py через модель і pytest.

Для кожного запиту зберігає відповідь моделі й результат pytest у eval/<label>.md,
а підсумок дописує в eval/quality.csv. Параметри генерації ті самі, що в застосунку.
З --repair повторює логіку застосунку: якщо тести не компілюються або не збираються,
один раз надсилає моделі помилку й просить виправити (у CSV статус отримує суфікс «+fix»).

    python eval_quality.py --model qwen3:4b-instruct-2507-q4_K_M --label before
    python eval_quality.py --model qwen3-4b-testforge --label after --repair
"""

import argparse
import csv
import time
from pathlib import Path

from openai import OpenAI

import app
from eval_cases import CASES
from prompts import FIX_PROMPT, build_messages

OUT = Path(__file__).parent / "eval"


def ask(client, args, messages):
    """Один запит до моделі; повертає (текст, токени, причина завершення або 'error: …')."""
    try:
        resp = client.chat.completions.create(model=args.model, messages=messages,
                                              temperature=args.temperature, max_tokens=app.MAX_TOKENS)
        return resp.choices[0].message.content or "", resp.usage.completion_tokens, resp.choices[0].finish_reason
    except Exception as exc:  # noqa: BLE001 — напр. Ollama обірвала зациклену генерацію
        return "", 0, "error: " + app.friendly_error(exc)


def evaluate(code, text, finish):
    tests, _ = app.fix_parametrize(app.extract_code(text))
    problem = finish if finish.startswith("error") else app.check_tests(tests, code)
    result = {"status": "invalid", "counts": {}, "output": problem} if problem else app.run_pytest(code, tests)
    return tests, result


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--model", required=True)
    parser.add_argument("--label", required=True)
    parser.add_argument("--base-url", default=app.BASE_URL)
    parser.add_argument("--temperature", type=float, default=app.TEMPERATURE)
    parser.add_argument("--repair", action="store_true", help="автоматично виправляти зламані тести (як у застосунку)")
    args = parser.parse_args()

    client = OpenAI(base_url=args.base_url, api_key="local", timeout=app.REQUEST_TIMEOUT, max_retries=0)
    OUT.mkdir(exist_ok=True)
    report = [f"# Якість генерації тестів: {args.model} ({args.label})\n",
              f"temperature={args.temperature}, max_tokens={app.MAX_TOKENS}, автовиправлення: {args.repair}\n"]
    rows = []
    for name, code in CASES.items():
        code = code.strip() + "\n"
        start = time.perf_counter()
        text, tokens, finish = ask(client, args, build_messages(code))
        tests, result = evaluate(code, text, finish)
        repaired = False
        if args.repair and app.needs_repair(result):
            report.append(f"\n## {name} — перша спроба: {result['status']}\n<details><summary>тести й помилка</summary>\n\n"
                          f"```python\n{tests}```\n\n```\n{(result['output'] or '')[-1500:]}\n```\n</details>\n")
            history = [{"role": "assistant", "content": "```python\n" + tests + "```"},
                       {"role": "user", "content": FIX_PROMPT.format(output=(result["output"] or "")[-3000:])}]
            text, more, finish = ask(client, args, build_messages(code, history))
            tokens += more
            tests, result = evaluate(code, text, finish)
            repaired = True
        seconds = time.perf_counter() - start
        c = result.get("counts", {})
        passed, total = c.get("passed", 0), sum(c.get(k, 0) for k in ("passed", "failed", "error", "xfailed", "xpassed"))
        status = result["status"] + ("+fix" if repaired else "")
        rows.append({"label": args.label, "model": args.model, "case": name, "status": status,
                     "passed": passed, "total": total, "tokens": tokens,
                     "seconds": round(seconds, 1), "truncated": finish == "length"})
        print(f"{name:16} {status:12} {passed}/{total}  {tokens} tok  {seconds:.1f} s  {finish}")
        report += [f"\n## {name} — {status}, пройшло {passed}/{total}\n",
                   "```python\n" + tests + "```\n",
                   "<details><summary>вивід pytest</summary>\n\n```\n" + (result["output"] or "")[-2500:] + "\n```\n</details>\n"]

    passed, total = sum(r["passed"] for r in rows), sum(r["total"] for r in rows)
    runnable = sum(r["status"].split("+")[0] in ("passed", "failed") for r in rows)
    all_green = sum(r["status"].split("+")[0] == "passed" for r in rows)
    summary = (f"\n**Підсумок:** тести запустилися в {runnable}/10 відповідях, усі зелені в {all_green}/10, "
               f"пройшло {passed}/{total} тестів ({passed / max(total, 1):.0%}).\n")
    print(summary)
    report.insert(2, summary)
    (OUT / f"{args.label}.md").write_text("".join(report), encoding="utf-8")

    csv_path = OUT / "quality.csv"
    new = not csv_path.exists()
    with csv_path.open("a", newline="", encoding="utf-8") as f:
        writer = csv.DictWriter(f, fieldnames=list(rows[0]))
        if new:
            writer.writeheader()
        writer.writerows(rows)


if __name__ == "__main__":
    main()
