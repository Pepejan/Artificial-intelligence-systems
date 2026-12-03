# Якість генерації тестів: qwen3-4b-testforge (after-t0)
temperature=0.0, max_tokens=1200

**Підсумок:** коректний Python у 8/10 відповідях, усі тести зелені в 2/10, пройшло 60/69 тестів (87%).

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
    ("1233210", False),
    ("aA", True),
    ("aAa", True),
    ("aAaA", False),
])


def test_palindrome():
    assert is_palindrome(s) == expected


def test_empty_string():
    assert is_palindrome("") is True


def test_single_character():
    assert is_palindrome("a") is True


def test_all_digits():
    assert is_palindrome("12321") is True
    assert is_palindrome("12345") is False


def test_mixed_case_and_digits():
    assert is_palindrome("A man, a plan, a canal: Panama") is True
    assert is_palindrome("Was it a car or a cat I saw?") is True


def test_with_punctuation_and_spaces():
    assert is_palindrome("Madam, I'm Adam") is True
    assert is_palindrome("No 'x' in that") is False
```
<details><summary>вивід pytest</summary>

```
=================================== ERRORS ====================================
______________________ ERROR collecting test_solution.py ______________________
In test_solution.py::test_palindrome: function uses no argument 's'
=========================== short test summary info ===========================
ERROR test_solution.py - Failed: In test_solution.py::test_palindrome: functi...
!!!!!!!!!!!!!!!!!!! Interrupted: 1 error during collection !!!!!!!!!!!!!!!!!!!!
1 error in 0.20s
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
14 passed in 0.03s
```
</details>

## word_count — failed, пройшло 0/1
```python
import pytest
from solution import *


@pytest.mark.parametrize("text, expected", [
    ("Hello world!", {"hello": 1, "world": 1}),
    ("Hello, world? How are you?", {"hello": 1, "world": 1, "how": 1, "are": 1, "you": 1}),
    ("a . b ! c ?", {"a": 1, "b": 1, "c": 1}),
    ("Hello Hello", {"hello": 2}),
    ("", {}),
    ("   .   !   ?   ", {}),
    ("One. Two! Three? Four.", {"one": 1, "two": 1, "three": 1, "four": 1}),
    ("A B C a b c", {"a": 2, "b": 2, "c": 2}),
    ("Hello, HELLO, hello!", {"hello": 3}),
    ("123.45! 678?", {"123": 1, "45": 1, "678": 1}),
    ("a.b.c", {"a": 1, "b": 1, "c": 1}),
])


def test_word_count():
    assert word_count(text) == expected


def test_empty_string():
    assert word_count("") == {}


def test_all_punctuation():
    assert word_count("!!!???...") == {}


def test_single_word():
    assert word_count("Hello") == {"hello": 1}


def test_case_insensitive():
    assert word_count("HeLLo, hELLo!") == {"hello": 2}


def test_no_words():
    assert word_count("   .   !   ?   ") == {}


def test_with_numbers():
    assert word_count("123.45! 678?") == {"123": 1, "45": 1, "678": 1}
```
<details><summary>вивід pytest</summary>

```
=================================== ERRORS ====================================
______________________ ERROR collecting test_solution.py ______________________
In test_solution.py::test_word_count: function uses no argument 'text'
=========================== short test summary info ===========================
ERROR test_solution.py - Failed: In test_solution.py::test_word_count: functi...
!!!!!!!!!!!!!!!!!!! Interrupted: 1 error during collection !!!!!!!!!!!!!!!!!!!!
1 error in 0.20s
```
</details>

## flatten — failed, пройшло 0/1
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
    ([[1, [2]], [3]]), [1, 2, 3]
])
def test_flatten_basic_cases(input_list, expected):
    assert flatten(input_list) == expected


def test_flatten_nested_lists():
    assert flatten([1, [2, [3, [4]]]]) == [1, 2, 3, 4]


def test_flatten_mixed_types():
    assert flatten([1, [2, 3], 4]) == [1,  tqdm, 2, 3, 4]


def test_empty_list():
    assert flatten([]) == []


def test_single_element_list():
    assert flatten([5]) == [5]


def test_only_nested_lists():
    assert flatten([[1, [2]], [3]]) == [1, 2, 3]


def test_non_list_items():
    with pytest.raises(TypeError):
        flatten([1, "a", 2])
```
<details><summary>вивід pytest</summary>

```
=================================== ERRORS ====================================
______________________ ERROR collecting test_solution.py ______________________
test_solution.py::test_flatten_basic_cases: in "parametrize" the number of names (2):
  ['input_list', 'expected']
must be equal to the number of values (3):
  [1, 2, 3]
=========================== short test summary info ===========================
ERROR test_solution.py - Failed: test_solution.py::test_flatten_basic_cases: ...
!!!!!!!!!!!!!!!!!!! Interrupted: 1 error during collection !!!!!!!!!!!!!!!!!!!!
1 error in 0.21s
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
2 failed, 10 passed in 0.14s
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
    ("1h 30m 0s", 3600 + 1800),
    ("0h 0m 1s", 1),
    ("10h", 36000),
    ("1h 1m", 3600 + 60),
    ("1h 1m 1s", 3600 + 60 + 1),
])


def test_parse_duration_valid_inputs(text, expected):
    assert parse_duration(text) == expected


def test_empty_input():
    with pytest.raises(ValueError):
        parse_duration("")


def test_invalid_unit():
    with pytest.raises(ValueError):
        parse_duration("1x 2m")


def test_mixed_case():
    assert parse_duration("1H 30M 15S") == 30 * 60 + 15 + 1 * 3600


def test_no_units():
    with pytest.raises(ValueError):
        parse_duration("123")


def test_only_spaces():
    with pytest.raises(ValueError):
        parse_duration("   ")


def test_negative_values():
    with pytest.raises(ValueError):
        parse_duration("-1h 30m")


def test_partial_match():
    assert parse_duration("1h 30m") == 3600 + 1800
```
<details><summary>вивід pytest</summary>

```
Модель повернула некоректний Python (рядок 10: invalid syntax. Perhaps you forgot a comma?). Натисніть «Виправити» або «Згенерувати» ще раз.
```
</details>

## roman_to_int — failed, пройшло 25/28
```python
import pytest
from solution import roman_to_int


@pytest.mark.parametrize("s, expected", [
    ("I", 1),
    ("II", 2),
    ("III", 3),
    ("IV", 4),
    ("IX", 9),
    ("X", 10),
    ("XI", 11),
    ("XL", 40),
    ("XC", 90),
    ("CD", 400),
    ("CM", 900),
    ("MMXXI", 2021),
    ("MCMXC", 1990),
    ("MMMDCCCLXXXVIII", 3888),
    ("III", 3),
    ("M", 1000),
    ("V", 5),
    ("L", 50),
    ("D", 500),
    ("C", 100),
    ("X", 10),
    ("I", 1),
])
def test_valid_roman_numbers(s, expected):
    assert roman_to_int(s) == expected


def test_empty_string():
    assert roman_to_int("") == 0


def test_single_character_invalid():
    with pytest.raises(ValueError):
        roman_to_int("Z")


def test_invalid_characters():
    with pytest.raises(ValueError):
        roman_to_int("IIZ")


def test_all_subtractive_cases():
    assert roman_to_int("IV") == 4
    assert roman_to_int("IX") == 9
    assert roman_to_int("XL") == 40
    assert roman_to_int("XC") == 90
    assert roman_to_int("CD") == 400
    assert roman_to_int("CM") == 900


def test_edge_case_zero():
    assert roman_to_int("I") == 1  # No zero case in valid Roman numerals


def test_all_same_character():
    assert roman_to_int("III") == 3
    assert roman_to_int("XX") == 20
    assert roman_to_int("XXX") == 30
    assert roman_2_int("CCC") == 300
    assert roman_to_int("CCC") == 300
```
<details><summary>вивід pytest</summary>

```
.......................FF..F
================================== FAILURES ===================================
________________________ test_single_character_invalid ________________________
test_solution.py:39: in test_single_character_invalid
    roman_to_int("Z")
solution.py:6: in roman_to_int
    v = values[ch]
        ^^^^^^^^^^
E   KeyError: 'Z'
___________________________ test_invalid_characters ___________________________
test_solution.py:44: in test_invalid_characters
    roman_to_int("IIZ")
solution.py:7: in roman_to_int
    if i + 1 < len(s) and values[s[i + 1]] > v:
                          ^^^^^^^^^^^^^^^^
E   KeyError: 'Z'
___________________________ test_all_same_character ___________________________
test_solution.py:64: in test_all_same_character
    assert roman_2_int("CCC") == 300
           ^^^^^^^^^^^
E   NameError: name 'roman_2_int' is not defined
=========================== short test summary info ===========================
FAILED test_solution.py::test_single_character_invalid - KeyError: 'Z'
FAILED test_solution.py::test_invalid_characters - KeyError: 'Z'
FAILED test_solution.py::test_all_same_character - NameError: name 'roman_2_i...
3 failed, 25 passed in 0.18s
```
</details>

## is_valid_email — failed, пройшло 0/1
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
    ("user@domain..com", False),
    ("user@domain", False),
    ("", False),
    ("  user@domain.com  ", False),
    ("user@domain.com ", False),
    ("user@domain.com.", False),
    ("user@domain..com", False),
    ("user@domain.com", True),
    ("user@domain.com", True),
    ("user@domain.com", True),
])


def test_is_valid_email():
    for email, expected in email, expected:
        assert is_valid_email(email) is expected


def test_empty_string():
    assert is_valid_email("") is False


def test_whitespace():
    assert is_valid_email(" user@domain.com ") is False


def test_single_dot_domain():
    assert is_valid_email("user@domain.") is False


def test_trailing_dot():
    assert is_valid_email("user@domain.com.") is False


def test_double_dot_in_domain():
    assert is_valid_email("user@domain..com") is False
```
<details><summary>вивід pytest</summary>

```
=================================== ERRORS ====================================
______________________ ERROR collecting test_solution.py ______________________
In test_solution.py::test_is_valid_email: function uses no argument 'email'
=========================== short test summary info ===========================
ERROR test_solution.py - Failed: In test_solution.py::test_is_valid_email: fu...
!!!!!!!!!!!!!!!!!!! Interrupted: 1 error during collection !!!!!!!!!!!!!!!!!!!!
1 error in 0.23s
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
    assert moving_average([10, 5, 8], 1) == [10.0, 5.0, 8.0]


def test_empty_list():
    assert moving_average([], 2) == []


def test_negative_window():
    with pytest.raises(ValueError, match="window must be positive"):
        moving_average([1, 2], -1)
```
<details><summary>вивід pytest</summary>

```
...........
11 passed in 0.04s
```
</details>

## BankAccount — invalid, пройшло 0/0
```python
import pytest
from solution import BankAccount


@pytest.mark.parametrize("owner, balance", [
    ("Alice", 100.0),
    ("Bob", 0.0),
    ("Charlie", 500.0),
])
def test_init_with_valid_balance(owner, balance):
    account = BankAccount(owner, balance)
    assert account.owner == owner
    assert account.balance == balance


def test_init_with_negative_balance_raises():
    with pytest.raises(ValueError, match="initial balance cannot be negative"):
        BankAccount("Alice", -10.0)


def test_deposit_positive_amount_returns_new_balance():
    account = BankAccount("Alice", 100.0)
    result = account.deposit(50.0)
    assert result == 150.0


@pytest.mark.parametrize("amount", [1.0, 10.5, 100.0])
def test_deposit_with_positive_amount(amount):
    account = BankAccount("Alice", 0.0)
    result = account.deposit(amount)
    assert result == amount


def test_deposit_zero_or_negative_amount_raises():
    account = BankAccount("Alice", 100.0)
    with pytest.raises(ValueError, match="deposit must be positive"):
        account.deposit(0.0)
    with pytest.raises(ValueError, match="deposit must be positive"):
        account.deposit(-5.0)


def test_withdraw_positive_amount_returns_new_balance():
    account = Bank_100.0
    result = account.withdraw(20.0)
    assert result == 80.0


@pytest.mark.parametrize("amount", [1.0, 5.0, 100.0])
def test_withdraw_with_positive_amount(amount):
    account = BankAccount("Alice", 100.0)
    result = account.withdraw(amount)
    assert result == 100.0 - amount


def test_withdraw_exceeds_balance_raises():
    account = BankAccount("Alice", 100.0)
    with pytest.raises(ValueError, match="insufficient funds"):
        account.withdraw(150.0)


def test_withdraw_zero_or_negative_amount_raises():
    account = BankAccount("Alice", 100.0)
    with pytest.raises(ValueError, match="withdrawal must be positive"):
        account.withdraw(0.0)
    with pytest.raises(ValueError, match="withdrawal must be positive"):
        account.withdraw(-5.0)


def test_withdraw_with_zero_balance():
    account = BankAccount("Alice", 0.0)
    with pytest.raises(ValueError, match="insufficient funds"):
        account.withdraw(1.0)
```
<details><summary>вивід pytest</summary>

```
Модель повернула некоректний Python (рядок 43: invalid syntax). Натисніть «Виправити» або «Згенерувати» ще раз.
```
</details>
