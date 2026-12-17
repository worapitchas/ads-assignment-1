from __future__ import annotations

def sum_divisible_in_range(low: int, high: int, k: int) -> int:
    """Return the sum of all integers x in [low, high] divisible by k (k > 0)."""
    if low > high:
        return 0
    first_m = -(-low // k)
    last_m = high // k
    if first_m > last_m:
        return 0
    count = last_m - first_m + 1
    return k * count * (first_m + last_m) // 2


def find_balance_point(weights: list[int]) -> int:
    """Return the smallest index i where left sum equals right sum, or -1."""
    total = sum(weights)
    left_sum = 0
    for i, w in enumerate(weights):
        if left_sum == total - left_sum - w:
            return i
        left_sum += w
    return -1


def has_schedule_conflict(slots: list[tuple[int, int]]) -> bool:
    """Return True if any two half-open time slots [start, end) overlap; False otherwise.

    - Each slot is a tuple (start, end) with start < end.
    - Touching boundaries do NOT overlap: (1, 3) and (3, 5) -> False.
    - Identical or partially overlapping slots DO overlap: (2, 5) and (4, 7) -> True.
    - Empty list or a single slot has no conflict (-> False).

    Target Time Complexity: O(n log n)
    """
    # TODO (Commit 5): Implement in O(n log n) time without checking all pairs
    pass
