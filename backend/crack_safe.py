import time
from typing import Tuple


def crack_safe(actual_combination: str) -> Tuple[int, float]:
    """
    Identifies the actual 10-digit combination of the safe.

    Returns:
      attempts (int): number of sound tool calls
      time_taken (float): runtime in seconds
    """
    start = time.perf_counter()
    attempts = 0

    def sound_tool(guess: str) -> int:
        nonlocal attempts
        attempts += 1
        return sum(g == a for g, a in zip(guess, actual_combination))

    guess = ["0"] * 10
    baseline = sound_tool("".join(guess))

    for i in range(10):
        original = guess[i]
        found = False

        for d in "123456789":
            guess[i] = d
            score = sound_tool("".join(guess))
            if score == baseline + 1:
                baseline = score
                found = True
                break
            guess[i] = original

        if not found:
            guess[i] = "0"

    time_taken = time.perf_counter() - start
    return attempts, time_taken
