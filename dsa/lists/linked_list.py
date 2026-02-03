"""Linked list implementation."""

from dsa.lists.base import Sequence
from typing import TypeVar, Iterator, Optional

T = TypeVar('T')


class LinkedList(Sequence[T]):
    """Sequence implementation using a doubly linked list.

    Each element is stored in a node containing the value and references
    to the previous and next nodes. Provides O(1) insertion/deletion at
    known positions but O(n) random access.
    """

    class _Node:
        """A node in the doubly linked list."""
        __slots__ = '_element', '_prev', '_next'

        def __init__(self, element: T, prev: Optional['LinkedList._Node'] = None,
                     next: Optional['LinkedList._Node'] = None):
            self._element = element
            self._next = next

        def set_value(self, element: T) -> None:
            self._element = element

        def get_value(self) -> T:
            return self._element
        
        def set_next(self, next: Optional['LinkedList._Node']) -> None:
            self._next = next

        def get_next(self) -> Optional['LinkedList._Node']:
            return self._next

    def __init__(self):
        """Create an empty linked list."""
        self._head = None
        self._tail = None
        self._n = 0

    def append(self, value: T) -> None:
        new_node = self._Node(value)
        if self._n == 0:
            self._head = new_node
            self._tail = new_node
        else:
            self._tail._next = new_node
            self._tail = new_node
        self._n += 1

    def __getitem__(self, index: int) -> T:
        if not 0 <= index < self._n:
            raise IndexError("index out of bounds")
        cur = self._head
        for i in range(index):
            cur = cur._next
        return cur._element

    def __setitem__(self, index: int, value: T) -> None:
        if not 0 <= index < self._n:
            raise IndexError("index out of bounds")
        cur = self._head
        for i in range(index):
            cur = cur._next
        cur._element = value

    def __delitem__(self, index: int) -> None:
        if not 0 <= index < self._n:
            raise IndexError("index out of bounds")
        cur = self._head
        if index == 0:
            self._head = cur._next
            if self._n == 1:
                self._tail = None
        else:
            for i in range(index - 1):
                cur = cur._next
            cur._next = cur._next._next
            if index == self._n - 1:
                self._tail = cur
        self._n -= 1

    def insert(self, index: int, value: T) -> None:
        if not 0 <= index <= self._n:
            raise IndexError("index out of bounds")
        new_node = self._Node(value)
        if index == 0:
            new_node._next = self._head
            self._head = new_node
        elif index == self._n:
            self._tail._next = new_node
            self._tail = new_node
        else:
            cur = self._head
            for i in range(index - 1):
                cur = cur._next
            new_node._next = cur._next
            cur._next = new_node
        self._n += 1

    def __len__(self) -> int:
        return self._n

    def is_empty(self) -> bool:
        return self._n == 0
    
    def __iter__(self) -> Iterator[T]:
        cur = self._head
        while cur is not None:
            yield cur._element
            cur = cur._next
    
