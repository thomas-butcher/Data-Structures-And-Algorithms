"""Array-based stack implementation."""

from dsa.stacks_queues.base import Stack
from typing import TypeVar
import ctypes
from dsa.lists.array_list import ArrayList

T = TypeVar('T')


class ArrayStack(Stack[T]):
    """Stack implementation using a Python list as underlying storage."""

    def __init__(self):
        self._L = ArrayList()

    def push(self, item: T) -> None:
        self._L.append(item)

    def pop(self) -> T:
       if len(self._L) == 0:
            raise IndexError("pop from empty stack")
       a = self.top()
       del self._L[len(self._L) - 1]
       return a

    def top(self) -> T:
        if len(self._L) == 0:
            raise IndexError("empty stack")
        return self._L[(len(self._L) - 1)]

    def __len__(self) -> int:
        return len(self._L)

    def _make_array(self,c):
        return (c * ctypes.py_object) ()
