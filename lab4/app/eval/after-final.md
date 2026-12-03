# Якість генерації тестів: qwen3-4b-testforge (after-final)
temperature=0.2, max_tokens=1200, автовиправлення: True

**Підсумок:** тести запустилися в 10/10 відповідях, усі зелені в 4/10, пройшло 161/179 тестів (90%).

## is_palindrome — passed, пройшло 28/28
```python
import pytest
from solution import *


@pytest.mark.parametrize("s, expected", [
    ("", True),
    ("a", True),
    ("A", True),
    ("a", True),
    ("Abba", True),
    ("Racecar", True),
    ("A man, a plan, a canal: Panama", True),
    ("Was it a car or a cat I saw?", True),
    ("Madam", True),
    ("No 'x' in Nixon", True),
    ("12321", True),
    ("12345", False),
    ("abc", False),
    ("Abc", False),
    ("Aba", True),
    ("Abba", True),
    ("Abcdef", False),
    ("", True),
    ("aA", True),
    ("aBb", False),
    ("123210", False),
    ("123210", False),
])


def test_palindrome_basic(s, expected):
    assert is_palindrome(s) is expected


def test_palindrome_with_spaces_and_punctuation():
    assert is_palindrome("A man, a plan, a canal: Panama") is True


def test_palindrome_with_mixed_case():
    assert is_palindrome("Racecar") is True


def test_palindrome_with_non_alphanumeric():
    assert is_palindrome("Was it a car or a cat I saw?") is True


def test_palindrome_with_numbers():
    assert is_palindrome("12321") is True
    assert is_palindrome("12345") is False


def test_palindrome_with_single_character():
    assert is_palindrome("a") is True
    assert is_palindrome("A") is True


def test_palindrome_with_empty_string():
    assert is_palindrome("") is True
```
<details><summary>вивід pytest</summary>

```
............................
28 passed in 0.07s
```
</details>

## fizzbuzz — passed, пройшло 15/15
```python
import pytest
from solution import fizzbuzz


@pytest.mark.parametrize("n, expected", [
    (1, "1"),
    (3, "Fizz"),
    (5, "Buzz"),
    (6, "Fizz"),
    (10, "Buzz"),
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


def test_edge_case_3_and_5():
    assert fizzbuzz(3) == "Fizz"
    assert fizzbuzz(5) == "Buzz"
```
<details><summary>вивід pytest</summary>

```
...............
15 passed in 0.05s
```
</details>

## word_count — failed, пройшло 15/16
```python
import pytest
from solution import *


@pytest.mark.parametrize("text, expected", [
    ("Hello world!", {"hello": 1, "world": 1}),
    ("Hello, world? How are you!", {"hello": 1, "world": 1, "how": 1, "are": 1, "you": 1}),
    ("Hello hello!", {"hello": 2}),
    ("", {}),
    ("Hello, world. How are you? I am fine!", {"hello": 1, "world": 1, "how": 1, "are": 1, "you":  1, "i": 1, "am": 1, "fine": 1}),
    ("One, two, three, one!", {"one": 2, "two": 1, "three": 1}),
    ("a . b ! c ?", {"a": 1, "b": 1, "c": 1}),
    ("Aaa, Bbb, Ccc!", {"aaa": 1, "bbb": 1, "ccc": 1}),
    ("123", {}),
    ("  multiple   spaces  between  words  ", {"multiple": 1, "spaces": 1, "between": 1, "words": 1}),
    ("Hello HELLO hello", {"hello": 3}),
])


def test_word_count(text, expected):
    assert word_count(text) == expected


def test_empty_string():
    assert word_count("") == {}


def test_all_punctuation():
    assert word_count(".,!?") == {}


def test_single_word():
    assert word_count("Hello") == {"hello": 1}


def test_no_words():
    assert word_count("   .   !   ?   ") == {}


def test_case_insensitive():
    assert word_count("Hello, HELLO, hello!") == {"hello": 3}
```
<details><summary>вивід pytest</summary>

```
........F.......
================================== FAILURES ===================================
_______________________ test_word_count[123-expected8] ________________________
test_solution.py:21: in test_word_count
    assert word_count(text) == expected
E   AssertionError: assert {'123': 1} == {}
E     
E     Left contains 1 more item:
E     {'123': 1}
E     Use -v to get more diff
=========================== short test summary info ===========================
FAILED test_solution.py::test_word_count[123-expected8] - AssertionError: ass...
1 failed, 15 passed in 0.15s
```
</details>

## flatten — passed, пройшло 15/15
```python
import pytest
from solution import *


@pytest.mark.parametrize("items, expected", [
    ([1, 2, 3], [1, 2, 3]),
    ([1, [2]], [1, 2]),
    ([1, [2, [3]]], [1, 2, 3]),
    ([1, [2, [3, [4]]]], [1, 2, 3, 4]),
    ([], []),
    ([1], [1]),
    ([[1]], [1]),
    ([[1, [2]], [3]], [1, 2, 3]),
    ([1, [2, [3, [4, [5]]]]], [1, 2, 3,  4, 5]),
])


def test_flatten_basic_cases(items, expected):
    assert flatten(items) == expected


def test_flatten_with_nested_lists_of_different_depths():
    assert flatten([1, [2, [3, [4]]]]) == [1, 2, 3, 4]


def test_flatten_empty_list():
    assert flatten([]) == []


def test_flatten_mixed_types():
    assert flatten([1, [2, 3], 4]) == [1, 2, 3, 4]


def test_flatten_with_non_list_items():
    assert flatten([1, "a", [2, "b"]]) == [1, "a", 2, "b"]


def test_flatten_single_element_list():
    assert flatten([[1]]) == [1]


def test_flatten_deeply_nested():
    assert flatten([1, [2, [3, [4, [5]]]]]) == [1, 2, 3, 4, 5]
```
<details><summary>вивід pytest</summary>

```
...............
15 passed in 0.05s
```
</details>

## chunk — failed, пройшло 11/12
```python
import pytest
from solution import *


@pytest.mark.parametrize("seq, size, expected", [
    ([1, 2, 3, 4, 5], 2, [[1, 2], [3, 4], [5]]),
    ([1, 2, 3, 4, 5, 6], 3, [[1, 2, 3], [4, 5, 6]]),
    ([1, 2], 1, [[1], [2]]),
    ([1], 1, [[1]]),
    ([], 1, []),
    (list(range(1, 10)), 4, [[1, 2, 3, 4], [5, 6, 7,  8], [9]]),
])
def test_chunk_basic_cases(seq, size, expected):
    assert chunk(seq, size) == expected


def test_negative_size():
    with pytest.raises(ValueError, match="size must be positive"):
        chunk([1, 2, 3], -1)


def test_zero_size():
    with pytest.raises(ValueError, match="size must be positive"):
        chunk([1, 2, 3], 0)


def test_empty_sequence():
    assert chunk([], 5) == []


def test_single_element():
    assert chunk([42], 1) == [[42]]


def test_large_size_greater_than_length():
    assert chunk([1, 2], 10) == [[1, 2]]


def test_non_list_input():
    with pytest.raises(TypeError):
        chunk("abc", 2)
```
<details><summary>вивід pytest</summary>

```
...........F
================================== FAILURES ===================================
_____________________________ test_non_list_input _____________________________
test_solution.py:40: in test_non_list_input
    with pytest.raises(TypeError):
         ^^^^^^^^^^^^^^^^^^^^^^^^
E   Failed: DID NOT RAISE TypeError
=========================== short test summary info ===========================
FAILED test_solution.py::test_non_list_input - Failed: DID NOT RAISE TypeError
1 failed, 11 passed in 0.15s
```
</details>

## parse_duration — failed, пройшло 11/17
```python
import pytest
from solution import *


@pytest.mark.parametrize("text, expected", [
    ("1h 30m 15s", 3015),
    ("30m 15s", 1950),
    ("1h", 3600),
    ("15s", 15),
    ("2h 30m", 9000),
    ("0h 0m 0s", 0),
    ("10m", 600),
    ("5s", 5),
    ("1h 0m 0s", 3600),
    ("0h 0m 15s", 15),
    ("3h 30m 30s", 12930),
])


def test_parse_duration_valid_inputs(text, expected):
    assert parse_duration(text) == expected


def test_parse_duration_empty():
    with pytest.raises(ValueError, match="cannot parse duration"):
        parse_duration("")


def test_parse_duration_no_units():
    with pytest.raises(ValueError, match="cannot parse duration"):
        parse_duration("123")


def test_parse_duration_invalid_unit():
    with pytest.raises(ValueError, match="cannot parse duration"):
        parse_duration("1h 30min")


def test_parse_duration_mixed_case():
    assert parse_duration("1H 30M 15s") == 3015


def test_parse_duration_with_extra_spaces():
    assert parse_duration("1 h 30 m 15 s") == 3015


def test_parse_duration_with_zero_values():
    assert parse_duration("0h 0m 0s") == 0
```
<details><summary>вивід pytest</summary>

```
FF........F..FFF.
================================== FAILURES ===================================
______________ test_parse_duration_valid_inputs[1h 30m 15s-3015] ______________
test_solution.py:21: in test_parse_duration_valid_inputs
    assert parse_duration(text) == expected
E   AssertionError: assert 5415 == 3015
E    +  where 5415 = parse_duration('1h 30m 15s')
_______________ test_parse_duration_valid_inputs[30m 15s-1950] ________________
test_solution.py:21: in test_parse_duration_valid_inputs
    assert parse_duration(text) == expected
E   AssertionError: assert 1815 == 1950
E    +  where 1815 = parse_duration('30m 15s')
_____________ test_parse_duration_valid_inputs[3h 30m 30s-12930] ______________
test_solution.py:21: in test_parse_duration_valid_inputs
    assert parse_duration(text) == expected
E   AssertionError: assert 12630 == 12930
E    +  where 12630 = parse_duration('3h 30m 30s')
______________________ test_parse_duration_invalid_unit _______________________
test_solution.py:35: in test_parse_duration_invalid_unit
    with pytest.raises(ValueError, match="cannot parse duration"):
         ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
E   Failed: DID NOT RAISE ValueError
_______________________ test_parse_duration_mixed_case ________________________
test_solution.py:40: in test_parse_duration_mixed_case
    assert parse_duration("1H 30M 15s") == 3015
E   AssertionError: assert 5415 == 3015
E    +  where 5415 = parse_duration('1H 30M 15s')
____________________ test_parse_duration_with_extra_spaces ____________________
test_solution.py:44: in test_parse_duration_with_extra_spaces
    assert parse_duration("1 h 30 m 15 s") == 3015
E   AssertionError: assert 5415 == 3015
E    +  where 5415 = parse_duration('1 h 30 m 15 s')
=========================== short test summary info ===========================
FAILED test_solution.py::test_parse_duration_valid_inputs[1h 30m 15s-3015] - ...
FAILED test_solution.py::test_parse_duration_valid_inputs[30m 15s-1950] - Ass...
FAILED test_solution.py::test_parse_duration_valid_inputs[3h 30m 30s-12930]
FAILED test_solution.py::test_parse_duration_invalid_unit - Failed: DID NOT R...
FAILED test_solution.py::test_parse_duration_mixed_case - AssertionError: ass...
FAILED test_solution.py::test_parse_duration_with_extra_spaces - AssertionErr...
6 failed, 11 passed in 0.17s
```
</details>

## roman_to_int — failed, пройшло 29/33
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
    ("XII", 12),
    ("XL", 40),
    ("XC", 90),
    ("CD", 400),
    ("CM", 900),
    ("MMXXI", 2021),
    ("MCMXC", 1990),
    ("MMMDCCCLXXXVIII", 3888),
    ("III", 3),
    ("IV", 4),
    ("IX", 9),
    ("LV", 55),
    ("LX", 60),
    ("XC", 90),
    ("XCIX", 99),
    ("CXL", 140),
    ("CDL", 450),
    ("CM", 900),
    ("M", 1000),
])
def test_roman_to_int_valid(s, expected):
    assert roman_to_int(s) == expected


def test_empty_string():
    with pytest.raises(ValueError):
        roman_to_int("")


def test_invalid_characters():
    with pytest.raises(ValueError):
        roman_to_int("IIA")


def test_single_invalid():
    with pytest.raises(ValueError):
        roman_to_int("Z")


def test_mixed_case():
    with pytest.raises(ValueError):
        roman_to_int("i")


def test_non_string_input():
    with pytest.raises(TypeError):
        roman_to_int(123)


def test_long_valid_roman():
    assert roman_to_int("MMMCMXCIX") == 3999
```
<details><summary>вивід pytest</summary>

```
...........................FFFF..
================================== FAILURES ===================================
______________________________ test_empty_string ______________________________
test_solution.py:39: in test_empty_string
    with pytest.raises(ValueError):
         ^^^^^^^^^^^^^^^^^^^^^^^^^
E   Failed: DID NOT RAISE ValueError
___________________________ test_invalid_characters ___________________________
test_solution.py:45: in test_invalid_characters
    roman_to_int("IIA")
solution.py:6: in roman_to_int
    if i + 1 < len(s) and values[s[i + 1]] > v:
                          ^^^^^^^^^^^^^^^^
E   KeyError: 'A'
_____________________________ test_single_invalid _____________________________
test_solution.py:50: in test_single_invalid
    roman_to_int("Z")
solution.py:5: in roman_to_int
    v = values[ch]
        ^^^^^^^^^^
E   KeyError: 'Z'
_______________________________ test_mixed_case _______________________________
test_solution.py:55: in test_mixed_case
    roman_to_int("i")
solution.py:5: in roman_to_int
    v = values[ch]
        ^^^^^^^^^^
E   KeyError: 'i'
=========================== short test summary info ===========================
FAILED test_solution.py::test_empty_string - Failed: DID NOT RAISE ValueError
FAILED test_solution.py::test_invalid_characters - KeyError: 'A'
FAILED test_solution.py::test_single_invalid - KeyError: 'Z'
FAILED test_solution.py::test_mixed_case - KeyError: 'i'
4 failed, 29 passed in 0.18s
```
</details>

## is_valid_email — перша спроба: broken
<details><summary>тести й помилка</summary>

```python
import pytest
from solution import *


@pytest.mark.parametrize("email, expected", [
    ("user@example.com", True),
    ("test.name+tag@domain.co.uk", True),
    ("a.b.c@sub.domain.org", True),
    ("user@domain", True),
    ("user@.com", False),
    ("@domain.com", False),
    ("user@", False),
    ("user@domain.", False),
    ("", False),
    ("  user@domain.com  ", False),
    ("user@domain..com", False),
    ("user@domain.com.", False),
    ("user@domain.com ", False),
    ("user@domain.com-", False),
    ("user@domain.com-", False),
    ("user@domain.com", True),
    ("user@domain", True),
    ("user@domain.com", True),
    ("user@domain.com", True),
    ("user@domain.com", True),
])


def test_valid_email():
    for email, expected in email, expected:
        result = is_valid_email(email)
        assert result is expected


def test_empty_string():
    assert is_valid_email("") is False


def test_whitespace():
    assert is_valid_email(" user@domain.com ") is False


def test_trailing_dot():
    assert is_valid_email("user@domain.com.") is False


def test_double_dot_in_domain():
    assert is_valid_email("user@domain..com") is False


def test_no_at_symbol():
    assert is_valid_email("user@domain.com") is False
```

```
=================================== ERRORS ====================================
______________________ ERROR collecting test_solution.py ______________________
In test_solution.py::test_valid_email: function uses no argument 'email'
=========================== short test summary info ===========================
ERROR test_solution.py - Failed: In test_solution.py::test_valid_email: funct...
!!!!!!!!!!!!!!!!!!! Interrupted: 1 error during collection !!!!!!!!!!!!!!!!!!!!
1 error in 0.20s
```
</details>

## is_valid_email — failed+fix, пройшло 15/20
```python
import pytest
import re

def is_valid_email(address: str) -> bool:
    """Спрощена перевірка: локальна частина, @, домен з крапкою, без пробілів."""
    return re.fullmatch(r"[\w.+-]+@[\w-]+(\.[\w-]+)+", address) is not None


@pytest.mark.parametrize("email, expected", [
    ("user@example.com", True),
    ("test.name+tag@domain.co.uk", True),
    ("a.b.c@sub.domain.org", True),
    ("user@domain", True),
    ("user@domain.com", True),
    ("@domain.com", False),
    ("user@", False),
    ("user@domain.", False),
    ("", False),
    ("  user@domain.com  ", False),
    ("user@domain..com", False),
    ("user@domain.com.", False),
    ("user@domain.com ", False),
    ("user@domain.com-", False),
    ("user@domain.com-", False),
])


def test_valid_email(email, expected):
    result = is_valid_email(email)
    assert result is expected


def test_empty_string():
    assert is_valid_email("") is False


def test_whitespace():
    assert is_valid_emaill(" user@domain.com ") is False


def test_trailing_dot():
    assert is_valid_email("user@domain.com.") is False


def test_double_dot_in_domain():
    assert is_valid_email("user@domain..com") is False


def test_no_at_symbol():
    assert is_valid_email("user@domain.com") is False
```
<details><summary>вивід pytest</summary>

```
...F.........FF.F..F
================================== FAILURES ===================================
_____________________ test_valid_email[user@domain-True] ______________________
test_solution.py:30: in test_valid_email
    assert result is expected
E   assert False is True
__________________ test_valid_email[user@domain.com--False0] __________________
test_solution.py:30: in test_valid_email
    assert result is expected
E   assert True is False
__________________ test_valid_email[user@domain.com--False1] __________________
test_solution.py:30: in test_valid_email
    assert result is expected
E   assert True is False
_______________________________ test_whitespace _______________________________
test_solution.py:38: in test_whitespace
    assert is_valid_emaill(" user@domain.com ") is False
           ^^^^^^^^^^^^^^^
E   NameError: name 'is_valid_emaill' is not defined
______________________________ test_no_at_symbol ______________________________
test_solution.py:50: in test_no_at_symbol
    assert is_valid_email("user@domain.com") is False
E   AssertionError: assert True is False
E    +  where True = is_valid_email('user@domain.com')
=========================== short test summary info ===========================
FAILED test_solution.py::test_valid_email[user@domain-True] - assert False is...
FAILED test_solution.py::test_valid_email[user@domain.com--False0] - assert T...
FAILED test_solution.py::test_valid_email[user@domain.com--False1] - assert T...
FAILED test_solution.py::test_whitespace - NameError: name 'is_valid_emaill' ...
FAILED test_solution.py::test_no_at_symbol - AssertionError: assert True is F...
5 failed, 15 passed in 0.16s
```
</details>

## moving_average — passed, пройшло 11/11
```python
import pytest
from solution import *


@pytest.mark.parametrize("values, window, expected", [
    ([1, 2, 3, 4, 5], 2, [1.5, 2.5, 3.5, 4.5]),
    ([10, 20, 30], 1, [10.0, 20.0, 30.0]),
    ([1, 2, 3, 4], 3, [2.0, 3.0]),
    ([5], 1, [5.0]),
    ([1, 2, 3, 4, 5], 4, [2.5, 3.5]),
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


def test_window_one():
    assert moving_average([10, 5, 20], 1) == [10.0, 5.0, 20.0]


def test_empty_list():
    assert moving_average([], 2) == []


def test_negative_window():
    with pytest.raises(ValueError, match="window must be positive"):
        moving_average([1, 2], -1)
```
<details><summary>вивід pytest</summary>

```
...........
11 passed in 0.05s
```
</details>

## BankAccount — перша спроба: invalid
<details><summary>тести й помилка</summary>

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
    ("Alice", 100.0, 50.0),
    ("Bob", 0.0, 100.0),
])
def test_withdraw_positive_amount(owner, balance, amount):
    account = BankAccount(owner, balance)
    result = account.withdraw(amount)
    assert result == balance - amount


@pytest.mark.parametrize("owner, balance, amount", [
    ("Alice", 100.0, 150.0),
    ("Bob", 50.0, 100.0),
])
def test_withdraw_insufficient_funds(owner, balance, amount):
    account = BankAccount(owner, balance)
    with pytest.raises(ValueError, match="insufficient funds"):
        account.withdraw(amount)


def test_initial_balance_negative():
    with pytest.raises(ValueError, match="initial balance cannot be negative"):
        BankAccount("Alice", -10.0)


def test_deposit_zero_or_negative():
    account = BankAccount("Alice", 100.0)
    with pytest.raises(ValueError, match="deposit must be positive"):
        account.deposit(0.0)
    with pytest.raises(ValueError, match="deposit must be positive"):
        account.deposit(-1.0)


def test_withdraw_zero_or_negative():
    account = Bank_100.0)
    with pytest.raises(ValueError, match="withdrawal must be positive"):
        account.withdraw(0.0)
    with pytest.raises(ValueError, match="withdrawal must be positive"):
        account.withdraw(-1.0)


def test_owner_is_string():
    account = BankAccount("Alice", 100.0)
    assert account.owner == "Alice"


def test_balance_is_float():
    account = BankAccount("Alice", 100.0)
    assert isinstance(account.balance, float)
```

```
Модель повернула некоректний Python (рядок 50: unmatched ')'). Натисніть «Виправити» або «Згенерувати» ще раз.
```
</details>

## BankAccount — failed+fix, пройшло 11/12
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
    ("Alice", 100.0, 50.0),
    ("Bob", 0.0, 100.0),
])
def test_withdraw_positive_amount(owner, balance, amount):
    account = BankAccount(owner, balance)
    result = account.withdraw(amount)
    assert result == balance - amount


@pytest.mark.parametrize("owner, balance, amount", [
    ("Alice", 100.0, 150.0),
    ("Bob", 50.0, 100.0),
])
def test_withdraw_insufficient_funds(owner, balance, amount):
    account = BankAccount(owner, balance)
    with pytest.raises(ValueError, match="insufficient funds"):
        account.withdraw(amount)


def test_initial_balance_negative():
    with pytest.raises(ValueError, match="initial balance cannot be negative"):
        BankAccount("Alice", -10.0)


def test_deposit_zero_or_negative():
    account = BankAccount("Alice", 100.0)
    with pytest.raises(ValueError, match="deposit must be positive"):
        account.deposit(0.0)
    with pytest.raises(ValueError, match="deposit must be positive"):
        account.deposit(-1.0)


def test_withdraw_zero_or_negative():
    account = BankAccount("Alice", 100.0)
    with pytest.raises(ValueError, match="withdrawal must be positive"):
        account.withdraw(0.0)
    with pytest.raises(ValueError, match="withdrawal must be positive"):
        account.withdraw(-1.0)


def test_owner_is_string():
    account = BankAccount("Alice", 100.0)
    assert account.owner == "Alice"


def test_balance_is_float():
    account = BankAccount("Alice", 100.0)
    assert isinstance(account.balance, float)
```
<details><summary>вивід pytest</summary>

```
....F.......
================================== FAILURES ===================================
________________ test_withdraw_positive_amount[Bob-0.0-100.0] _________________
test_solution.py:22: in test_withdraw_positive_amount
    result = account.withdraw(amount)
             ^^^^^^^^^^^^^^^^^^^^^^^^
solution.py:18: in withdraw
    raise ValueError("insufficient funds")
E   ValueError: insufficient funds
=========================== short test summary info ===========================
FAILED test_solution.py::test_withdraw_positive_amount[Bob-0.0-100.0] - Value...
1 failed, 11 passed in 0.15s
```
</details>
