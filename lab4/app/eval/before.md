# Якість генерації тестів: qwen3:4b-instruct-2507-q4_K_M (before)
temperature=0.2, max_tokens=1200

**Підсумок:** коректний Python у 8/10 відповідях, усі тести зелені в 2/10, пройшло 122/135 тестів (90%).

## is_palindrome — passed, пройшло 23/23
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
    ("aBb", False),
    ("Was it a car or a cat I saw?", True),
    ("123210", False),
])


def test_is_palindrome(s, expected):
    assert is_palindrome(s) is expected


def test_empty_string():
    assert is_palindrome("") is True


def test_single_character():
    assert is_palindrome("a") is True


def test_all_digits():
    assert is_palindrome("12321") is True
    assert is_palindrome("12345") is False


def test_mixed_case():
    assert is_palindrome("Aa") is True
    assert is_palindrome("Ab") is False


def test_with_punctuation_and_spaces():
    assert is_palindrome("A man, a plan, a canal: Panama") is True
    assert is_palindrome("Was it a car or a cat I saw?") is True
```
<details><summary>вивід pytest</summary>

```
.......................
============================== warnings summary ===============================
..\..\Packages\PythonSoftwareFoundation.Python.3.13_qbz5n2kfra8p0\LocalCache\local-packages\Python313\site-packages\anyio\pytest_plugin.py:14
  C:\Users\sasab\AppData\Local\Packages\PythonSoftwareFoundation.Python.3.13_qbz5n2kfra8p0\LocalCache\local-packages\Python313\site-packages\anyio\pytest_plugin.py:14: PytestRemovedIn10Warning: _pytest.python.CallSpec2 has been renamed to CallSpec.
  The CallSpec2 alias will be removed in pytest 10.
  Update imports to use CallSpec instead.
  See https://docs.pytest.org/en/stable/deprecations.html#callspec2-renamed
    from _pytest.python import CallSpec2

-- Docs: https://docs.pytest.org/en/stable/how-to/capture-warnings.html
23 passed, 1 warning in 0.07s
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
============================== warnings summary ===============================
..\..\Packages\PythonSoftwareFoundation.Python.3.13_qbz5n2kfra8p0\LocalCache\local-packages\Python313\site-packages\anyio\pytest_plugin.py:14
  C:\Users\sasab\AppData\Local\Packages\PythonSoftwareFoundation.Python.3.13_qbz5n2kfra8p0\LocalCache\local-packages\Python313\site-packages\anyio\pytest_plugin.py:14: PytestRemovedIn10Warning: _pytest.python.CallSpec2 has been renamed to CallSpec.
  The CallSpec2 alias will be removed in pytest 10.
  Update imports to use CallSpec instead.
  See https://docs.pytest.org/en/stable/deprecations.html#callspec2-renamed
    from _pytest.python import CallSpec2

-- Docs: https://docs.pytest.org/en/stable/how-to/capture-warnings.html
14 passed, 1 warning in 0.05s
```
</details>

## word_count — failed, пройшло 13/15
```python
import pytest
from solution import *


@pytest.mark.parametrize("text, expected", [
    ("Hello world!", {"hello": 1, "world": 1}),
    ("Hello, world? How are you?", {"hello": 1, "world": 1, "how": 1, "are": 1, "you": 1}),
    ("The THE the!", {"the": 3}),
    ("", {}),
    ("   .   !   ?   ", {}),
    ("One. Two! Three? Four.", {"one": 1, "two": 1, "three": 1, "four": 1}),
    ("A B C A B", {"a": 2, "b": 2, "c": 1}),
    ("a.b.c", {"a": 1, "b": 1, "c": 1}),
    ("Hello, HELLO, hello!", {"hello": 3}),
    ("123.45! 678?", {"123": 1, "45": 1, "678": 1}),
])


def test_word_count(text, expected):
    result = word_count(text)
    assert result == expected


def test_empty_string():
    assert word_count("") == {}


def test_all_punctuation():
    assert word_count(".,!?") == {}


def test_single_word():
    assert word_count("Hello") == {"hello": 1}


def test_case_insensitive():
    assert word_count("HeLlO WoRlD") == {"hello": 1, "world": 1}


def test_no_words():
    assert word_count("   .   !   ?   ") == {}
```
<details><summary>вивід pytest</summary>

```
.......F.F.....
================================== FAILURES ===================================
______________________ test_word_count[a.b.c-expected7] _______________________
test_solution.py:21: in test_word_count
    assert result == expected
E   AssertionError: assert {'a.b.c': 1} == {'a': 1, 'b': 1, 'c': 1}
E     
E     Left contains 1 more item:
E     {'a.b.c': 1}
E     Right contains 3 more items:
E     {'a': 1, 'b': 1, 'c': 1}
E     Use -v to get more diff
___________________ test_word_count[123.45! 678?-expected9] ___________________
test_solution.py:21: in test_word_count
    assert result == expected
E   AssertionError: assert {'123.45': 1, '678': 1} == {'123': 1, '45': 1, '678': 1}
E     
E     Omitting 1 identical items, use -vv to show
E     Left contains 1 more item:
E     {'123.45': 1}
E     Right contains 2 more items:
E     {'123': 1, '45': 1}
E     Use -v to get more diff
============================== warnings summary ===============================
..\..\Packages\PythonSoftwareFoundation.Python.3.13_qbz5n2kfra8p0\LocalCache\local-packages\Python313\site-packages\anyio\pytest_plugin.py:14
  C:\Users\sasab\AppData\Local\Packages\PythonSoftwareFoundation.Python.3.13_qbz5n2kfra8p0\LocalCache\local-packages\Python313\site-packages\anyio\pytest_plugin.py:14: PytestRemovedIn10Warning: _pytest.python.CallSpec2 has been renamed to CallSpec.
  The CallSpec2 alias will be removed in pytest 10.
  Update imports to use CallSpec instead.
  See https://docs.pytest.org/en/stable/deprecations.html#callspec2-renamed
    from _pytest.python import CallSpec2

-- Docs: https://docs.pytest.org/en/stable/how-to/capture-warnings.html
=========================== short test summary info ===========================
FAILED test_solution.py::test_word_count[a.b.c-expected7] - AssertionError: a...
FAILED test_solution.py::test_word_count[123.45! 678?-expected9] - AssertionE...
2 failed, 13 passed, 1 warning in 0.21s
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


def test_flatten_with_nested_lists_of_different_depths():
    assert flatten([1, [2, [3, [4, [5]]]]]) == [1, 2, 3, 4, 5]


def test_flatten_with_mixed_types():
    assert flatten([1, [2, "a"], 3]) == [1, 2, "a", 3]


def test_flatten_empty_list():
    assert flatten([]) == []


def test_flatten_single_element_list():
    assert flatten([1]) == [1]


def test_flatten_with_non_list_items():
    assert flatten([1, 2, 3]) == [1, 0, 2, 3]


def test_flatten_with_empty_sublists():
    assert flatten([1, [], [2]]) == [1, 2]


def test_flatten_with_none():
    assert flatten([1, [None, 2]]) == [1, None, 2]
```
<details><summary>вивід pytest</summary>

```
=================================== ERRORS ====================================
______________________ ERROR collecting test_solution.py ______________________
test_solution.py::test_flatten_basic_cases: in "parametrize" the number of names (2):
  ['input_list', 'expected']
must be equal to the number of values (3):
  [1, 2, 3]
============================== warnings summary ===============================
..\..\Packages\PythonSoftwareFoundation.Python.3.13_qbz5n2kfra8p0\LocalCache\local-packages\Python313\site-packages\anyio\pytest_plugin.py:14
  C:\Users\sasab\AppData\Local\Packages\PythonSoftwareFoundation.Python.3.13_qbz5n2kfra8p0\LocalCache\local-packages\Python313\site-packages\anyio\pytest_plugin.py:14: PytestRemovedIn10Warning: _pytest.python.CallSpec2 has been renamed to CallSpec.
  The CallSpec2 alias will be removed in pytest 10.
  Update imports to use CallSpec instead.
  See https://docs.pytest.org/en/stable/deprecations.html#callspec2-renamed
    from _pytest.python import CallSpec2

-- Docs: https://docs.pytest.org/en/stable/how-to/capture-warnings.html
=========================== short test summary info ===========================
ERROR test_solution.py - Failed: test_solution.py::test_flatten_basic_cases: ...
!!!!!!!!!!!!!!!!!!! Interrupted: 1 error during collection !!!!!!!!!!!!!!!!!!!!
1 warning, 1 error in 0.22s
```
</details>

## chunk — failed, пройшло 9/12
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
def test_chunk_basic(seq, size, expected):
    assert chunk(seq, size) == expected


def test_negative_size():
    with pytest.raises(ValueError, match="size must be positive"):
        chunk([1, 2, 3], -1)


def test_zero_size():
    with pytest.raises(ValueError, match="size must be positive"):
        chunk([1, 2, 3], 0)


def test_empty_sequence():
    assert chunk([], 1) == []


def test_single_element():
    assert chunk([42], 5) == [[42]]


def test_large_size():
    assert chunk(list(range(1, 100)), 10) == [[1, 2, 3, 4, 5, 6, 7, 8, 9, 10], [11, 12, 13, 14, 15, 16, 17, 18, 19, 20], ...]


def test_non_list_input():
    with pytest.raises(TypeError):
        chunk("abc", 2)
```
<details><summary>вивід pytest</summary>

```
.....F....FF
================================== FAILURES ===================================
_____________________ test_chunk_basic[seq5-4-expected5] ______________________
test_solution.py:14: in test_chunk_basic
    assert chunk(seq, size) == expected
E   assert [[1, 2, 3, 4]...6, 7, 8], [9]] == [[1, 2, 3, 4]...7, 0], [8, 9]]
E     
E     At index 1 diff: [5, 6, 7, 8] != [5, 6, 7, 0]
E     Use -v to get more diff
_______________________________ test_large_size _______________________________
test_solution.py:36: in test_large_size
    assert chunk(list(range(1, 100)), 10) == [[1, 2, 3, 4, 5, 6, 7, 8, 9, 10], [11, 12, 13, 14, 15, 16, 17, 18, 19, 20], ...]
E   assert [[1, 2, 3, 4,...56, ...], ...] == [[1, 2, 3, 4,.....], Ellipsis]
E     
E     At index 2 diff: [21, 22, 23, 24, 25, 26, 27, 28, 29, 30] != Ellipsis
E     Left contains 7 more items, first extra item: [31, 32, 33, 34, 35, 36, ...]
E     Use -v to get more diff
_____________________________ test_non_list_input _____________________________
test_solution.py:40: in test_non_list_input
    with pytest.raises(TypeError):
         ^^^^^^^^^^^^^^^^^^^^^^^^
E   Failed: DID NOT RAISE TypeError
============================== warnings summary ===============================
..\..\Packages\PythonSoftwareFoundation.Python.3.13_qbz5n2kfra8p0\LocalCache\local-packages\Python313\site-packages\anyio\pytest_plugin.py:14
  C:\Users\sasab\AppData\Local\Packages\PythonSoftwareFoundation.Python.3.13_qbz5n2kfra8p0\LocalCache\local-packages\Python313\site-packages\anyio\pytest_plugin.py:14: PytestRemovedIn10Warning: _pytest.python.CallSpec2 has been renamed to CallSpec.
  The CallSpec2 alias will be removed in pytest 10.
  Update imports to use CallSpec instead.
  See https://docs.pytest.org/en/stable/deprecations.html#callspec2-renamed
    from _pytest.python import CallSpec2

-- Docs: https://docs.pytest.org/en/stable/how-to/capture-warnings.html
=========================== short test summary info ===========================
FAILED test_solution.py::test_chunk_basic[seq5-4-expected5] - assert [[1, 2, ...
FAILED test_solution.py::test_large_size - assert [[1, 2, 3, 4,...56, ...], ....
FAILED test_solution.py::test_non_list_input - Failed: DID NOT RAISE TypeError
3 failed, 9 passed, 1 warning in 0.24s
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
    ("1h 0m 0s", 3600),
    ("0h 0m 15s", 15),
    ("3h 0m 0s", 10800),
    ("0h 0m 0s", 0),
    ("1h 2m", 3600 + 120),
    ("100m", 6000),
    ("1000s", 1000),
    ("1h 30m 15s", 3600 + 1800 + 15),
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
    assert parse_duration("1H 30M 15s") == 3600 + 1800 + 15


def test_no_units():
    with pytest.raises(ValueError):
        parse_duration("123")


def test_only_spaces():
    with pytest.raises(ValueError):
        parse_duration("   ")


def test_negative_values():
    with pytest.raises(ValueError):
        parse_duration("-1h 30m")


def test_non_numeric_value():
    with pytest.raises(ValueError):
        parse_duration("1h 30x 15s")
```
<details><summary>вивід pytest</summary>

```
Модель повернула некоректний Python (рядок 10: invalid syntax. Perhaps you forgot a comma?). Натисніть «Виправити» або «Згенерувати» ще раз.
```
</details>

## roman_to_int — failed, пройшло 29/31
```python
import pytest
from solution import roman_to_int


@pytest.mark.parametrize("roman, expected", [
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
def test_valid_roman_numerals(roman, expected):
    assert roman_to_int(roman) == expected


def test_empty_string():
    assert roman_to_int("") == 0


def test_single_character_invalid():
    with pytest.raises(ValueError):
        roman_to_int("Z")


def test_invalid_character():
    with pytest.raises(ValueError):
        roman_to_int("IIZ")


def test_all_same_characters():
    assert roman_to_int("III") == 3


def test_all_subtractive():
    assert roman_to_int("IV") == 4
    assert roman_to_int("IX") == 9
    assert roman_to_int("XL") == 40
    assert roman_to_int("XC") == 90
    assert roman_to_int("CD") == 400
    assert roman_to_int("CM") == 900


def test_mixed_valid():
    assert roman_to_int("MCMXC") == 1990
    assert roman_to_int("MDCLXVI") == 1666
```
<details><summary>вивід pytest</summary>

```
..........................FF...
================================== FAILURES ===================================
________________________ test_single_character_invalid ________________________
test_solution.py:42: in test_single_character_invalid
    roman_to_int("Z")
solution.py:6: in roman_to_int
    v = values[ch]
        ^^^^^^^^^^
E   KeyError: 'Z'
___________________________ test_invalid_character ____________________________
test_solution.py:47: in test_invalid_character
    roman_to_int("IIZ")
solution.py:7: in roman_to_int
    if i + 1 < len(s) and values[s[i + 1]] > v:
                          ^^^^^^^^^^^^^^^^
E   KeyError: 'Z'
============================== warnings summary ===============================
..\..\Packages\PythonSoftwareFoundation.Python.3.13_qbz5n2kfra8p0\LocalCache\local-packages\Python313\site-packages\anyio\pytest_plugin.py:14
  C:\Users\sasab\AppData\Local\Packages\PythonSoftwareFoundation.Python.3.13_qbz5n2kfra8p0\LocalCache\local-packages\Python313\site-packages\anyio\pytest_plugin.py:14: PytestRemovedIn10Warning: _pytest.python.CallSpec2 has been renamed to CallSpec.
  The CallSpec2 alias will be removed in pytest 10.
  Update imports to use CallSpec instead.
  See https://docs.pytest.org/en/stable/deprecations.html#callspec2-renamed
    from _pytest.python import CallSpec2

-- Docs: https://docs.pytest.org/en/stable/how-to/capture-warnings.html
=========================== short test summary info ===========================
FAILED test_solution.py::test_single_character_invalid - KeyError: 'Z'
FAILED test_solution.py::test_invalid_character - KeyError: 'Z'
2 failed, 29 passed, 1 warning in 0.19s
```
</details>

## is_valid_email — failed, пройшло 23/27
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
    ("user@domain.com.", False),
    ("user@domain.com", True),
    ("", False),
    ("  ", False),
    ("user@domain.com ", False),
    ("user@domain.com.", False),
    ("user@domain.com.", False),
    ("user@domain.com", True),
    ("user@domain", True),
    ("user@domain", True),
    ("user@domain", True),
])

def test_is_valid_email(email, expected):
    assert is_valid_email(email) is (expected)


def test_empty_string():
    assert is_valid_email("") is False


def test_whitespace():
    assert is_valid_email(" user@domain.com") is False
    assert is_valid_email("user@domain.com ") is False


def test_single_dot_domain():
    assert is_valid_email("user@domain.") is False


def test_no_at_symbol():
    assert is_valid_email("user@domain") is False


def test_no_domain():
    assert is_valid_email("user@") is False


def test_trailing_dot():
    assert is_valid_email("user@domain.com.") is False
```
<details><summary>вивід pytest</summary>

```
...F..............FFF......
================================== FAILURES ===================================
___________________ test_is_valid_email[user@domain-True0] ____________________
test_solution.py:30: in test_is_valid_email
    assert is_valid_email(email) is (expected)
E   AssertionError: assert False is True
E    +  where False = is_valid_email('user@domain')
___________________ test_is_valid_email[user@domain-True1] ____________________
test_solution.py:30: in test_is_valid_email
    assert is_valid_email(email) is (expected)
E   AssertionError: assert False is True
E    +  where False = is_valid_email('user@domain')
___________________ test_is_valid_email[user@domain-True2] ____________________
test_solution.py:30: in test_is_valid_email
    assert is_valid_email(email) is (expected)
E   AssertionError: assert False is True
E    +  where False = is_valid_email('user@domain')
___________________ test_is_valid_email[user@domain-True3] ____________________
test_solution.py:30: in test_is_valid_email
    assert is_valid_email(email) is (expected)
E   AssertionError: assert False is True
E    +  where False = is_valid_email('user@domain')
============================== warnings summary ===============================
..\..\Packages\PythonSoftwareFoundation.Python.3.13_qbz5n2kfra8p0\LocalCache\local-packages\Python313\site-packages\anyio\pytest_plugin.py:14
  C:\Users\sasab\AppData\Local\Packages\PythonSoftwareFoundation.Python.3.13_qbz5n2kfra8p0\LocalCache\local-packages\Python313\site-packages\anyio\pytest_plugin.py:14: PytestRemovedIn10Warning: _pytest.python.CallSpec2 has been renamed to CallSpec.
  The CallSpec2 alias will be removed in pytest 10.
  Update imports to use CallSpec instead.
  See https://docs.pytest.org/en/stable/deprecations.html#callspec2-renamed
    from _pytest.python import CallSpec2

-- Docs: https://docs.pytest.org/en/stable/how-to/capture-warnings.html
=========================== short test summary info ===========================
FAILED test_solution.py::test_is_valid_email[user@domain-True0] - AssertionEr...
FAILED test_solution.py::test_is_valid_email[user@domain-True1] - AssertionEr...
FAILED test_solution.py::test_is_valid_email[user@domain-True2] - AssertionEr...
FAILED test_solution.py::test_is_valid_email[user@domain-True3] - AssertionEr...
4 failed, 23 passed, 1 warning in 0.18s
```
</details>

## moving_average — failed, пройшло 11/12
```python
import pytest
from solution import *


@pytest.mark.parametrize("values, window, expected", [
    ([1, 2, 3, 4, 5], 2, [1.5, 2.5, 3.5, 4.5]),
    ([1, 2, 3], 1, [1.0, 2.0, 3.0]),
    ([10, 20, 30, 40], 3, [20.0, 30.0]),
    ([1, 2], 1, [1.0, 2.0]),
    ([1, 2, 3, 4], 4, [2.5]),
])
def test_moving_average(values, window, expected):
    result = moving_average(values, window)
    assert result == expected


def test_window_zero_raises():
    with pytest.raises(ValueError, match="window must be positive"):
        moving_average([1, 2, 3], 0)


def test_window_greater_than_length_returns_empty():
    assert moving_average([1, 2], 5) == []


def test_single_element():
    assert moving_average([5], 1) == [5.0]


def test_empty_list():
    assert moving_average([], 1) == []


def test_negative_window():
    with pytest.raises(ValueError, match="window must be positive"):
        moving_average([1, 2, _3], -1)


def test_window_one():
    assert moving_average([1, 2, 3, 4], 1) == [1.0, 2.0, 3.0, 4.0]


def test_large_values():
    assert moving_average([100, 200, 300, 400], 2) == [150.0, 250.0, 350.0]
```
<details><summary>вивід pytest</summary>

```
.........F..
================================== FAILURES ===================================
____________________________ test_negative_window _____________________________
test_solution.py:36: in test_negative_window
    moving_average([1, 2, _3], -1)
                          ^^
E   NameError: name '_3' is not defined
============================== warnings summary ===============================
..\..\Packages\PythonSoftwareFoundation.Python.3.13_qbz5n2kfra8p0\LocalCache\local-packages\Python313\site-packages\anyio\pytest_plugin.py:14
  C:\Users\sasab\AppData\Local\Packages\PythonSoftwareFoundation.Python.3.13_qbz5n2kfra8p0\LocalCache\local-packages\Python313\site-packages\anyio\pytest_plugin.py:14: PytestRemovedIn10Warning: _pytest.python.CallSpec2 has been renamed to CallSpec.
  The CallSpec2 alias will be removed in pytest 10.
  Update imports to use CallSpec instead.
  See https://docs.pytest.org/en/stable/deprecations.html#callspec2-renamed
    from _pytest.python import CallSpec2

-- Docs: https://docs.pytest.org/en/stable/how-to/capture-warnings.html
=========================== short test summary info ===========================
FAILED test_solution.py::test_negative_window - NameError: name '_3' is not d...
1 failed, 11 passed, 1 warning in 0.15s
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


def test_deposit_with_zero_or_negative_amount_raises():
    account = BankAccount("Alice", 100.0)
    with pytest.raises(ValueError, match="deposit must be positive"):
        account.deposit(0.0)
    with pytest.raises(ValueError, match="deposit must be positive"):
        account.deposit(-5.0)


def test_withdraw_positive_amount_returns_new_balance():
    account = Bank_100.0
    result = account.withdraw(25.0)
    assert result == 75.0


@pytest.mark.parametrize("amount", [1.0, 10.5, 50.0])
def test_withdraw_with_positive_amount(amount):
    account = BankAccount("Alice", 100.0)
    result = account.withdraw(amount)
    assert result == 100.0 - amount


def test_withdraw_exceeds_balance_raises():
    account = BankAccount("Alice", 100.0)
    with pytest.raises(ValueError, match="insufficient funds"):
        account.withdraw(150.0)


def test_withdraw_with_zero_or_negative_amount_raises():
    account = BankAccount("Alice", 100.0)
    with pytest.raises(ValueError, match="withdrawal must be positive"):
        account.withdraw(0.0)
    with pytest.raises(ValueError, match="withdrawal must be positive"):
        account.withdraw(-5.0)


def test_balance_is_float():
    account = BankAccount("Alice", 0.0)
    assert isinstance(account.balance, float)


def test_withdraw_returns_updated_balance():
    account = BankAccount("Alice", 50.0)
    result = account.withdraw(10.0)
    assert result == 40.0
```
<details><summary>вивід pytest</summary>

```
Модель повернула некоректний Python (рядок 43: invalid syntax). Натисніть «Виправити» або «Згенерувати» ще раз.
```
</details>
