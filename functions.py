import string


def is_palindrome(text: str) -> bool:
    text = text.lower().replace(" ", "")
    return text == text[::-1]


def fibonacci(n: int) -> int:
    if n < 0:
        raise ValueError("n nie może być ujemne")

    a = 0
    b = 1
    for i in range(n):
        a, b = b, a + b
    return a


def count_vowels(text: str) -> int:
    vowels = "aeiouyąęó"
    count = 0
    for char in text.lower():
        if char in vowels:
            count += 1
    return count


def calculate_discount(price: float, discount: float) -> float:
    if discount < 0 or discount > 1:
        raise ValueError("Zniżka musi być w zakresie 0-1")

    return price * (1 - discount)


def flatten_list(nested_list: list) -> list:
    result = []
    for item in nested_list:
        if isinstance(item, list):
            result.extend(flatten_list(item))
        else:
            result.append(item)
    return result


def word_frequencies(text: str) -> dict:
    text = text.lower()
    for char in string.punctuation:
        text = text.replace(char, " ")

    frequencies = {}
    for word in text.split():
        if word in frequencies:
            frequencies[word] += 1
        else:
            frequencies[word] = 1
    return frequencies


def is_prime(n: int) -> bool:
    if n < 2:
        return False

    for i in range(2, n):
        if n % i == 0:
            return False
    return True
