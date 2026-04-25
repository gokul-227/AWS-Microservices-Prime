from typing import List

def generate_primes_in_range(start: int, end: int) -> List[int]:
    if end < 2: return []
    actual_start = max(2, start)
    if actual_start > end: return []
    sieve = [True] * (end + 1)
    sieve[0] = sieve[1] = False
    for p in range(2, int(end**0.5) + 1):
        if sieve[p]:
            for i in range(p * p, end + 1, p):
                sieve[i] = False
    return [p for p in range(actual_start, end + 1) if sieve[p]]
