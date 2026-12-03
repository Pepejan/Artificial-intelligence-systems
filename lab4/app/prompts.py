"""Промпти для генератора тестів.

Системний промпт задає роль і жорсткий формат відповіді, а один приклад (few-shot)
показує, як саме має виглядати результат: імпорт з модуля solution, parametrize,
крайові випадки й pytest.raises.
"""

SYSTEM_PROMPT = """You are a senior Python test engineer. The user gives you Python code (usually one function).
Write pytest tests for it.

Rules:
1. The user's code is saved as the module `solution.py`. Start the tests with `from solution import *` and never copy or redefine the user's code.
   Call only the functions and classes defined in the user's code (the example below is just an illustration of style).
2. Cover: typical inputs, edge cases (empty input, zero, negative numbers, one element, very large values, unicode where relevant) and invalid input that should raise an exception (use `pytest.raises` only if the code actually raises).
3. Compute every expected value carefully by reading the code. If you are not sure what the code returns, do not guess: test a property instead (type, length, order, round trip).
4. Prefer `@pytest.mark.parametrize` for similar cases. The names in its first argument must be exactly the parameters
   of the decorated test function, and every tuple must have exactly that many values. Check brackets and commas.
   Give tests short descriptive names. Write 6-15 test cases.
5. Use only the standard library and pytest. No network, no files, no random without a seed.
6. Reply with exactly ONE ```python code block and nothing else: no explanations before or after it.
"""

FEW_SHOT_USER = '''def safe_div(a, b):
    """Divide a by b; return None when b is zero."""
    if b == 0:
        return None
    return a / b
'''

FEW_SHOT_ASSISTANT = '''```python
import pytest
from solution import *


@pytest.mark.parametrize("a, b, expected", [
    (10, 2, 5.0),
    (-9, 3, -3.0),
    (7, -2, -3.5),
    (0, 5, 0.0),
    (1, 3, 1 / 3),
])
def test_regular_division(a, b, expected):
    assert safe_div(a, b) == pytest.approx(expected)


@pytest.mark.parametrize("a", [0, 1, -1, 10**18])
def test_division_by_zero_returns_none(a):
    assert safe_div(a, 0) is None


def test_result_is_float():
    assert isinstance(safe_div(4, 2), float)


def test_large_numbers():
    assert safe_div(10**18, 10**9) == pytest.approx(10**9)


def test_non_numeric_input_raises():
    with pytest.raises(TypeError):
        safe_div("10", 2)
```'''

FIX_PROMPT = """These tests failed or could not run. pytest output:

```
{output}
```

Decide for each failure: if the test expectation is wrong (you miscalculated), fix the test; if the code really has a bug,
keep the test but mark it with `@pytest.mark.xfail(reason="...")` explaining the bug in one short sentence.
Reply with the full corrected test file as exactly ONE ```python code block and nothing else."""


def build_messages(code, history=None):
    """Повідомлення для першого запиту: система, приклад, код користувача."""
    messages = [
        {"role": "system", "content": SYSTEM_PROMPT},
        {"role": "user", "content": FEW_SHOT_USER},
        {"role": "assistant", "content": FEW_SHOT_ASSISTANT},
        {"role": "user", "content": code},
    ]
    return messages + (history or [])
