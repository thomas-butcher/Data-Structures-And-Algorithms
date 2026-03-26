"""Binary search tree implementation of a map."""

from dsa.maps.base import Map
from typing import TypeVar, Iterator, Optional

K = TypeVar('K')
V = TypeVar('V')


class BSTMap(Map[K, V]):
    """Map implementation using an unbalanced binary search tree.

    Each node contains a key-value pair. The BST property ensures that
    for each node, all keys in the left subtree are less than the node's
    key, and all keys in the right subtree are greater.

    Note: This unbalanced implementation has O(n) worst-case time complexity
    for all operations when the tree becomes degenerate (e.g., inserting
    sorted keys). See RBTreeMap for a balanced alternative.
    """

    class _Node:
        """A node in the binary search tree."""
        __slots__ = '_key', '_value', '_left', '_right', '_parent'

        def __init__(self, key: K, value: V,
                     parent: Optional['BSTMap._Node'] = None):
            self._key = key
            self._value = value
            self._left: Optional['BSTMap._Node'] = None
            self._right: Optional['BSTMap._Node'] = None
            self._parent = parent

    def __init__(self):
        """Create an empty BST map."""
        self._root: Optional['BSTMap._Node'] = None
        self._n = 0

    def __len__(self) -> int:
        return self._n

    def __getitem__(self, key: K) -> V:
        node = self._search(key, self._root)
        if node is None:
            raise KeyError(f"Key not found.")
        return node._value

    def __setitem__(self, key: K, value: V) -> None:
        if self._root is None:
            self._root = self._Node(key, value)
            self._n += 1
            return
        self._add(self._root, key, value)

    def _add(self, node: _Node, key: K, value: V) -> None:
        """Insert or update a key-value pair in the subtree rooted at node."""
        current = node
        while True:
            if key == current._key:
                current._value = value
                return
            if key < current._key:
                if current._left is None:
                    current._left = self._Node(key, value, parent=current)
                    self._n += 1
                    return
                current = current._left
            else:
                if current._right is None:
                    current._right = self._Node(key, value, parent=current)
                    self._n += 1
                    return
                current = current._right

    def __delitem__(self, key: K) -> None:
        node = self._search(key, self._root)
        if node is None:
            raise KeyError(f"Key not found.")
        self._remove(node)

    def __contains__(self, key: K) -> bool:
        node = self._search(key, self._root)
        return node is not None

    def __iter__(self) -> Iterator[K]:
        yield from self._inorder(self._root)

    def _search(self, key: K, node: Optional[_Node]) -> Optional[_Node]:
        """Search for a node with the given key starting from node.

        Returns the node if found, or None if not found.
        """
        if node is None:
            return None
        if key == node._key:
            return node
        elif key < node._key:
            return self._search(key, node._left)
        else:
            return self._search(key, node._right)

    def _subtree_min(self, node: _Node) -> _Node:
        """Return the node with minimum key in subtree rooted at node."""
        current = node
        while current._left is not None:
            current = current._left
        return current

    def _subtree_max(self, node: _Node) -> _Node:
        """Return the node with maximum key in subtree rooted at node."""
        current = node
        while current._right is not None:
            current = current._right
        return current

    def _swap(self, u: _Node, v: Optional[_Node]) -> None:
        """Replace subtree rooted at u with subtree rooted at v."""
        if u._parent is None:
            self._root = v
        elif u is u._parent._left:
            u._parent._left = v
        else:
            u._parent._right = v
        if v is not None:
            v._parent = u._parent

    def _remove(self, node: _Node) -> None:
        """Remove node from the tree and update map size."""
        if node._left is None:
            self._swap(node, node._right)
        elif node._right is None:
            self._swap(node, node._left)
        else:
            child = self._subtree_min(node._right)
            if child._parent is not node:
                self._swap(child, child._right)
                child._right = node._right
                if child._right is not None:
                    child._right._parent = child
            self._swap(node, child)
            child._left = node._left
            if child._left is not None:
                child._left._parent = child

        self._n -= 1

    def _inorder(self, node: Optional[_Node]) -> Iterator[K]:
        """Yield keys from subtree rooted at node in sorted order."""
        if node is None:
            return
        yield from self._inorder(node._left)
        yield node._key
        yield from self._inorder(node._right)
