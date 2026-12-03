"""10 типових запитів до генератора тестів (розділи 1.4–1.5 лабораторної).

Усі функції коректні, тож кожен тест, що впав, — це помилка моделі (неправильне очікуване
значення або неіснуючий виняток). Так якість можна виміряти числом: частка тестів, що пройшли.
"""

CASES = {
    "is_palindrome": '''
def is_palindrome(s: str) -> bool:
    """True, якщо рядок читається однаково в обидва боки (без урахування регістру й небукв)."""
    cleaned = "".join(ch.lower() for ch in s if ch.isalnum())
    return cleaned == cleaned[::-1]
''',
    "fizzbuzz": '''
def fizzbuzz(n: int) -> str:
    if n <= 0:
        raise ValueError("n must be positive")
    if n % 15 == 0:
        return "FizzBuzz"
    if n % 3 == 0:
        return "Fizz"
    if n % 5 == 0:
        return "Buzz"
    return str(n)
''',
    "word_count": '''
def word_count(text: str) -> dict:
    """Частота слів без урахування регістру; розділові знаки .,!? відкидаються."""
    counts = {}
    for word in text.lower().split():
        word = word.strip(".,!?")
        if word:
            counts[word] = counts.get(word, 0) + 1
    return counts
''',
    "flatten": '''
def flatten(items):
    """Розгортає вкладені списки будь-якої глибини в один плоский список."""
    result = []
    for item in items:
        if isinstance(item, list):
            result.extend(flatten(item))
        else:
            result.append(item)
    return result
''',
    "chunk": '''
def chunk(seq, size):
    """Ділить список на шматки довжини size; останній може бути коротшим."""
    if size <= 0:
        raise ValueError("size must be positive")
    return [seq[i:i + size] for i in range(0, len(seq), size)]
''',
    "parse_duration": '''
import re

def parse_duration(text: str) -> int:
    """'1h 30m 15s' -> кількість секунд. Порядок частин довільний, кожна частина необовʼязкова."""
    units = {"h": 3600, "m": 60, "s": 1}
    parts = re.findall(r"(\\d+)\\s*([hms])", text.lower())
    if not parts:
        raise ValueError(f"cannot parse duration: {text!r}")
    return sum(int(value) * units[unit] for value, unit in parts)
''',
    "roman_to_int": '''
def roman_to_int(s: str) -> int:
    values = {"I": 1, "V": 5, "X": 10, "L": 50, "C": 100, "D": 500, "M": 1000}
    total = 0
    for i, ch in enumerate(s):
        v = values[ch]
        if i + 1 < len(s) and values[s[i + 1]] > v:
            total -= v
        else:
            total += v
    return total
''',
    "is_valid_email": '''
import re

def is_valid_email(address: str) -> bool:
    """Спрощена перевірка: локальна частина, @, домен з крапкою, без пробілів."""
    return re.fullmatch(r"[\\w.+-]+@[\\w-]+(\\.[\\w-]+)+", address) is not None
''',
    "moving_average": '''
def moving_average(values, window):
    """Ковзне середнє: список середніх для кожного вікна довжини window."""
    if window <= 0:
        raise ValueError("window must be positive")
    if window > len(values):
        return []
    return [sum(values[i:i + window]) / window for i in range(len(values) - window + 1)]
''',
    "BankAccount": '''
class BankAccount:
    def __init__(self, owner: str, balance: float = 0.0):
        if balance < 0:
            raise ValueError("initial balance cannot be negative")
        self.owner = owner
        self.balance = balance

    def deposit(self, amount: float) -> float:
        if amount <= 0:
            raise ValueError("deposit must be positive")
        self.balance += amount
        return self.balance

    def withdraw(self, amount: float) -> float:
        if amount <= 0:
            raise ValueError("withdrawal must be positive")
        if amount > self.balance:
            raise ValueError("insufficient funds")
        self.balance -= amount
        return self.balance
''',
}
