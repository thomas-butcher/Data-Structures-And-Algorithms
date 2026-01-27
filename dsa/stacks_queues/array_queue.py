"""Array-based queue implementation."""

from dsa.stacks_queues.base import Queue
from typing import TypeVar
import ctypes
from dsa.lists.array_list import ArrayList

T = TypeVar('T')


class ArrayQueue(Queue[T]):
    """Queue implementation using a circular array.

    Uses a fixed-size array with front and back indices that wrap around.
    The array is resized when capacity is reached.
    """

    DEFAULT_CAPACITY = 10

    def __init__(self):
        self._Q = self._make_array(ArrayQueue.DEFAULT_CAPACITY)
        self._capacity = ArrayQueue.DEFAULT_CAPACITY
        self._f = 0
        self._n = 0

    def enqueue(self, item):
        if self._n == self._capacity:
            self._resize(2 * self._capacity)
        self._Q[(self._f + self._n) % self._capacity] = item
        self._n += 1

    def dequeue(self):
        if self.is_empty():
            raise IndexError("queue is empty")
        result = self._Q[self._f]
        self._Q[self._f] = None
        self._f = (self._f + 1) % self._capacity
        self._n -= 1
        return result

    def front(self) -> T:
        if self.is_empty():
            raise IndexError("queue is empty")
        return self._Q[self._f]

    def __len__(self) -> int:
        return self._n
        
    def _resize(self, c):
        B = self._make_array(c)
        for i in range(self._n):
            B[i] = self._Q[(self._f + i) % self._capacity]
        self._Q = B
        self._f = 0
        self._capacity = c

    def is_empty(self) -> bool:
        return self._n == 0

    def _make_array(self, c):
        return (c * ctypes.py_object) ()    