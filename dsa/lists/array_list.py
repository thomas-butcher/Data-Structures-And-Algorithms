"""Array-based list implementation."""

from dsa.lists.base import Sequence
from typing import TypeVar, Iterator
import ctypes

T = TypeVar('T')


class ArrayList(Sequence[T]):
    """Sequence implementation using a dynamic array.

    *Must* use ctypes array as the underlying storage! Provides O(1) random
    access and O(1) amortized append, but O(n) insertion and deletion
    at arbitrary positions.
    """

    def __init__(self):
        """Create an empty array list."""
        self._n = 0                                 # actual number of elements
        self._capacity = 1         
        self.start = 0              # default capacity for elements
        self.increment = 1
        self._A = self._make_array(self._capacity)  # low level array capacity

    def __getitem__(self, index: int) -> T:
        if not 0 <= index < self._n:
            raise IndexError("invalid index")
        return self._A[index]                       # return item at index

    def __setitem__(self, index: int, value: T) -> None:
        if not 0 <= index < self._n:
            raise IndexError("invalid index")
        self._A[index] = value                       # replace value at index

    def __delitem__(self, index: int) -> None:
        if not 0 <= index < self._n:
            raise IndexError("invalid index")
        for i in range(index, self._n - 1):
            self._A[i] = self._A[i + 1]
        self._A[self._n - 1] = None
        self._n -= 1
        if 0 < self._n == self._capacity // 4:
            self._resize(self._capacity // 2)
        

    def insert(self, index: int, value: T) -> None:
        if not 0 <= index <= self._n:
            raise IndexError("invalid index")
        if self._n == self._capacity:
            self._resize(2 * self._capacity)
        for i in range(self._n, index, -1):
            self._A[i] = self._A[i - 1]
        self._A[index] = value
        self._n += 1

    def __iter__(self) -> Iterator[T]:
        self.current = self.start
        return self
    
    def __next__(self) -> T:
        if self.current < self._n:
            out = self._A[self.current]
            self.current += self.increment
            return out
        else:
            raise StopIteration

    def __len__(self) -> int:
        return self._n                              # return length
    
    def _resize(self, c) -> None:
        B = self._make_array(c)
        for i in range(self._n):
            B[i] = self._A[i]
        self._A = B   
        self._capacity = c                            # makes a new larger array with the same values

    def __iter__(self) -> Iterator[T]:
        for i in range(self._n):
            yield self._A[i]                        # generate iteration of all objects in the array

    def _make_array(self,c):
        return (c * ctypes.py_object) ()            # reserve a memory array length c*32 byte
    
    def append(self, value):
        self.insert(len(self), value)               # adds new element at the end of the arraylist
