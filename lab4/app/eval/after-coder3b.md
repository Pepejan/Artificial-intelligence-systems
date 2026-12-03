# Якість генерації тестів: qwen2.5-coder:3b (after-coder3b)
temperature=0.2, max_tokens=1200

**Підсумок:** коректний Python у 8/10 відповідях, усі тести зелені в 2/10, пройшло 83/117 тестів (71%).

## is_palindrome — invalid, пройшло 0/0
```python
import pytest
from solution import *


@pytest.mark.parametrize("s, expected", [
    ("", True),
    ("A man, a plan, a canal, Panama", True),
    ("racecar", True),
    ("No lemon, no melon", True),
    ("Hello, World!", False),
    ("Was it a car or a cat I saw?", True),
    ("Not a palindrome", False),
    ("12321", True),
    ("12345", False),
    ("Able was I, I saw Elba", True),
    ("Madam, in Eden, I'm Adam", True),
    ("No lemon, no melon", True),
    ("No lemon, no melon", True),
    ("No lemon, no melon", True),
    ("No lemon, no melon", True),
    ("No lemon, no melon", True),
    ("No lemon, no melon", True),
    ("No lemon, no melon", True),
    ("No lemon, no melon", True),
    ("No lemon, no melon", True),
    ("No lemon, no melon", True),
    ("No lemon, no melon", True),
    ("No lemon, no melon", True),
    ("No lemon, no melon", True),
    ("No lemon, no melon", True),
    ("No lemon, no melon", True),
    ("No lemon, no melon", True),
    ("No lemon, no melon", True),
    ("No lemon, no melon", True),
    ("No lemon, no melon", True),
    ("No lemon, no melon", True),
    ("No lemon, no melon", True),
    ("No lemon, no melon", True),
    ("No lemon, no melon", True),
    ("No lemon, no melon", True),
    ("No lemon, no melon", True),
    ("No lemon, no melon", True),
    ("No lemon, no melon", True),
    ("No lemon, no melon", True),
    ("No lemon, no melon", True),
    ("No lemon, no melon", True),
    ("No lemon, no melon", True),
    ("No lemon, no melon", True),
    ("No lemon, no melon", True),
    ("No lemon, no melon", True),
    ("No lemon, no melon", True),
    ("No lemon, no melon", True),
    ("No lemon, no melon", True),
    ("No lemon, no melon", True),
    ("No lemon, no melon", True),
    ("No lemon, no melon", True),
    ("No lemon, no melon", True),
    ("No lemon, no melon", True),
    ("No lemon, no melon", True),
    ("No lemon, no melon", True),
    ("No lemon, no melon", True),
    ("No lemon, no melon", True),
    ("No lemon, no melon", True),
    ("No lemon, no melon", True),
    ("No lemon, no melon", True),
    ("No lemon, no melon", True),
    ("No lemon, no melon", True),
    ("No lemon, no melon", True),
    ("No lemon, no melon", True),
    ("No lemon, no melon", True),
    ("No lemon, no melon", True),
    ("No lemon, no melon", True),
    ("No lemon, no melon", True),
    ("No lemon, no melon", True),
    ("No lemon, no melon", True),
    ("No lemon, no melon", True),
    ("No lemon, no melon", True),
    ("No lemon, no melon", True),
    ("No lemon, no melon", True),
    ("No lemon, no melon", True),
    ("No lemon, no melon", True),
    ("No lemon, no melon", True),
    ("No lemon, no melon", True),
    ("No lemon, no melon", True),
    ("No lemon, no melon", True),
    ("No lemon, no melon", True),
    ("No lemon, no melon", True),
    ("No lemon, no melon", True),
    ("No lemon, no melon", True),
    ("No lemon, no melon", True),
    ("No lemon, no melon", True),
    ("No lemon, no melon", True),
    ("No lemon, no melon", True),
    ("No lemon, no melon", True),
    ("No lemon, no melon", True),
    ("No lemon, no melon", True),
    ("No lemon, no melon", True),
    ("No lemon, no melon", True),
    ("No lemon, no melon", True),
    ("No lemon, no melon", True),
    ("No lemon, no melon", True),
    ("No lemon, no melon", True),
    ("No lemon, no melon", True),
    ("No lemon, no melon", True),
    ("No lemon, no melon", True),
    ("No lemon, no melon", True),
    ("No lemon, no melon", True),
    ("No lemon, no melon", True),
    ("No lemon, no melon", True),
    ("No lemon, no melon", True),
    ("No lemon, no melon", True),
    ("No lemon, no melon", True),
    ("No lemon, no melon",
```
<details><summary>вивід pytest</summary>

```
Модель повернула некоректний Python (рядок 113: '(' was never closed). Натисніть «Виправити» або «Згенерувати» ще раз.
```
</details>

## fizzbuzz — failed, пройшло 13/16
```python
import pytest
from solution import *

@pytest.mark.parametrize("n, expected", [
    (1, "1"),
    (2, "2"),
    (3, "Fizz"),
    (5, "Buzz"),
    (15, "FizzBuzz"),
    (16, "16"),
    (30, "FizzBuzz"),
    (45, "FizzBuzz"),
    (60, "FizzBuzz"),
    (75, "FizzBuzz"),
    (90, "FizzBuzz"),
    (100, "100"),
])
def test_fizzbuzz(n, expected):
    assert fizzbuzz(n) == expected


def test_negative_input_raises():
    with pytest.raises(ValueError):
        fizzbuzz(-1)


def test_zero_input_raises():
    with pytest.raises(ValueError):
        fizzbuzz(0)


def test_large_number():
    assert fizzbuzz(10**6) == str(10**6)


def test_non_integer_input_raises():
    with pytest.raises(TypeError):
        fizzbuzz(10.5)
```
<details><summary>вивід pytest</summary>

```
...........F..FF
================================== FAILURES ===================================
___________________________ test_fizzbuzz[100-100] ____________________________
test_solution.py:19: in test_fizzbuzz
    assert fizzbuzz(n) == expected
E   AssertionError: assert 'Buzz' == '100'
E     
E     - 100
E     + Buzz
______________________________ test_large_number ______________________________
test_solution.py:33: in test_large_number
    assert fizzbuzz(10**6) == str(10**6)
E   AssertionError: assert 'Buzz' == '1000000'
E     
E     - 1000000
E     + Buzz
________________________ test_non_integer_input_raises ________________________
test_solution.py:37: in test_non_integer_input_raises
    with pytest.raises(TypeError):
         ^^^^^^^^^^^^^^^^^^^^^^^^
E   Failed: DID NOT RAISE TypeError
=========================== short test summary info ===========================
FAILED test_solution.py::test_fizzbuzz[100-100] - AssertionError: assert 'Buz...
FAILED test_solution.py::test_large_number - AssertionError: assert 'Buzz' ==...
FAILED test_solution.py::test_non_integer_input_raises - Failed: DID NOT RAIS...
3 failed, 13 passed in 0.24s
```
</details>

## word_count — failed, пройшло 6/12
```python
import pytest
from solution import *


@pytest.mark.parametrize("text, expected", [
    ("Hello, world! Hello.", {"hello": 2}),
    ("This is a test. This test is only a test.", {"this": 2, "is": 2, "a": 2, "test": 2}),
    ("", {}),
    ("No words here!", {}),
    ("One, two, three. Four, five, six!", {"one": 1, "two": 1, "three": 1, "four": 1, "five": 1, "six": 1}),
    ("With punctuation: .,!? ", {"with": 1, "punctuation": 1}),
])
def test_word_count(text, expected):
    assert word_count(text) == expected


def test_case_insensitivity():
    assert word_count("Hello, hello!") == {"hello": 2}


def test_punctuation_removal():
    assert word_count("Hello, world! Hello.") == {"hello": 2}


def test_empty_string():
    assert word_count("") == {}


def test_single_word():
    assert word_count("Test") == {"test": 1}


def test_multiple_spaces():
    assert word_count("  This  is  a  test  ") == {"this": 1, "is": 1, "a": 1, "test": 1}


def test_unicode_words():
    assert word_count("Привіт, світ! Привіт.") == {"привіт": 2, "світ": 2}
```
<details><summary>вивід pytest</summary>

```
ted
E   AssertionError: assert {'this': 2, '...test': 3, ...} == {'this': 2, '... 2, 'test': 2}
E     
E     Omitting 3 identical items, use -vv to show
E     Differing items:
E     {'test': 3} != {'test': 2}
E     Left contains 1 more item:
E     {'only': 1}
E     Use -v to get more diff
__________________ test_word_count[No words here!-expected3] __________________
test_solution.py:14: in test_word_count
    assert word_count(text) == expected
E   AssertionError: assert {'no': 1, 'wo... 1, 'here': 1} == {}
E     
E     Left contains 3 more items:
E     {'here': 1, 'no': 1, 'words': 1}
E     Use -v to get more diff
_____________ test_word_count[With punctuation: .,!? -expected5] ______________
test_solution.py:14: in test_word_count
    assert word_count(text) == expected
E   AssertionError: assert {'with': 1, 'punctuation:': 1} == {'with': 1, 'punctuation': 1}
E     
E     Omitting 1 identical items, use -vv to show
E     Left contains 1 more item:
E     {'punctuation:': 1}
E     Right contains 1 more item:
E     {'punctuation': 1}
E     Use -v to get more diff
__________________________ test_punctuation_removal ___________________________
test_solution.py:22: in test_punctuation_removal
    assert word_count("Hello, world! Hello.") == {"hello": 2}
E   AssertionError: assert {'hello': 2, 'world': 1} == {'hello': 2}
E     
E     Omitting 1 identical items, use -vv to show
E     Left contains 1 more item:
E     {'world': 1}
E     Use -v to get more diff
_____________________________ test_unicode_words ______________________________
test_solution.py:38: in test_unicode_words
    assert word_count("Привіт, світ! Привіт.") == {"привіт": 2, "світ": 2}
E   AssertionError: assert {'привіт': 2, 'світ': 1} == {'привіт': 2, 'світ': 2}
E     
E     Omitting 1 identical items, use -vv to show
E     Differing items:
E     {'світ': 1} != {'світ': 2}
E     Use -v to get more diff
=========================== short test summary info ===========================
FAILED test_solution.py::test_word_count[Hello, world! Hello.-expected0] - As...
FAILED test_solution.py::test_word_count[This is a test. This test is only a test.-expected1]
FAILED test_solution.py::test_word_count[No words here!-expected3] - Assertio...
FAILED test_solution.py::test_word_count[With punctuation: .,!? -expected5]
FAILED test_solution.py::test_punctuation_removal - AssertionError: assert {'...
FAILED test_solution.py::test_unicode_words - AssertionError: assert {'привіт...
6 failed, 6 passed in 0.15s
```
</details>

## flatten — passed, пройшло 14/14
```python
import pytest
from solution import *

@pytest.mark.parametrize("items, expected", [
    ([], []),
    ([1, 2, 3], [1, 2, 3]),
    ([1, [2, 3], 4], [1, 2, 3, 4]),
    ([[1, 2], [3, 4]], [1, 2, 3, 4]),
    ([1, [2, [3, [4]]]], [1, 2, 3, 4]),
    ([1, [2, [3, [4]]], 5], [1, 2, 3, 4, 5]),
    ([1, [2, [3, [4]]], [5, 6]], [1, 2, 3, 4, 5, 6]),
    ([1, [2, [3, [4]]], [5, 6], [7, 8]], [1, 2, 3, 4, 5, 6, 7, 8]),
    ([1, [2, [3, [4]]], [5, 6], [7, 8], [9, 10]], [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]),
])
def test_flatten(items, expected):
    assert flatten(items) == expected


def test_empty_list():
    assert flatten([]) == []


def test_single_element():
    assert flatten([1]) == [1]


def test_nested_lists():
    assert flatten([[1, 2], 3, [4, [5, 6]]]) == [1, 2, 3, 4, 5, 6]


def test_mixed_types():
    assert flatten([1, [2, 3], "abc", [4, [5, 6]]]) == [1, 2, 3, "abc", 4, 5, 6]


def test_large_depth():
    assert flatten([1, [2, [3, [4, [5, [6, [7, [8, [9, [10]]]]]]]]]]) == \
           [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]
```
<details><summary>вивід pytest</summary>

```
..............
14 passed in 0.06s
```
</details>

## chunk — passed, пройшло 8/8
```python
import pytest
from solution import *

@pytest.mark.parametrize("seq, size, expected", [
    ([1, 2, 3, 4, 5], 2, [[1, 2], [3, 4], [5]]),
    ([1, 2, 3, 4, 5], 3, [[1, 2, 3], [4, 5]]),
    ([1, 2, 3, 4, 5], 1, [[1], [2], [3], [4], [5]]),
    ([], 2, []),
    ([1], 1, [[1]]),
])
def test_chunking(seq, size, expected):
    assert chunk(seq, size) == expected


def test_invalid_size():
    with pytest.raises(ValueError):
        chunk([1, 2, 3], 0)


def test_large_size():
    assert chunk([1, 2, 3], 10) == [[1, 2, 3]]


def test_non_iterable_input_raises():
    with pytest.raises(TypeError):
        chunk(123, 2)
```
<details><summary>вивід pytest</summary>

```
........
8 passed in 0.11s
```
</details>

## parse_duration — failed, пройшло 7/19
```python
import pytest
from solution import *

@pytest.mark.parametrize("text, expected", [
    ("1h 30m 15s", 3915),
    ("30m 15s", 1815),
    ("1h 15s", 3900),
    ("1h", 3600),
    ("30m", 1800),
    ("15s", 15),
    ("", 0),
    ("1h 2m 3s", 3723),
    ("1h 2m", 3720),
    ("1h 2s", 3702),
    ("1h 2m 3s 4", 3723),
    ("1h 2m 3s 4s", 3724),
])
def test_parse_duration(text, expected):
    assert parse_duration(text) == expected


@pytest.mark.parametrize("text", [
    "1h 30m 15s 4",
    "1h 2m 3s 4s 5",
    "1h 2m 3s 4s 5s",
])
def test_invalid_input_raises(text):
    with pytest.raises(ValueError):
        parse_duration(text)


def test_empty_input_returns_zero():
    assert parse_duration("") == 0


def test_mixed_case():
    assert parse_duration("1H 30m 15s") == 3915


def test_no_units():
    assert parse_duration("123") == 123


def test_invalid_units():
    with pytest.raises(ValueError):
        parse_duration("1h 30m 15x")
```
<details><summary>вивід pytest</summary>

```
^^
E   Failed: DID NOT RAISE ValueError
__________________ test_invalid_input_raises[1h 2m 3s 4s 5s] __________________
test_solution.py:28: in test_invalid_input_raises
    with pytest.raises(ValueError):
         ^^^^^^^^^^^^^^^^^^^^^^^^^
E   Failed: DID NOT RAISE ValueError
________________________ test_empty_input_returns_zero ________________________
test_solution.py:33: in test_empty_input_returns_zero
    assert parse_duration("") == 0
           ^^^^^^^^^^^^^^^^^^
solution.py:9: in parse_duration
    raise ValueError(f"cannot parse duration: {text!r}")
E   ValueError: cannot parse duration: ''
_______________________________ test_mixed_case _______________________________
test_solution.py:37: in test_mixed_case
    assert parse_duration("1H 30m 15s") == 3915
E   AssertionError: assert 5415 == 3915
E    +  where 5415 = parse_duration('1H 30m 15s')
________________________________ test_no_units ________________________________
test_solution.py:41: in test_no_units
    assert parse_duration("123") == 123
           ^^^^^^^^^^^^^^^^^^^^^
solution.py:9: in parse_duration
    raise ValueError(f"cannot parse duration: {text!r}")
E   ValueError: cannot parse duration: '123'
_____________________________ test_invalid_units ______________________________
test_solution.py:45: in test_invalid_units
    with pytest.raises(ValueError):
         ^^^^^^^^^^^^^^^^^^^^^^^^^
E   Failed: DID NOT RAISE ValueError
=========================== short test summary info ===========================
FAILED test_solution.py::test_parse_duration[1h 30m 15s-3915] - AssertionErro...
FAILED test_solution.py::test_parse_duration[1h 15s-3900] - AssertionError: a...
FAILED test_solution.py::test_parse_duration[-0] - ValueError: cannot parse d...
FAILED test_solution.py::test_parse_duration[1h 2s-3702] - AssertionError: as...
FAILED test_solution.py::test_parse_duration[1h 2m 3s 4s-3724] - AssertionErr...
FAILED test_solution.py::test_invalid_input_raises[1h 30m 15s 4] - Failed: DI...
FAILED test_solution.py::test_invalid_input_raises[1h 2m 3s 4s 5] - Failed: D...
FAILED test_solution.py::test_invalid_input_raises[1h 2m 3s 4s 5s] - Failed: ...
FAILED test_solution.py::test_empty_input_returns_zero - ValueError: cannot p...
FAILED test_solution.py::test_mixed_case - AssertionError: assert 5415 == 3915
FAILED test_solution.py::test_no_units - ValueError: cannot parse duration: '...
FAILED test_solution.py::test_invalid_units - Failed: DID NOT RAISE ValueError
12 failed, 7 passed in 0.28s
```
</details>

## roman_to_int — failed, пройшло 20/21
```python
import pytest
from solution import *

@pytest.mark.parametrize("roman, expected", [
    ("I", 1),
    ("V", 5),
    ("X", 10),
    ("L", 50),
    ("C", 100),
    ("D", 500),
    ("M", 1000),
    ("IV", 4),
    ("IX", 9),
    ("XL", 40),
    ("XC", 90),
    ("CD", 400),
    ("CM", 900),
    ("MCMXCIV", 1994),
    ("MMMDCCCLXXXVIII", 3888),
    ("MMMM", 4000),
])
def test_roman_to_int_conversion(roman, expected):
    assert roman_to_int(roman) == expected


def test_empty_string():
    assert roman_to_int("") == 0


def test_single_char():
    assert roman_to_int("I") == 1


def test_multiple_chars():
    assert roman_to_int("IV") == 4


def test_large_number():
    assert roman_to_int("MMMCMXCIX") == 3999


def test_invalid_roman():
    with pytest.raises(ValueError):
        roman_to_int("MMMMM")
```
<details><summary>вивід pytest</summary>

```
....................F
================================== FAILURES ===================================
_____________________________ test_invalid_roman ______________________________
test_solution.py:43: in test_invalid_roman
    with pytest.raises(ValueError):
         ^^^^^^^^^^^^^^^^^^^^^^^^^
E   Failed: DID NOT RAISE ValueError
=========================== short test summary info ===========================
FAILED test_solution.py::test_invalid_roman - Failed: DID NOT RAISE ValueError
1 failed, 20 passed in 0.23s
```
</details>

## is_valid_email — invalid, пройшло 0/0
```python
import pytest
from solution import *

@pytest.mark.parametrize("address, expected", [
    ("example@example.com", True),
    ("user.name+tag+sorting@example.com", True),
    ("user.name@sub.domain.co.uk", True),
    ("user@domain", True),
    ("user@domain.c", False),
    ("user@domain..com", False),
    ("user@domain.com ", False),
    ("user@domain.com.", False),
    ("user@domain.com@domain.com", False),
    ("user@domain.com@", False),
    ("user@domain.com@", False),
    ("user@domain.com@", False),
    ("user@domain.com@", False),
    ("user@domain.com@", False),
    ("user@domain.com@", False),
    ("user@domain.com@", False),
    ("user@domain.com@", False),
    ("user@domain.com@", False),
    ("user@domain.com@", False),
    ("user@domain.com@", False),
    ("user@domain.com@", False),
    ("user@domain.com@", False),
    ("user@domain.com@", False),
    ("user@domain.com@", False),
    ("user@domain.com@", False),
    ("user@domain.com@", False),
    ("user@domain.com@", False),
    ("user@domain.com@", False),
    ("user@domain.com@", False),
    ("user@domain.com@", False),
    ("user@domain.com@", False),
    ("user@domain.com@", False),
    ("user@domain.com@", False),
    ("user@domain.com@", False),
    ("user@domain.com@", False),
    ("user@domain.com@", False),
    ("user@domain.com@", False),
    ("user@domain.com@", False),
    ("user@domain.com@", False),
    ("user@domain.com@", False),
    ("user@domain.com@", False),
    ("user@domain.com@", False),
    ("user@domain.com@", False),
    ("user@domain.com@", False),
    ("user@domain.com@", False),
    ("user@domain.com@", False),
    ("user@domain.com@", False),
    ("user@domain.com@", False),
    ("user@domain.com@", False),
    ("user@domain.com@", False),
    ("user@domain.com@", False),
    ("user@domain.com@", False),
    ("user@domain.com@", False),
    ("user@domain.com@", False),
    ("user@domain.com@", False),
    ("user@domain.com@", False),
    ("user@domain.com@", False),
    ("user@domain.com@", False),
    ("user@domain.com@", False),
    ("user@domain.com@", False),
    ("user@domain.com@", False),
    ("user@domain.com@", False),
    ("user@domain.com@", False),
    ("user@domain.com@", False),
    ("user@domain.com@", False),
    ("user@domain.com@", False),
    ("user@domain.com@", False),
    ("user@domain.com@", False),
    ("user@domain.com@", False),
    ("user@domain.com@", False),
    ("user@domain.com@", False),
    ("user@domain.com@", False),
    ("user@domain.com@", False),
    ("user@domain.com@", False),
    ("user@domain.com@", False),
    ("user@domain.com@", False),
    ("user@domain.com@", False),
    ("user@domain.com@", False),
    ("user@domain.com@", False),
    ("user@domain.com@", False),
    ("user@domain.com@", False),
    ("user@domain.com@", False),
    ("user@domain.com@", False),
    ("user@domain.com@", False),
    ("user@domain.com@", False),
    ("user@domain.com@", False),
    ("user@domain.com@", False),
    ("user@domain.com@", False),
    ("user@domain.com@", False),
    ("user@domain.com@", False),
    ("user@domain.com@", False),
    ("user@domain.com@", False),
    ("user@domain.com@", False),
    ("user@domain.com@", False),
    ("user@domain.com@", False),
    ("user@domain.com@", False),
    ("user@domain.com@", False),
    ("user@domain.com@", False),
    ("user@domain.com@", False),
    ("user@domain.com@", False),
    ("user@domain.com@", False),
    ("user@domain.com@", False),
    ("user@domain.com@", False),
    ("user@domain.com@", False),
    ("user@domain.com@", False),
    ("user@domain.com@", False),
    ("user@domain.com@", False),
    ("user@domain.com@", False),
    ("user@domain.com@", False),
    ("user@domain.com@", False),
    ("user@domain.com@", False),
    ("user@domain.com@", False),
    ("user@domain.com@", False),
    ("user@domain.com@", False),
    ("user@domain.com@", False),
    ("user@domain.com@", False),
    ("user@domain.com@", False),
    ("user@domain.com@", False),
    ("user@domain.com@", False),
    ("user@domain.com@", False),
    ("user@domain.com@", False),
    ("user@domain.com@", False),
    ("user@domain.com@", False),
    ("user@domain.com@", False),
    ("user@domain.com@", False),
    ("user@domain.com@", False),
    ("user@domain.com@", False),
    ("user@domain.com@", False),
    ("user@domain.com@", False),
    ("user@domain.com@", False),
    ("
```
<details><summary>вивід pytest</summary>

```
Модель повернула некоректний Python (рядок 135: unterminated string literal (detected at line 135)). Натисніть «Виправити» або «Згенерувати» ще раз.
```
</details>

## moving_average — failed, пройшло 7/10
```python
import pytest
from solution import *

@pytest.mark.parametrize("values, window, expected", [
    ([1, 2, 3, 4, 5], 2, [1.5, 2.5, 3.5, 4.5]),
    ([1, 2, 3, 4, 5], 3, [2.0, 3.0, 4.0]),
    ([1, 2, 3, 4, 5], 5, [3.0]),
    ([1, 2, 3, 4, 5], 6, []),
    ([1, 2, 3, 4, 5], 0, []),
    ([1, 2, 3, 4, 5], -1, ValueError),
])
def test_moving_average(values, window, expected):
    if isinstance(expected, ValueError):
        with pytest.raises(ValueError):
            moving_average(values, window)
    else:
        assert moving_average(values, window) == expected


def test_window_length_greater_than_values():
    assert moving_average([1, 2, 3], 4) == []


def test_window_length_one():
    assert moving_average([1, 2, 3], 1) == [1.0, 2.0, 3.0]


def test_window_length_equal_to_values():
    assert moving_average([1, 2, 3], 3) == [2.0]


def test_large_values():
    assert moving_average([10**18, 10**17, 10**16, 10**15, 10**14], 2) == [
        10**15.5,
        10**16.5,
        10**17.5,
        10**18.5,
    ]
```
<details><summary>вивід pytest</summary>

```
....FF...F
================================== FAILURES ===================================
__________________ test_moving_average[values4-0-expected4] ___________________
test_solution.py:17: in test_moving_average
    assert moving_average(values, window) == expected
           ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
solution.py:5: in moving_average
    raise ValueError("window must be positive")
E   ValueError: window must be positive
_________________ test_moving_average[values5--1-ValueError] __________________
test_solution.py:17: in test_moving_average
    assert moving_average(values, window) == expected
           ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
solution.py:5: in moving_average
    raise ValueError("window must be positive")
E   ValueError: window must be positive
______________________________ test_large_values ______________________________
test_solution.py:33: in test_large_values
    assert moving_average([10**18, 10**17, 10**16, 10**15, 10**14], 2) == [
E   assert [5.5e+17, 5.5...00000000000.0] == [316227766016...601683794e+18]
E     
E     At index 0 diff: 5.5e+17 != 3162277660168379.5
E     Use -v to get more diff
=========================== short test summary info ===========================
FAILED test_solution.py::test_moving_average[values4-0-expected4] - ValueErro...
FAILED test_solution.py::test_moving_average[values5--1-ValueError] - ValueEr...
FAILED test_solution.py::test_large_values - assert [5.5e+17, 5.5...000000000...
3 failed, 7 passed in 1.08s
```
</details>

## BankAccount — failed, пройшло 8/17
```python
import pytest
from solution import *

@pytest.mark.parametrize("owner, balance, expected", [
    ("Alice", 100.0, "Alice: 100.0"),
    ("Bob", 0.0, "Bob: 0.0"),
])
def test_account_creation(owner, balance, expected):
    account = BankAccount(owner, balance)
    assert str(account) == expected


@pytest.mark.parametrize("amount", [10.0, 0.0, -5.0])
def test_invalid_deposit(amount):
    with pytest.raises(ValueError):
        BankAccount("Charlie", 100.0).deposit(amount)


@pytest.mark.parametrize("amount", [10.0, 0.0, -5.0])
def test_invalid_withdrawal(amount):
    with pytest.raises(ValueError):
        BankAccount("David", 100.0).withdraw(amount)


@pytest.mark.parametrize("amount", [5.0, 0.0, -10.0])
def test_valid_deposit_and_withdrawal(amount):
    account = BankAccount("Eve", 100.0)
    account.deposit(amount)
    account.withdraw(amount)
    assert account.balance == 100.0


@pytest.mark.parametrize("amount", [100.0, 50.0, 0.0])
def test_withdrawal_within_balance(amount):
    account = BankAccount("Frank", 100.0)
    account.withdraw(amount)
    assert account.balance == 100.0 - amount


@pytest.mark.parametrize("amount", [150.0, 100.0, 50.0])
def test_insufficient_funds(amount):
    with pytest.raises(ValueError):
        BankAccount("Grace", 100.0).withdraw(amount)
```
<details><summary>вивід pytest</summary>

```
th pytest.raises(ValueError):
         ^^^^^^^^^^^^^^^^^^^^^^^^^
E   Failed: DID NOT RAISE ValueError
________________________ test_invalid_withdrawal[10.0] ________________________
test_solution.py:21: in test_invalid_withdrawal
    with pytest.raises(ValueError):
         ^^^^^^^^^^^^^^^^^^^^^^^^^
E   Failed: DID NOT RAISE ValueError
___________________ test_valid_deposit_and_withdrawal[0.0] ____________________
test_solution.py:28: in test_valid_deposit_and_withdrawal
    account.deposit(amount)
solution.py:11: in deposit
    raise ValueError("deposit must be positive")
E   ValueError: deposit must be positive
__________________ test_valid_deposit_and_withdrawal[-10.0] ___________________
test_solution.py:28: in test_valid_deposit_and_withdrawal
    account.deposit(amount)
solution.py:11: in deposit
    raise ValueError("deposit must be positive")
E   ValueError: deposit must be positive
_____________________ test_withdrawal_within_balance[0.0] _____________________
test_solution.py:36: in test_withdrawal_within_balance
    account.withdraw(amount)
solution.py:17: in withdraw
    raise ValueError("withdrawal must be positive")
E   ValueError: withdrawal must be positive
_______________________ test_insufficient_funds[100.0] ________________________
test_solution.py:42: in test_insufficient_funds
    with pytest.raises(ValueError):
         ^^^^^^^^^^^^^^^^^^^^^^^^^
E   Failed: DID NOT RAISE ValueError
________________________ test_insufficient_funds[50.0] ________________________
test_solution.py:42: in test_insufficient_funds
    with pytest.raises(ValueError):
         ^^^^^^^^^^^^^^^^^^^^^^^^^
E   Failed: DID NOT RAISE ValueError
=========================== short test summary info ===========================
FAILED test_solution.py::test_account_creation[Alice-100.0-Alice: 100.0] - As...
FAILED test_solution.py::test_account_creation[Bob-0.0-Bob: 0.0] - AssertionE...
FAILED test_solution.py::test_invalid_deposit[10.0] - Failed: DID NOT RAISE V...
FAILED test_solution.py::test_invalid_withdrawal[10.0] - Failed: DID NOT RAIS...
FAILED test_solution.py::test_valid_deposit_and_withdrawal[0.0] - ValueError:...
FAILED test_solution.py::test_valid_deposit_and_withdrawal[-10.0] - ValueErro...
FAILED test_solution.py::test_withdrawal_within_balance[0.0] - ValueError: wi...
FAILED test_solution.py::test_insufficient_funds[100.0] - Failed: DID NOT RAI...
FAILED test_solution.py::test_insufficient_funds[50.0] - Failed: DID NOT RAIS...
9 failed, 8 passed in 0.22s
```
</details>
