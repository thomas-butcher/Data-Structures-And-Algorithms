"""Merge sort algorithm."""

from typing import TypeVar, List

T = TypeVar('T')


def merge_sort(data: List[T], left: int = None, right: int = None) -> None:
    """Sort the list in place using merge sort.

    Merge sort is a divide-and-conquer algorithm that divides the list
    into halves, recursively sorts each half, and then merges the sorted
    halves back together.

    Time complexity: O(n log n) in all cases
    Space complexity: O(n) for the auxiliary array
    Stable: Yes

    Args:
        data: The list to sort in place.
        left: Starting index of the subarray (default 0).
        right: Ending index of the subarray (default len(data) - 1).
    """
    if left is None:
        left = 0
    if right is None:
        right = len(data) - 1
    if left < right:
        mid = (left + right) // 2
        merge_sort(data, left, mid)
        merge_sort(data, mid + 1, right)
        _merge(data, left, mid, right)


def _merge(data: List[T], left: int, mid: int, right: int) -> None:
    """Merge two sorted subarrays data[left:mid+1] and data[mid+1:right+1].

    Args:
        data: The list containing the subarrays.
        left: Starting index of the first subarray.
        mid: Ending index of the first subarray.
        right: Ending index of the second subarray.
    """
    left_subarray = data[left:mid + 1]
    right_subarray = data[mid + 1:right + 1]

    i = 0
    j = 0
    k = left

    while i < len(left_subarray) and j < len(right_subarray):
        if left_subarray[i] <= right_subarray[j]:
            data[k] = left_subarray[i]
            i += 1
        else:
            data[k] = right_subarray[j]
            j += 1
        k += 1

    while i < len(left_subarray):
        data[k] = left_subarray[i]
        i += 1
        k += 1

    while j < len(right_subarray):
        data[k] = right_subarray[j]
        j += 1
        k += 1