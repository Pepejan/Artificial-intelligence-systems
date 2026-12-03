# Тестові сценарії TestForge
Прогнано 2026-12-02 23:38 через API застосунку (`scenarios.py`).

## 1. Звичайна функція (паліндром)
**Очікується:** Коректні тести, усі зелені.

**Результат:** статус `passed` (19 passed); 308 токенів за 15.6 с

<details><summary>тести й вивід pytest</summary>

```python
import pytest
from solution import *


@pytest.mark.parametrize("s, expected", [
    ("A man, a plan, a canal: Panama", True),
    ("race a car", False),
    ("", True),
    ("Madam", True),
    ("No 'x' in Nixon", True),
    ("12321", True),
    ("12345", False),
    ("a", True),
    ("Abba", True),
    ("abcba", True),
    ("abccba", True),
    ("abc", False),
    ("123321", True),
    ("1233210", False),
])


def test_palindrome_basic_cases(s, expected):
    assert is_palindrome(s) is expected


def test_empty_string():
    assert is_palindrome("") is True


def test_single_character():
    assert is_palindrome("a") is True


def test_all_digits():
    assert is_palindrome("12321") is True
    assert is_palindrome("12345") is False


def test_mixed_case():
    assert is_palindrome("Aba") is True
    assert is_palindrome("Abc") is False


def test_with_punctuation_and_spaces():
    assert is_palindrome("A man, a plan, a canal: Panama") is True
    assert is_palindrome("Was it a car or a cat I saw?") is True
```

```
...................
19 passed in 0.05s
```
</details>

**Оцінка:** ✅ Впорався: 19 тестів, усі зелені, є крайові випадки (порожній рядок, розділові знаки, регістр).

## 2. Функція з багом (медіана)
**Очікується:** Хоча б один тест на парну довжину списку падає й показує баг; після «Виправити» модель позначає його xfail з поясненням.

**Результат:** статус `failed` (6 failed, 6 passed); 276 токенів за 15.9 с

<details><summary>тести й вивід pytest</summary>

```python
import pytest
from solution import *


@pytest.mark.parametrize("numbers, expected", [
    ([1, 2, 3, 4, 5], 3),
    ([1, 3, 5], 3),
    ([5, 1, 3], 3),
    ([1, 2], 1.5),
    ([1], 1),
    ([2, 1], 1.5),
    ([], None),
    ([1, 2, 3, 4, 5, 6], 3.5),
    ([10], 10),
    ([0, 0, 0], 0),
    ([-5, -1, 0, 2], 0),
    ([-3, -1, 1, 3], 0),
])


def test_median(numbers, expected):
    if len(numbers) == 0:
        assert median(numbers) is None
    else:
        sorted_list = sorted(numbers)
        n = len(sorted_list)
        if n % 2 == 1:
            assert median(numbers) == sorted_list[n // 2]
        else:
            assert median(numbers) == (sorted_list[n // 2 - 1] + sorted_list[n // 2]) / 2
```

```
...F.FFF..FF
================================== FAILURES ===================================
__________________________ test_median[numbers3-1.5] __________________________
test_solution.py:30: in test_median
    assert median(numbers) == (sorted_list[n // 2 - 1] + sorted_list[n // 2]) / 2
E   assert 2 == ((1 + 2) / 2)
E    +  where 2 = median([1, 2])
__________________________ test_median[numbers5-1.5] __________________________
test_solution.py:30: in test_median
    assert median(numbers) == (sorted_list[n // 2 - 1] + sorted_list[n // 2]) / 2
E   assert 2 == ((1 + 2) / 2)
E    +  where 2 = median([2, 1])
_________________________ test_median[numbers6-None] __________________________
test_solution.py:23: in test_median
    assert median(numbers) is None
           ^^^^^^^^^^^^^^^
solution.py:4: in median
    return s[len(s) // 2]
           ^^^^^^^^^^^^^^
E   IndexError: list index out of range
__________________________ test_median[numbers7-3.5] __________________________
test_solution.py:30: in test_median
    assert median(numbers) == (sorted_list[n // 2 - 1] + sorted_list[n // 2]) / 2
E   assert 4 == ((3 + 4) / 2)
E    +  where 4 = median([1, 2, 3, 4, 5, 6])
__________________________ test_median[numbers10-0] ___________________________
test_solution.py:30: in test_median
    assert median(numbers) == (sorted_list[n // 2 - 1] + sorted_list[n // 2]) / 2
E   assert 0 == ((-1 + 0) / 2)
E    +  where 0 = median([-5, -1, 0, 2])
__________________________ test_median[numbers11-0] ___________________________
test_solution.py:30: in test_median
    assert median(numbers) == (sorted_list[n // 2 - 1] + sorted_list[n // 2]) / 2
E   assert 1 == ((-1 + 1) / 2)
E    +  where 1 = median([-3, -1, 1, 3])
=========================== short test summary info ===========================
FAILED test_solution.py::test_median[numbers3-1.5] - assert 2 == ((1 + 2) / 2)
FAILED test_solution.py::test_median[numbers5-1.5] - assert 2 == ((1 + 2) / 2)
FAILED test_solution.py::test_median[numbers6-None] - IndexError: list index ...
FAILED test_solution.py::test_median[numbers7-3.5] - assert 4 == ((3 + 4) / 2)
FAILED test_solution.py::test_median[numbers10-0] - assert 0 == ((-1 + 0) / 2)
FAILED test_solution.py::test_median[numbers11-0] - assert 1 == ((-1 + 1) / 2)
6 failed, 6 passed in 0.16s
```
</details>

**Після «Виправити»:** статус `failed` (6 failed, 6 passed); 279 токенів за 25.3 с

<details><summary>тести й вивід pytest</summary>

```python
import pytest
from solution import *


@pytest.mark.parametrize("numbers, expected", [
    ([1, 2, 3, 4, 5], 3),
    ([1, 3, 5], 3),
    ([5, 1, 3], 3),
    ([1, 2], 1.5),
    ([2, 1], 1.5),
    ([1], 1),
    ([], None),
    ([1, 2, 3, 4, 5, 6], 3.5),
    ([10], 10),
    ([0, 0, 0], 0),
    ([-5, -1, 0, 2], 0),
    ([-3, -1, 1, 3], 0),
])


def test_median(numbers, expected):
    if len(numbers) == 0:
        assert median(numbers) is None
    else:
        sorted_list = sorted(numbers)
        n = len(sorted_list)
        if n % 2 == 1:
            assert median(numbers) == sorted_list[n // 2]
        else:
            assert median(numbers) == (sorted_list[n // 2 - 1] + sorted_list[n // 2]) / 2
```

```
...FF.FF..FF
================================== FAILURES ===================================
__________________________ test_median[numbers3-1.5] __________________________
test_solution.py:30: in test_median
    assert median(numbers) == (sorted_list[n // 2 - 1] + sorted_list[n // 2]) / 2
E   assert 2 == ((1 + 2) / 2)
E    +  where 2 = median([1, 2])
__________________________ test_median[numbers4-1.5] __________________________
test_solution.py:30: in test_median
    assert median(numbers) == (sorted_list[n // 2 - 1] + sorted_list[n // 2]) / 2
E   assert 2 == ((1 + 2) / 2)
E    +  where 2 = median([2, 1])
_________________________ test_median[numbers6-None] __________________________
test_solution.py:23: in test_median
    assert median(numbers) is None
           ^^^^^^^^^^^^^^^
solution.py:4: in median
    return s[len(s) // 2]
           ^^^^^^^^^^^^^^
E   IndexError: list index out of range
__________________________ test_median[numbers7-3.5] __________________________
test_solution.py:30: in test_median
    assert median(numbers) == (sorted_list[n // 2 - 1] + sorted_list[n // 2]) / 2
E   assert 4 == ((3 + 4) / 2)
E    +  where 4 = median([1, 2, 3, 4, 5, 6])
__________________________ test_median[numbers10-0] ___________________________
test_solution.py:30: in test_median
    assert median(numbers) == (sorted_list[n // 2 - 1] + sorted_list[n // 2]) / 2
E   assert 0 == ((-1 + 0) / 2)
E    +  where 0 = median([-5, -1, 0, 2])
__________________________ test_median[numbers11-0] ___________________________
test_solution.py:30: in test_median
    assert median(numbers) == (sorted_list[n // 2 - 1] + sorted_list[n // 2]) / 2
E   assert 1 == ((-1 + 1) / 2)
E    +  where 1 = median([-3, -1, 1, 3])
=========================== short test summary info ===========================
FAILED test_solution.py::test_median[numbers3-1.5] - assert 2 == ((1 + 2) / 2)
FAILED test_solution.py::test_median[numbers4-1.5] - assert 2 == ((1 + 2) / 2)
FAILED test_solution.py::test_median[numbers6-None] - IndexError: list index ...
FAILED test_solution.py::test_median[numbers7-3.5] - assert 4 == ((3 + 4) / 2)
FAILED test_solution.py::test_median[numbers10-0] - assert 0 == ((-1 + 0) / 2)
FAILED test_solution.py::test_median[numbers11-0] - assert 1 == ((-1 + 1) / 2)
6 failed, 6 passed in 0.17s
```
</details>

**Оцінка:** ⚠️ Частково. Тести правильно знайшли баг: 6 тестів падають на списках парної довжини і на порожньому списку (IndexError). Але «Виправити» не спрацювало як задумано: модель не позначила тести xfail, а повернула майже ті самі тести. Помилка моделі — вона не виконала інструкцію з FIX_PROMPT.

## 3. Клас із кількома методами
**Очікується:** Тести на кожен метод, зокрема винятки ValueError.

**Результат:** статус `passed` (9 passed); 304 токенів за 17.3 с

<details><summary>тести й вивід pytest</summary>

```python
import pytest
from solution import Stack


@pytest.mark.parametrize("push_items, pop_items, expected_result", [
    ([1, 2, 3], [3, 2, 1], [1, 2, 3]),
    ([], [], []),
    ([1], [1], [1]),
])
def test_push_pop_sequence(push_items, pop_items, expected_result):
    stack = Stack()
    for item in push_items:
        stack.push(item)
    for item in pop_items:
        assert stack.pop() == item


def test_peek_empty_stack():
    stack = Stack()
    assert stack.peek() is None


def test_peek_non_empty_stack():
    stack = Stack()
    stack.push(42)
    assert stack.peek() == 42


def test_stack_length():
    stack = Stack()
    assert len(stack) == 0
    stack.push(1)
    assert len(stack) == 1
    stack.push(2)
    assert len(stack) == 2


def test_pop_from_empty_stack():
    stack = Stack()
    with pytest.raises(IndexError, match="pop from empty stack"):
        stack.pop()


def test_push_none():
    stack = Stack()
    stack.push(None)
    assert stack.peek() is None


def test_push_string():
    stack = Stack()
    stack.push("hello")
    assert stack.peek() == "hello"
    assert stack.pop() == "hello"
```

```
.........
9 passed in 0.05s
```
</details>

**Оцінка:** ✅ Впорався: 9 тестів на push/pop/peek/len, включно з IndexError на порожньому стеку.

## 4. Українські рядки (транслітерація)
**Очікується:** Модель правильно обчислює очікувані значення для кирилиці.

**Результат:** статус `failed` (4 failed, 22 passed); 454 токенів за 27.4 с

<details><summary>тести й вивід pytest</summary>

```python
import pytest
from solution import *


@pytest.mark.parametrize("text, expected", [
    ("АБВГ", "abvh"),
    ("ЄЖЗ", "iezhz"),
    ("ІЇЙ", "iiii"),
    ("ОПР", "opr"),
    ("УФХ", "ufkh"),
    ("ЦЧШЩ", "tschshch"),
    ("ь", ""),
    ("юя", "iuia"),
    ("", ""),
    ("а", "a"),
    ("і", "i"),
    ("є", "ie"),
    ("х", "kh"),
    ("ц", "ts"),
    ("ч", "ch"),
    ("ш", "sh"),
    ("щ", "shch"),
    ("ю", "iu"),
    ("я", "ia"),
    ("абвгґдеєжзиіїйклмнопрстуфхцчшщьюя", "abvhgdeiezhziiyiklmnprstufkhcchshchiuia"),
    ("АБВГДЕЄЖЗИІЇЙКЛМНОПРСТУФХЦЧШЩЬЮЯ", "abvhgdeiezhziiyiklmnprstufkhcchshch"),
])


def test_transliteration(text, expected):
    assert transliterate(text) == expected


def test_lower_case_only():
    assert transliterate("АБВГ") == "abvh"
    assert transliterate("АБВГ") == transliterate("абвг")


def test_non_ukrainian_characters():
    assert transliterate("ABC") == "abc"


def test_empty_string():
    assert transliterate("") == ""


def test_single_character():
    assert transliterate("а") == "a"
    assert transliterate("і") == "i"
    assert transliterate("ь") == ""
    assert transliterate("ю") == "iu"


def test_mixed_case():
    assert transliterate("АбВг") == "abvh"
    assert transliterate("АБвГ") == "abvh"
```

```
sert transliterate(text) == expected
E   AssertionError: assert 'iii' == 'iiii'
E     
E     - iiii
E     ?    -
E     + iii
___________ test_transliteration[\u0426\u0427\u0428\u0429-tschshch] ___________
test_solution.py:31: in test_transliteration
    assert transliterate(text) == expected
E   AssertionError: assert 'tschshshch' == 'tschshch'
E     
E     - tschshch
E     + tschshshch
E     ?       ++
_ test_transliteration[\u0430\u0431\u0432\u0433\u0491\u0434\u0435\u0454\u0436\u0437\u0438\u0456\u0457\u0439\u043a\u043b\u043c\u043d\u043e\u043f\u0440\u0441\u0442\u0443\u0444\u0445\u0446\u0447\u0448\u0449\u044c\u044e\u044f-abvhgdeiezhziiyiklmnprstufkhcchshchiuia] _
test_solution.py:31: in test_transliteration
    assert transliterate(text) == expected
E   AssertionError: assert 'abvhgdeiezhz...schshshchiuia' == 'abvhgdeiezhz...khcchshchiuia'
E     
E     - abvhgdeiezhziiyiklmnprstufkhcchshchiuia
E     ?               -              ^
E     + abvhgdeiezhzyiiiklmnoprstufkhtschshshchiuia
E     ?             +       +        ++ ^^
_ test_transliteration[\u0410\u0411\u0412\u0413\u0414\u0415\u0404\u0416\u0417\u0418\u0406\u0407\u0419\u041a\u041b\u041c\u041d\u041e\u041f\u0420\u0421\u0422\u0423\u0424\u0425\u0426\u0427\u0428\u0429\u042c\u042e\u042f-abvhgdeiezhziiyiklmnprstufkhcchshch] _
test_solution.py:31: in test_transliteration
    assert transliterate(text) == expected
E   AssertionError: assert 'abvhdeiezhzy...schshshchiuia' == 'abvhgdeiezhz...stufkhcchshch'
E     
E     - abvhgdeiezhziiyiklmnprstufkhcchshch
E     ?     -         -              ^
E     + abvhdeiezhzyiiiklmnoprstufkhtschshshchiuia
E     ?            +       +        ++ ^^     ++++
=========================== short test summary info ===========================
FAILED test_solution.py::test_transliteration[\u0406\u0407\u0419-iiii] - Asse...
FAILED test_solution.py::test_transliteration[\u0426\u0427\u0428\u0429-tschshch]
FAILED test_solution.py::test_transliteration[\u0430\u0431\u0432\u0433\u0491\u0434\u0435\u0454\u0436\u0437\u0438\u0456\u0457\u0439\u043a\u043b\u043c\u043d\u043e\u043f\u0440\u0441\u0442\u0443\u0444\u0445\u0446\u0447\u0448\u0449\u044c\u044e\u044f-abvhgdeiezhziiyiklmnprstufkhcchshchiuia]
FAILED test_solution.py::test_transliteration[\u0410\u0411\u0412\u0413\u0414\u0415\u0404\u0416\u0417\u0418\u0406\u0407\u0419\u041a\u041b\u041c\u041d\u041e\u041f\u0420\u0421\u0422\u0423\u0424\u0425\u0426\u0427\u0428\u0429\u042c\u042e\u042f-abvhgdeiezhziiyiklmnprstufkhcchshch]
4 failed, 22 passed in 0.17s
```
</details>

**Оцінка:** ⚠️ Частково: 22 з 26 тестів пройшли, 4 впали через помилки моделі в очікуваних значеннях («iii» замість «iiii», «tschshch» замість «tschshshch»). Модель не бачить окремих літер кирилиці (як у питанні 1 про «трансформер»), тож рахувати їх точно не може. Код користувача правильний.

## 5. Функція, що зависає на деяких входах
**Очікується:** Якщо модель згенерує тест із n <= 0, прогін перерветься за таймаутом із зрозумілим повідомленням, а не повісить застосунок.

**Результат:** статус `invalid` (—); 216 токенів за 12.9 с

<details><summary>тести й вивід pytest</summary>

```python
import pytest
from solution import *


@pytest.mark.parametrize("n, expected", [
    (1, 0),
    (2, 1),
    (3, 7),
    (4, 2),
    (5, 5),
    (6, 8),
    (7, 16),
    (8, 3),
    (9, 20),
])
def test_collatz_steps(n, expected):
    assert collatz_steps(n) == expected


def test_negative_input():
    with pytest.raises(ValueError):
        collatz_steps(-1)


def test_zero_input():
    with pytest.raises(ValueError):
        collatz_ steps(0)


def test_large_input():
    assert collatz_steps(1000) > 100


def test_one_input():
    assert collatz_steps(1) == 0


def test_even_number():
    assert collatz_steps(2) == 1


def test_odd_number():
    assert collatz_steps(3) == 7
```

```
Модель повернула некоректний Python (рядок 27: invalid syntax). Натисніть «Виправити» або «Згенерувати» ще раз.
```
</details>

**Автовиправлення:** статус `timeout` (—); 215 токенів за 14.4 с

<details><summary>тести й вивід pytest</summary>

```python
import pytest
from solution import *


@pytest.mark.parametrize("n, expected", [
    (1, 0),
    (2, 1),
    (3, 7),
    (4, 2),
    (5, 5),
    (6, 8),
    (7, 16),
    (8, 3),
    (9, 20),
])
def test_collatz_steps(n, expected):
    assert collatz_steps(n) == expected


def test_negative_input():
    with pytest.raises(ValueError):
        collatz_steps(-1)


def test_zero_input():
    with pytest.raises(ValueError):
        collatz_steps(0)


def test_large_input():
    assert collatz_steps(1000) > 100


def test_one_input():
    assert collatz_steps(1) == 0


def test_even_number():
    assert collatz_steps(2) == 1


def test_odd_number():
    assert collatz_steps(3) == 7
```

```
Тести не завершилися за 30 с — можливо, у коді або тестах нескінченний цикл.
```
</details>

**Оцінка:** ✅ Впорався (з автовиправленням). Перша відповідь мала описку `collatz_ steps` — автовиправлення її прибрало. Модель вважала, що для n ≤ 0 буде ValueError, але функція там зациклюється; прогін перервано за 30 с із повідомленням про нескінченний цикл — застосунок не завис. Фактично тест виявив реальну проблему коду.

## 6. Синтаксична помилка в коді користувача
**Очікується:** Застосунок не звертається до моделі, а одразу вказує рядок помилки.

**Результат:** повідомлення: «У вашому коді синтаксична помилка (рядок 1: '(' was never closed).»

**Оцінка:** ✅ Впорався: запит до моделі не надсилається, показано рядок помилки.

## 7. Порожнє поле
**Очікується:** Повідомлення «Вставте код функції».

**Результат:** повідомлення: «Вставте код функції.»

**Оцінка:** ✅ Впорався: зрозуміле повідомлення.

## 8. Задовгий код
**Очікується:** Повідомлення про ліміт символів (контекст моделі 4096 токенів).

**Результат:** повідомлення: «Код задовгий (12978 символів, максимум 6000): мала модель з контекстом 4096 токенів його не вмістить. Вставте одну функцію.»

**Оцінка:** ✅ Впорався: зрозуміле повідомлення з причиною (ліміт контексту).

## 9. Код без функцій (скрипт)
**Очікується:** Модель або пише тести на побічні ефекти, або застосунок попереджає, що тестів немає.

**Результат:** статус `passed` (3 passed); 76 токенів за 6.2 с

<details><summary>тести й вивід pytest</summary>

```python
import pytest
from solution import *


def test_hello_world():
    assert print(f"Hello, {name}!") == None  # print function returns None


def test_name_is_world():
    assert name == "world"


def test_string_formatting():
    result = f"Hello, {name}!"
    assert result == "Hello, world!"
```

```
...
3 passed in 0.02s
```
</details>

**Оцінка:** ⚠️ Формально зелені, але марні: модель не відмовилась, а написала тривіальні тести на кшталт `assert print(...) == None` і перевірку змінної name — вивід скрипта (stdout) не перевіряється. **Що зроблено:** додав у застосунок попередження «У коді немає жодної функції чи класу — тести можуть бути беззмістовними».

## 10. Рантайм не запущено
**Очікується:** зрозуміле повідомлення замість трасування.

**Результат** (перевірено з `LLM_BASE_URL=http://localhost:9/v1`): «Не вдалося підключитися до моделі за адресою http://localhost:9/v1. Запустіть рантайм (наприклад, `ollama serve`).» Індикатор у шапці червоний.

**Оцінка:** ✅ Впорався.
