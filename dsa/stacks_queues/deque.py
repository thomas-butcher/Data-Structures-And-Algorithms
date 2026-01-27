"""Array-based deque implementation."""

from dsa.stacks_queues.base import Deque
from typing import TypeVar
import ctypes

T = TypeVar('T')


class ArrayDeque(Deque[T]):
    """Deque implementation using a circular array.

    Uses a fixed-size array with front and back indices that wrap around.
    The array is resized when capacity is reached.
    """

    DEFAULT_CAPACITY = 10

    def __init__(self):
        self._Q = self._make_array(ArrayDeque.DEFAULT_CAPACITY)
        self._capacity = ArrayDeque.DEFAULT_CAPACITY
        self._f = 0
        self._l = 0
        self._n = 0

    def add_first(self, item: T) -> None:
        if self._n == self._capacity:
            self._resize(2 * self._capacity)
        self._f = (self._f - 1) % self._capacity
        self._Q[self._f] = item
        self._n += 1

    def add_last(self, item: T) -> None:
        if self._n == self._capacity:
            self._resize(2 * self._capacity)
        self._Q[(self._f + self._n) % self._capacity] = item
        self._l = (self._f + self._n) % self._capacity
        self._n += 1

    def remove_first(self) -> T:
        if self.is_empty():
            raise Exception("queue is empty")
        result = self._Q[self._f]
        self._Q[self._f] = None
        self._f = (self._f + 1) % self._capacity
        self._n -= 1
        return result

    def remove_last(self) -> T:
        if self.is_empty():
            raise Exception("queue is empty")
        result = self._Q[self._l]
        self._Q[self._l] = None
        self._l = (self._l - 1) % self._capacity
        self._n -= 1
        return result

    def first(self) -> T:
        return self._Q[self._f]

    def last(self) -> T:
        return self._Q[self._l]

    def __len__(self) -> int:
        return self._n
    
    def is_empty(self) -> bool:
        return self._n == 0
    
    def _resize(self, c):
        raise NotImplementedError
    
    def _make_array(self,c):
        return (c * ctypes.py_object) ()
