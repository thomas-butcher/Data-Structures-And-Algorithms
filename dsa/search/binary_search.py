"""Binary search algorithm."""

from typing import TypeVar, List, Optional

T = TypeVar('T')


def binary_search(data: List[T], target: T) -> Optional[int]:
    low = 0
    high = len(data) - 1
    while low <= high:
        mid = (low + high) // 2
        if data[mid] == target:
            return mid
        elif data[mid] < target:
            low = mid + 1
        else:
            high = mid - 1


def binary_search_recursive(data: List[T], target: T) -> Optional[int]:
    """Search for target in a sorted list using recursive binary search.

    This is the recursive implementation of binary search.

    Time complexity: O(log n)
    Space complexity: O(log n) due to recursion stack

    Args:
        data: A sorted list to search.
        target: The value to search for.

    Returns:
        The index of target if found, None otherwise.
    """
    return _binary_search_helper(data, target, 0, len(data) - 1)

def _binary_search_helper(data: List[T], target: T, low: int, high: int) -> Optional[int]:
    """Recursive helper for binary search.

    Args:
        data: A sorted list to search.
        target: The value to search for.
        low: The lower bound of the search range (inclusive).
        high: The upper bound of the search range (inclusive).

    Returns:
        The index of target if found, None otherwise.
    """
    if low > high:
        return None
    mid = (low + high) // 2
    mid_element = data[mid]
    if mid_element == target:
        return mid
    elif mid_element > target:
        return _binary_search_helper(data, target, low, mid - 1)
    else:
        return _binary_search_helper(data, target, mid + 1, high)


def bisect_left(data: List[T], target: T) -> int:
    """Find the leftmost insertion point for target in a sorted list.

    Returns the index where target should be inserted to maintain sorted order.
    If target is already present, the insertion point is before (to the left of)
    any existing entries.

    Time complexity: O(log n)
    Space complexity: O(1)

    Args:
        data: A sorted list.
        target: The value to find the insertion point for.

    Returns:
        The leftmost index where target can be inserted.
    """
    low = 0
    high = len(data) - 1
    while low <= high:
        mid = (low + high) //2
        if target <= data[mid]:
            high = mid - 1
        else:
            low = mid + 1
    return low


        



def bisect_right(data: List[T], target: T) -> int:
    """Find the rightmost insertion point for target in a sorted list.

    Returns the index where target should be inserted to maintain sorted order.
    If target is already present, the insertion point is after (to the right of)
    any existing entries.

    Time complexity: O(log n)
    Space complexity: O(1)

    Args:
        data: A sorted list.
        target: The value to find the insertion point for.

    Returns:
        The rightmost index where target can be inserted.
    """
    low = 0
    high = len(data) - 1
    while low <= high:
        mid = (low + high) //2
        if target < data[mid]:
            high = mid - 1
        else:
            low = mid + 1
    return low