def isdisarium(n: int) -> bool:
    if n < 0:
        return False
    digits = str(n)
    total = sum(int(d) ** i for i, d in enumerate(digits, start=1))
    return total == n
