"""Binary heap implementation of a priority queue."""

from dsa.priority_queues.base import PriorityQueue
from typing import TypeVar, Tuple, List
from dsa.lists.array_list import ArrayList

K = TypeVar('K')
V = TypeVar('V')


class Heap(PriorityQueue[K, V]):
    """Priority queue implementation using a binary heap.

    A binary heap is a complete binary tree stored in an array where
    each node's key is less than or equal to its children's keys
    (min-heap property).

    Array representation:
        - Root is at index 0
        - For node at index i:
            - Parent is at (i - 1) // 2
            - Left child is at 2 * i + 1
            - Right child is at 2 * i + 2
    """

    def __init__(self):
        """Create an empty heap."""
        self._heap = ArrayList()
        self._n = 0
        

    def __len__(self) -> int:
        return self._n

    def add(self, key: K, value: V) -> None:
        self._heap.append((key, value))
        self._n += 1
        self._upheap(self._n - 1)

    def min(self) -> Tuple[K, V]:
        return self._heap[0]

    def remove_min(self) -> Tuple[K, V]:
        temp = self._heap[0]
        self._swap(0, self._n - 1)
        del self._heap[self._n - 1]
        self._n -= 1
        self._downheap(0)
        return temp


    def _parent(self, i: int) -> int:
        """Return the index of the parent of index i."""
        return (i - 1) // 2

    def _left(self, i: int) -> int:
        """Return the index of the left child of index i."""
        return 2 * i + 1

    def _right(self, i: int) -> int:
        """Return the index of the right child of index i."""
        return 2 * i + 2

    def _has_left(self, i: int) -> bool:
        """Return True if index i has a left child."""
        return self._left(i) < self._n

    def _has_right(self, i: int) -> bool:
        """Return True if index i has a right child."""
        return self._right(i) < self._n

    def _swap(self, i: int, j: int) -> None:
        """Swap the elements at indices i and j."""
        temp = self._heap[i]
        self._heap[i] = self._heap[j]
        self._heap[j] = temp

    def _upheap(self, i: int) -> None:
        """Move the element at index i up to restore heap property."""
        if i == 0:
            return
        if self._heap[i][0] < self._heap[self._parent(i)][0]:
            self._swap(i, self._parent(i))
            self._upheap(self._parent(i))
        else:
            return

    def _downheap(self, i: int) -> None:
        """Move the element at index i down to restore heap property."""
        low = i
        if self._has_left(i):
            if self._heap[self._left(i)][0] < self._heap[low][0]:
                low = self._left(i)
        if self._has_right(i):
            if self._heap[self._right(i)][0] < self._heap[low][0]:
                low = self._right(i)
        if low != i:
            self._swap(i, low)
            self._downheap(low)

