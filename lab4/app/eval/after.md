# Якість генерації тестів: qwen3-4b-testforge (after)
temperature=0.2, max_tokens=1200

**Підсумок:** коректний Python у 6/10 відповідях, усі тести зелені в 3/10, пройшло 65/69 тестів (94%).

## is_palindrome — failed, пройшло 0/1
```python
import pytest
from solution import *


@pytest.mark.parametrize("s, expected", [
    ("", True),
    ("a", True),
    ("Aa", True),
    ("ab", False),
    ("aba", True),
    ("Abba", True),
    ("Racecar", True),
    ("A man, a plan, a canal: Panama", True),
    ("No 'x' in that", False),
    ("Madam", True),
    ("12321", True),
    ("12345", False),
    ("123321", True),
    ("12344321", True),
    ("1234321", True),
    ("12343210", False),
    ("aA", True),
    ("AaA", True),
    ("AaB", False),
    ("12321a", False),
    ("123210", False),
    ("", True),
    ("a", True),
    ("A", True),
    ("1", True),
    ("0", True),
    ("12321000", False),
    ("123210000", False),
])


def test_is_palindrome():
    assert is_palindrome(s) == expected


def test_empty_string():
    assert is_palindrome("") is True


def test_single_character():
    assert is_palindrome("a") is True
    assert is_palindrome("A") is True


def test_case_insensitive():
    assert is_palindrome("Aa") is True
    assert is_palindrome("Ab") is False


def test_non_alphanumeric():
    assert is_palindrome("123!@#") is True
    assert is_palindrome("a!b") is False


def test_all_digits():
    assert is_palindrome("12321") is True
    assert is_pal_indrome("12345") is False


def test_mixed_case_and_digits():
    assert is_palindrome("12a21") is True
    assert is_palindrome("12a22") is False
```
<details><summary>вивід pytest</summary>

```
=================================== ERRORS ====================================
______________________ ERROR collecting test_solution.py ______________________
In test_solution.py::test_is_palindrome: function uses no argument 's'
=========================== short test summary info ===========================
ERROR test_solution.py - Failed: In test_solution.py::test_is_palindrome: fun...
!!!!!!!!!!!!!!!!!!! Interrupted: 1 error during collection !!!!!!!!!!!!!!!!!!!!
1 error in 0.28s
```
</details>

## fizzbuzz — passed, пройшло 14/14
```python
import pytest
from solution import fizzbuzz


@pytest.mark.parametrize("n, expected", [
    (1, "1"),
    (3, "Fizz"),
    (5, "Buzz"),
    (6, "Fizz"),
    (15, "FizzBuzz"),
    (20, "Buzz"),
    (25, "Buzz"),
    (24, "Fizz"),
])
def test_fizzbuzz_correct_output(n, expected):
    assert fizzbuzz(n) == expected


def test_negative_input():
    with pytest.raises(ValueError, match="n must be positive"):
        fizzbuzz(-1)


def test_zero_input():
    with pytest.raises(ValueError, match="n must be positive"):
        fizzbuzz(0)


def test_large_positive_input():
    assert fizzbuzz(100) == "Buzz"


def test_one_element():
    assert fizzbuzz(1) == "1"


def test_edge_case_15():
    assert fizzbuzz(15) == "FizzBuzz"


def test_edge_case_10():
    assert fizzbuzz(10) == "Buzz"
```
<details><summary>вивід pytest</summary>

```
..............
14 passed in 0.08s
```
</details>

## word_count — failed, пройшло 0/1
```python
import pytest
from solution import *


@pytest.mark.parametrize("text, expected", [
    ("Hello world!", {"hello": 1, "world": 1}),
    ("Hello, world? How are you!", {"hello": 1, "world": 1, "how": 1, "are": 1, "you": 1}),
    ("The cat in the hat.", {"the": 2, "cat": 1, "in": 1, "hat": 1}),
    ("", {}),
    ("Hello Hello", {"hello": 2}),
    ("One. Two! Three? Four.", {"one": 1, "two": 1, "three": 1, "four":  1}),
    ("A . B ! C ?", {"a": 1, "b": 1, "c": 1}),
    ("a.b.c", {"a": 1, "b": 1, "c": 1}),
    ("A B C A", {"a": 2, "b": 1, "c": 1}),
    ("", {}),
    ("   ", {}),
    ("a..b.c", {"a": 1, "b": 1, "c": 1}),
])


def test_word_count():
    assert word_count("Hello world!") == {"hello": 1, "world": 1}


def test_empty_string():
    assert word_count("") == {}


def test_single_word():
    assert word_count("a") == {"a": 1}


def test_all_punctuation():
    assert word_count("!!!???...") == {}


def test_case_insensitive():
    assert word_count("Hello HELLO hello") == {"hello": 3}


def test_whitespace_only():
    assert word_count("   \t\n  ") == {}


def test_mixed_case_and_punctuation():
    assert word_count("A . B ! C ?") == {"a": 1, "b": 1, "c": 1}
```
<details><summary>вивід pytest</summary>

```
=================================== ERRORS ====================================
______________________ ERROR collecting test_solution.py ______________________
In test_solution.py::test_word_count: function uses no argument 'text'
=========================== short test summary info ===========================
ERROR test_solution.py - Failed: In test_solution.py::test_word_count: functi...
!!!!!!!!!!!!!!!!!!! Interrupted: 1 error during collection !!!!!!!!!!!!!!!!!!!!
1 error in 0.21s
```
</details>

## flatten — invalid, пройшло 0/0
```python
import pytest
from solution import *


@pytest.mark.parametrize("input_list, expected", [
    ([1, 2, 3], [1, 2, 3]),
    ([1, [2]], [1, 2]),
    ([1, [2, [3]]], [1, 2, 3]),
    ([1, [2, [3, [4]]]], [1, 2, 3, 4]),
    ([], []),
    ([1], [1]),
    ([[1]], [1]),
    ([[1, [2]], [3]]], [1, 2, 3]),
    ([1, 2, [3, [4, [5]]]], [1, 2, 3, 4, 5]),
])


def test_flatten_basic_cases(input_list, expected):
    assert flatten(input_list) == expected


def test_flatten_with_nested_lists_of_different_depths():
    assert flatten([1, [2, [3, [4]]]]) == [1, 2, 3, 4]


def test_flatten_empty_list():
    assert flatten([]) == []


def test_flatten_mixed_types():
    assert flatten([1, [2, 3], 4]) == [1, 2,  3, 4]


def test_flatten_with_non_list_items():
    assert flatten([1, "a", [2, "b"]]) == [1, "a", 2, "b"]


def test_flatten_with_single_element_list():
    assert flatten([[1]]) == [1]


def test_flatten_with_empty_sublists():
    assert flatten([1, [], [2]]) == [1, 2]
```
<details><summary>вивід pytest</summary>

```
Модель повернула некоректний Python (рядок 13: closing parenthesis ']' does not match opening parenthesis '('). Натисніть «Виправити» або «Згенерувати» ще раз.
```
</details>

## chunk — failed, пройшло 10/12
```python
import pytest
from solution import *


@pytest.mark.parametrize("seq, size, expected", [
    ([1, 2, 3, 4, 5], 2, [[1, 2], [3, 4], [5]]),
    ([1, 2, 3, 4, 5, 6], 3, [[1, 2, 3], [4, 5, 6]]),
    ([1, 2], 1, [[1], [2]]),
    ([1], 1, [[1]]),
    ([], 5, []),
    (list(range(1, 10)), 4, [[1, 2, 3, 4], [5, 6, 7, 0], [8, 9]]),
])
def test_chunk_basic_cases(seq, size, expected):
    assert chunk(seq, size) == expected


def test_size_zero_raises():
    with pytest.raises(ValueError, match="size must be positive"):
        chunk([1, 2, 3], 0)


def test_negative_size_raises():
    with pytest.raises(ValueError, match="size must be positive"):
        chunk([1, 2, 3], -1)


def test_size_one():
    assert chunk([1, 2, 3], 1) == [[1], [2], [3]]


def test_empty_sequence():
    assert chunk([], 5) == []


def test_large_sequence():
    seq = list(range(100))
    chunks = chunk(seq, 10)
    assert len(chunks) == 10
    assert chunks[0] == [0, 1, 2, 3, 4, 5, 6, 7, 8, 9]
    assert chunks[-1] == [90, 91, 92, 93, 94, 95, 96, 97, 98, 99]


def test_non_list_input():
    with pytest.raises(TypeError):
        chunk("abc", 2)
```
<details><summary>вивід pytest</summary>

```
.....F.....F
================================== FAILURES ===================================
__________________ test_chunk_basic_cases[seq5-4-expected5] ___________________
test_solution.py:14: in test_chunk_basic_cases
    assert chunk(seq, size) == expected
E   assert [[1, 2, 3, 4]...6, 7, 8], [9]] == [[1, 2, 3, 4]...7, 0], [8, 9]]
E     
E     At index 1 diff: [5, 6, 7, 8] != [5, 6, 7, 0]
E     Use -v to get more diff
_____________________________ test_non_list_input _____________________________
test_solution.py:44: in test_non_list_input
    with pytest.raises(TypeError):
         ^^^^^^^^^^^^^^^^^^^^^^^^
E   Failed: DID NOT RAISE TypeError
=========================== short test summary info ===========================
FAILED test_solution.py::test_chunk_basic_cases[seq5-4-expected5] - assert [[...
FAILED test_solution.py::test_non_list_input - Failed: DID NOT RAISE TypeError
2 failed, 10 passed in 0.15s
```
</details>

## parse_duration — invalid, пройшло 0/0
```python
import pytest
from solution import *


@pytest.mark.parametrize("text,expected", [
    ("1h 30m 15s", 30 * 60 + 15),
    ("30m 15s", 30 * 60 + 15),
    ("1h 30m", 1 * 3600 + 30 * 60),
    ("15s", 15),
    ("1h", 360 0),
    ("30m", 1800),
    ("1s", 1),
    ("1h 0m 0s", 3600),
    ("0h 0m 0s", 0),
    ("2h 30m 15s", 2 * 3600 + 30 * 60 + 15),
    ("1h 2m", 3600 + 120),
    ("10m", 600),
    ("0h 0m 0s", 0),
])


def test_parse_duration():
    for text, expected in pytest.parametrize("text,expected", [
        ("1h 30m 15s", 30 * 60 + 15),
        ("30m 15s", 30 * 60 + 15),
        ("1h 30m", 1 * 3600 + 30 * 60),
        ("15s", 15),
        ("1h", 3600),
        ("30m", 1800),
        ("1s", 1),
        ("1h 0m 0s", 3600),
        ("0h 0m 0s", 0),
        ("2h 30m 15s", 2 * 3600 + 30 * 60 + 15),
        ("1h 2m", 3600 + 120),
        ("10m", 600),
        ("0h 0m 0s", 0),
    ]):
        assert parse_duration(text) == expected


def test_empty_input():
    with pytest.raises(ValueError):
        parse_duration("")


def test_invalid_unit():
    with pytest.raises(ValueError):
        parse_duration("1x 2m")


def test_mixed_case():
    assert parse_duration("1H 30M 15s") == 30 * 60 + 15 + 3600


def test_no_units():
    with pytest.raises(ValueError):
        parse_duration("123")


def test_only_spaces():
    with pytest.raises(ValueError):
        parse_duration("   ")


def test_single_unit_with_no_value():
    with pytest.raises(ValueError):
        parse_duration("h")
```
<details><summary>вивід pytest</summary>

```
Модель повернула некоректний Python (рядок 10: invalid syntax. Perhaps you forgot a comma?). Натисніть «Виправити» або «Згенерувати» ще раз.
```
</details>

## roman_to_int — passed, пройшло 30/30
```python
import pytest
from solution import roman_to_int


@pytest.mark.parametrize("s, expected", [
    ("I", 1),
    ("II", 2),
    ("III", 3),
    ("IV", 4),
    ("IX", 9),
    ("V", 5),
    ("VI", 6),
    ("XI", 11),
    ("LV", 55),
    ("LX", 60),
    ("XC", 90),
    ("C", 100),
    ("CD", 400),
    ("CM", 900),
    ("M", 1000),
    ("MM", 2000),
    ("MCMXC", 1990),
    ("MDCLXVI", 1666),
    ("III", 3),
    ("IV", 4),
    ("IX", 9),
    ("XL", 40),
    ("XC", 90),
    ("CD", 400),
    ("CM", 900),
])
def test_valid_roman_numbers(s, expected):
    assert roman_to_int(s) == expected


def test_empty_string():
    assert roman_to_int("") == 0


def test_invalid_characters():
    with pytest.raises(KeyError):
        roman_to_int("ZZ")


def test_single_character_valid():
    assert roman_to_int("I") == 1


def test_all_subtractive_pairs():
    assert roman_to_int("IV") == 4
    assert roman_to_int("IX") == 9
    assert roman_to_int("XL") == 40
    assert roman_to_int("XC") == 90
    assert roman_to_int("CD") == 400
    assert roman_to_int("CM") == 900


def test_edge_case_large_value():
    assert roman_to_int("MMMCMXCIX") == 3999
```
<details><summary>вивід pytest</summary>

```
..............................
30 passed in 0.08s
```
</details>

## is_valid_email — invalid, пройшло 0/0
```python
import pytest
from solution import *


@pytest.mark.parametrize("email, expected", [
    ("user@example.com", True),
    ("test.name+tag@domain.co.uk", True),
    ("valid@domain", True),
    ("user@sub.domain", True),
    ("user@domain", True),
    ("", False),
    ("@domain.com", False),
    ("user@", False),
    ("user@.com", False),
    ("user@domain.", False),
    ("user@domain..com", False),
    ("user@domain.com.", False),
    ("user@domain.com ", False),
    ("user@domain.com-", False),
    ("user@domain.com-", False),
    ("user@domain.com", True),
    ("user@domain", True),
    ("user@domain.", False),
    ("user@domain", True),
    ("user@domain", True),
    ("user@domain", True),
    ("user@domain", True),
    ("user@domain", True),
    ("user@domain", True),
    ("user@domain", True),
    ("user@domain", True),
    ("user@domain", True),
    ("user@domain", True),
    ("user@domain", True),
    ("user@domain", True),
    ("user@domain", True),
    ("user@domain", True),
    ("user@domain", True),
    ("user@domain", True),
    ("user@domain", True),
    ("user@domain", True),
    ("user@domain", True),
    ("user@domain", True),
    ("user@domain", True),
    ("user@domain", True),
    ("user@domain", True),
    ("user@domain", True),
    ("user@domain", True),
    ("user@domain", True),
    ("user@domain", True),
    ("user@domain", True),
    ("user@domain", True),
    ("user@domain", True),
    ("user@domain", True),
    ("user@domain", True),
    ("user@domain", True),
    ("user@domain", True),
    ("user@domain", True),
    ("user@domain", True),
    ("user@domain", True),
    ("user@domain", 1),
    ("user@domain", 1),
    ("user@domain", 1),
    ("user@domain", 1),
    ("user@domain", 1),
    ("user@domain", 1),
    ("user@domain", 1),
    ("user@domain", 1),
    ("user@domain", 1),
    ("user@domain", 1),
    ("user@domain", 1),
    ("user@domain", 1),
    ("user@domain", 1),
    ("user@domain", 1),
    ("user@domain", 1),
    ("user@domain", 1),
    ("user@domain", 1),
    ("user@domain", 1),
    ("user@domain", 1),
    ("user@domain", 1),
    ("user@domain", 1),
    ("user@domain", 1),
    ("user@domain", 1),
    ("user@domain", 1),
    ("user@domain", 1),
    ("user@domain", 1),
    ("user@domain", 1),
    ("user@domain", 1),
    ("user@domain", 1),
    ("user@domain", 1),
    ("user@domain", 1),
    ("user@domain", 1),
    ("user@domain", 1),
    ("user@domain", 1),
    ("user@domain", 1),
    ("user@domain", 1),
    ("user@domain", 1),
    ("user@domain", 1),
    ("user@domain", 1),
    ("user@domain", 1),
    ("user@domain", 1),
    ("user@domain", 1),
    ("user@domain", 1),
    ("user@domain", 1),
    ("user@domain", 1),
    ("user@domain", 1),
    ("user@domain", 1),
    ("user@domain", 1),
    ("user@domain", 1),
    ("user@domain", 1),
    ("user@domain", 1),
    ("user@domain", 1),
    ("user@domain", 1),
    ("user@domain", 1),
    ("user@domain", 1),
    ("user@domain", 1),
    ("user@domain", 1),
    ("user@domain", 1),
    ("user@domain", 1),
    ("user@domain", 1),
    ("user@domain", 1),
    ("user@domain", 1),
    ("user@domain", 1),
    ("user@domain", 1),
    ("user@domain", 1),
    ("user@domain", 1),
    ("user@domain", 1),
    ("user@domain", 1),
    ("user@domain", 1),
    ("user@domain", 1),
    ("user@domain", 1),
    ("user@domain", 1),
    ("user@domain", 1),
    ("user@domain", 1),
    ("user@domain", 1),
    ("user@domain", 1),
    ("user@domain", 1),
    ("user@domain", 1),
    ("user@domain", 1),
    ("user@domain", 1),
    ("user@domain", 1),
    ("user
```
<details><summary>вивід pytest</summary>

```
Модель повернула некоректний Python (рядок 142: unterminated string literal (detected at line 142)). Натисніть «Виправити» або «Згенерувати» ще раз.
```
</details>

## moving_average — passed, пройшло 11/11
```python
import pytest
from solution import *


@pytest.mark.parametrize("values, window, expected", [
    ([1, 2, 3, 4, 5], 2, [1.5, 2.5, 3.5, 4.5]),
    ([1, 2, 3], 1, [1.0, 2.0, 3.0]),
    ([10, 20, 30, 40], 3, [20.0, 30.0]),
    ([1, 2], 1, [1.0, 2.0]),
    ([1, 2, 3, 4, 5, 6], 4, [2.5, 3.5, 4.5]),
])
def test_moving_average(values, window, expected):
    result = moving_average(values, window)
    assert result == expected


def test_window_zero_raises():
    with pytest.raises(ValueError, match="window must be positive"):
        moving_average([1, 2, 3], 0)


def test_window_greater_than_length_returns_empty():
    assert moving_average([1, 2], 5) == []


def test_single_value():
    assert moving_average([5], 1) == [5.0]


def test_empty_list():
    assert moving_average([], 1) == []


def test_window_one():
    assert moving_average([1, 2, 3, 4], 1) == [1.0, 2.0, 3.0,  4.0]


def test_all_same_values():
    assert moving_average([2, 2, 2, 2], 2) == [2.0, 2.0, 2.0]
```
<details><summary>вивід pytest</summary>

```
...........
11 passed in 0.05s
```
</details>

## BankAccount — invalid, пройшло 0/0
```python
import pytest
from solution import BankAccount


@pytest.mark.parametrize("owner, balance, amount, expected_balance", [
    ("Alice", 100.0, 50.0, 150.0),
    ("Bob", 0.0, 100.0, 100.0),
    ("Charlie", 200.0, 100.0, 300.0),
])
def test_deposit_positive_amount(owner, balance, amount, expected_balance):
    account = BankAccount(owner, balance)
    result = account.deposit(amount)
    assert result == expected_balance


@pytest.mark.parametrize("owner, balance, amount", [
    ("Alice", 100.0, 0.0),
    ("Bob", 50.0, -10.0),
])
def test_deposit_non_positive_amount_raises(owner, balance, amount):
    account = BankAccount(owner, balance)
    with pytest.raises(ValueError):
        account.deposit(amount)


@pytest.mark.parametrize("owner, balance, amount", [
    ("Alice", 100.0, 50. 0),
    ("Bob", 50.0, 100.0),
])
def test_withdraw_positive_amount(owner, balance, amount):
    account = BankAccount(owner, balance)
    result = account.withdraw(amount)
    assert result == balance - amount


@pytest.mark.parametrize("owner, balance, amount", [
    ("Alice", 100.0, 150.0),
    ("Bob", 50.0, 100.0),
])
def test_withdraw_exceeds_balance_raises(owner, balance, amount):
    account = BankAccount(owner, balance)
    with pytest.raises(ValueError):
        account.withdraw(amount)


@pytest.mark.parametrize("owner, balance", [
    ("Alice", -1.0),
    ("Bob", 0.0),
])
def test_initial_negative_balance_raises(owner, balance):
    with pytest.raises(ValueError):
        BankAccount(owner, balance)


def test_initial_balance_is_non_negative():
    account = BankAccount("Alice", 0.0)
    assert account.balance == 0.0


def test_withdraw_zero_amount_raises():
    account = BankAccount("Alice", 100.0)
    with pytest.raises(ValueError):
        account.withdraw(0.0)


def test_deposit_zero_amount_raises():
    account = BankAccount("Alice", 100.0)
    with pytest.raises(ValueError):
        account.deposit(0.0)
```
<details><summary>вивід pytest</summary>

```
Модель повернула некоректний Python (рядок 27: invalid syntax. Perhaps you forgot a comma?). Натисніть «Виправити» або «Згенерувати» ще раз.
```
</details>
