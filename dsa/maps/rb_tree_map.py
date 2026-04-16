"""Red-black tree implementation of a map."""
from dsa.maps.base import Map
from typing import TypeVar, Iterator, Optional

K = TypeVar('K')
V = TypeVar('V')


class RBTreeMap(Map[K, V]):
    """Map implementation using a red-black tree.

    A left-leaning red-black tree is a self-balancing binary search tree where each
    node has a color (red or black) and the tree maintains the following
    properties:
        1. Every node is either red or black
        2. The root is black
        3. All red links lean left
        4. We cannot have two red links in a row
        5. A node may not have two red links as children
        5. All paths from a node to descendant leaves contain the same
           number of black nodes

    These properties ensure O(log n) time for search, insert, and delete.
    """

    RED = True
    BLACK = False

    class _Node:
        """A node in the red-black tree."""
        __slots__ = '_key', '_value', '_left', '_right', '_parent', '_color'

        def __init__(self, key: K, value: V, color: bool = True,
                     parent: Optional['RBTreeMap._Node'] = None):
            self._key = key
            self._value = value
            self._color = color  # True = RED, False = BLACK
            self._left: Optional['RBTreeMap._Node'] = None
            self._right: Optional['RBTreeMap._Node'] = None
            self._parent = parent

    def __init__(self):
        """Create an empty red-black tree map."""
        self._rbtm = None
        self._root = None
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
            self._root._color = self.BLACK
            self._n += 1
            return
        self._add(self._root, key, value)

    def __contains__(self, key: K) -> bool:
        node = self._search(key, self._root)
        return node is not None

    def __iter__(self) -> Iterator[K]:
        yield from self._inorder(self._root)

    def _inorder(self, node: Optional[_Node]) -> Iterator[K]:
        """Yield keys from subtree rooted at node in sorted order."""
        if node is None:
            return
        yield from self._inorder(node._left)
        yield node._key
        yield from self._inorder(node._right)

    def __delitem__(self, key: K) -> None:
        node = self._search(key, self._root)
        if node is None:
            raise KeyError(f"Key not found.")
        self._remove(node)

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
        """Remove node from the tree and restore red-black properties."""
        # Two-child case: copy successor's data, then delete the successor
        if node._left is not None and node._right is not None:
            successor = self._subtree_min(node._right)
            node._key = successor._key
            node._value = successor._value
            node = successor

        # Node now has at most one child
        child = node._left if node._left is not None else node._right

        if child is not None:
            self._swap(node, child)
            self._n -= 1
            if node._color == self.BLACK:
                if child._color == self.RED:
                    child._color = self.BLACK
                else:
                    self._fix_delete(child)
        elif node._parent is None:
            self._root = None
            self._n -= 1
        else:
            if node._color == self.BLACK:
                self._fix_delete(node)
            if node is node._parent._left:
                node._parent._left = None
            else:
                node._parent._right = None
            self._n -= 1

    def _fix_delete(self, node: _Node) -> None:
        """Restore red-black properties after deletion."""
        while node is not self._root and node._color == self.BLACK:
            parent = node._parent

            if node is parent._left:
                sibling = parent._right

                if self._is_red(sibling):
                    sibling._color = self.BLACK
                    parent._color = self.RED
                    self._rotate_left(parent)
                    sibling = parent._right

                if (not self._is_red(sibling._left)
                        and not self._is_red(sibling._right)):
                    sibling._color = self.RED
                    node = parent
                else:
                    if not self._is_red(sibling._right):
                        sibling._left._color = self.BLACK
                        sibling._color = self.RED
                        self._rotate_right(sibling)
                        sibling = parent._right

                    sibling._color = parent._color
                    parent._color = self.BLACK
                    if sibling._right is not None:
                        sibling._right._color = self.BLACK
                    self._rotate_left(parent)
                    node = self._root
            else:
                sibling = parent._left

                if self._is_red(sibling):
                    sibling._color = self.BLACK
                    parent._color = self.RED
                    self._rotate_right(parent)
                    sibling = parent._left

                if (not self._is_red(sibling._right)
                        and not self._is_red(sibling._left)):
                    sibling._color = self.RED
                    node = parent
                else:
                    if not self._is_red(sibling._left):
                        sibling._right._color = self.BLACK
                        sibling._color = self.RED
                        self._rotate_left(sibling)
                        sibling = parent._left

                    sibling._color = parent._color
                    parent._color = self.BLACK
                    if sibling._left is not None:
                        sibling._left._color = self.BLACK
                    self._rotate_right(parent)
                    node = self._root

        node._color = self.BLACK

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

    def _add(self, node: _Node, key: K, value: V) -> None:
        """Insert or update a key-value pair in the subtree rooted at node."""
        current = node
        while True:
            if key == current._key:
                current._value = value
                return
            if key < current._key:
                if current._left is None:
                    current._left = self._Node(key, value, color=self.RED, parent=current)
                    self._n += 1
                    self._fix_insert(current._left)
                    return
                current = current._left
            else:
                if current._right is None:
                    current._right = self._Node(key, value, color=self.RED, parent=current)
                    self._n += 1
                    self._fix_insert(current._right)
                    return
                current = current._right
                
    def _is_red(self, node: Optional[_Node]) -> bool:
        """Return True if node is red (None nodes are considered black)."""
        return node is not None and node._color == self.RED

    def _rotate_left(self, node: _Node) -> None:
        """Perform a left rotation around the given node."""
        right_child = node._right
        node._right = right_child._left
        if right_child._left is not None:
            right_child._left._parent = node
        right_child._parent = node._parent
        if node._parent is None:
            self._root = right_child
        elif node == node._parent._left:
            node._parent._left = right_child
        else:
            node._parent._right = right_child
        right_child._left = node
        node._parent = right_child

    def _rotate_right(self, node: _Node) -> None:
        """Perform a right rotation around the given node."""
        left_child = node._left
        node._left = left_child._right
        if left_child._right is not None:
            left_child._right._parent = node
        left_child._parent = node._parent
        if node._parent is None:
            self._root = left_child
        elif node == node._parent._right:
            node._parent._right = left_child
        else:
            node._parent._left = left_child
        left_child._right = node
        node._parent = left_child

    def _fix_insert(self, node: _Node) -> None:
        """Restore red-black properties after insertion."""
        while node is not self._root and self._is_red(node._parent):
            parent = node._parent
            grandparent = parent._parent
            if grandparent is None:
                break

            if parent is grandparent._left:
                parent_sibling = grandparent._right

                if self._is_red(parent_sibling):
                    parent._color = self.BLACK
                    parent_sibling._color = self.BLACK
                    grandparent._color = self.RED
                    node = grandparent
                else:
                    if node is parent._right:
                        node = parent
                        self._rotate_left(node)
                        parent = node._parent
                        grandparent = parent._parent

                    parent._color = self.BLACK
                    grandparent._color = self.RED
                    self._rotate_right(grandparent)
            else:
                parent_sibling = grandparent._left

                if self._is_red(parent_sibling):
                    parent._color = self.BLACK
                    parent_sibling._color = self.BLACK
                    grandparent._color = self.RED
                    node = grandparent
                else:
                    if node is parent._left:
                        node = parent
                        self._rotate_right(node)
                        parent = node._parent
                        grandparent = parent._parent

                    parent._color = self.BLACK
                    grandparent._color = self.RED
                    self._rotate_left(grandparent)

        if self._root is not None:
            self._root._color = self.BLACK
