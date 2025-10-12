from typing import List

def longest_positive_streak(numbers: List[int]) -> int:
    """
    Implement longest_positive_streak to return the longest run of consecutive
    positive integers, 0 or negatives break streak, empty list returns 0
    """
    max_streak = 0
    current_streak = 0
    for num in numbers:
        if num > 0:
            current_streak += 1
        else:
            if current_streak > max_streak:
                max_streak = current_streak
            current_streak = 0
    if current_streak > max_streak:
        max_streak = current_streak
    return max_streak
