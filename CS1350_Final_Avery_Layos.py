import re

#problem 1
def word_count(text):
    counts = {}
    for word in text.lower().split():
        counts[word] = counts.get(word, 0) + 1
    return counts

print(word_count("The cat and the hat and THE bat"))
print(word_count(""))


#problem 2
a = ["Yesterday", "Imagine", "Hello", "Imagine"]
b = ["Hello", "Respect", "Yesterday", "Jolene"]

def compare_playlists(a, b):
    a = set(a)
    b = set(b)
    return {
        "both": sorted(a & b),
        "only_a": sorted(a - b),
        "only_b": sorted(b - a),
    }

print(compare_playlists(
    ["Yesterday", "Imagine", "Hello", "Imagine"],
    ["Hello", "Respect", "Yesterday", "Jolene"]
))

#problem 3
def find_phone_numbers(text):
    return re.findall(r"\d{3}-\d{3}-\d{4}", text)

text = """
Call 303-555-1234 or 720-555-9876 after 5pm.
Office ext. 4521, old fax 303-555-12.
"""

print(find_phone_numbers(text))
print(find_phone_numbers("no numbers here"))

#problem 4
class BankAccount:
    def __init__(self, owner: str, balance: float = 0):
        if balance < 0:
            raise ValueError("Balance cannot be negative")
        self.owner = owner
        self.balance = balance

    def deposit(self, amount):
        if amount <= 0:
            raise ValueError("Deposit amount must be positive")
        self.balance += amount

    def withdraw(self, amount):
        if amount <= 0:
            raise ValueError("Withdrawal amount must be positive")
        if amount > self.balance:
            raise ValueError("Insufficient funds")
        self.balance -= amount

    def __repr__(self):
        return f"BankAccount('{self.owner}', {self.balance:.2f})"

acct = BankAccount("Ann", 100)
acct.deposit(50)
acct.withdraw(30)
print(acct.balance)   # 120
print(acct)

#problem 5
def sum_digits(n):
    if n == 0:
        return 0
    return n % 10 + sum_digits(n // 10)

print(sum_digits(1234))
print(sum_digits(9045))
print(sum_digits(7))
print(sum_digits(0))