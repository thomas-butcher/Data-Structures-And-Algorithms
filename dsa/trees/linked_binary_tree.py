"""Linked structure implementation of a binary tree."""

from dsa.trees.base import BinaryTree, Tree
from typing import TypeVar, Optional, Iterator

T = TypeVar('T')


class LinkedBinaryTree(BinaryTree[T]):
    """Binary tree implementation using a linked structure.

    Each node contains an element and references to parent, left child,
    and right child nodes.
    """

    class _Node:
        """Lightweight node class for storing tree elements."""
        __slots__ = '_element', '_parent', '_left', '_right'

        def __init__(self, element: T,
                     parent: Optional['LinkedBinaryTree._Node'] = None,
                     left: Optional['LinkedBinaryTree._Node'] = None,
                     right: Optional['LinkedBinaryTree._Node'] = None):
            self._element = element
            self._parent = parent
            self._left = left
            self._right = right

        def get_element(self) -> T:
            return self._element
        
        def set_element(self, element: T) -> None:
            self._element = element

        def get_parent(self) -> Optional['LinkedBinaryTree._Node']:
            return self._parent
        
        def set_parent(self, parent: Optional['LinkedBinaryTree._Node']) -> None:
            self._parent = parent

        def get_left(self) -> Optional['LinkedBinaryTree._Node']:
            return self._left
        
        def set_left(self, left: Optional['LinkedBinaryTree._Node']) -> None:
            self._left = left

        def get_right(self) -> Optional['LinkedBinaryTree._Node']:
            return self._right
        
        def set_right(self, right: Optional['LinkedBinaryTree._Node']) -> None:
            self._right = right

    class Position(Tree.Position):
        """An abstraction representing the location of a single element."""

        def __init__(self, container: 'LinkedBinaryTree', node: 'LinkedBinaryTree._Node'):
            """Constructor should not be invoked by user."""
            self._container = container
            self._node = node

        def element(self) -> T:
            return self._node.get_element()

        def __eq__(self, other: object) -> bool:
            return self._node is other._node and self._container is other._container
        
        def get_container(self) -> 'LinkedBinaryTree':
            return self._container
        
        def set_container(self, container: 'LinkedBinaryTree') -> None:
            self._container = container

        def get_node(self) -> 'LinkedBinaryTree._Node':
            return self._node
        
        def set_node(self, node: 'LinkedBinaryTree._Node') -> None:
            self._node = node
        
        def set_parent(self, parent: Optional['LinkedBinaryTree._Node']) -> None:
            self._node.set_parent(parent)

    def _validate(self, p: Tree.Position) -> _Node:
        """Return associated node if position is valid."""
        if p.get_container() is not self:
            raise ValueError('Position does not belong to this tree')
        if p.get_node() is None:
            raise ValueError('Position is no longer valid')
        return p.get_node()

    def _make_position(self, node: Optional[_Node]) -> Optional[Position]:
        """Return Position instance for given node (or None if no node)."""
        if node is None:
            return None
        else:
            return self.Position(self, node)

    def __init__(self):
        self._root = None
        self._n = 0
        

    def __len__(self) -> int:
        return self._n

    def root(self) -> Optional[Position]:
        return self._make_position(self._root)

    def parent(self, p: Tree.Position) -> Optional[Position]:
        node = self._validate(p)
        return self._make_position(node.get_parent())

    def left(self, p: Tree.Position) -> Optional[Position]:
        node = self._validate(p)
        return self._make_position(node.get_left())

    def right(self, p: Tree.Position) -> Optional[Position]:
        node = self._validate(p)
        return self._make_position(node.get_right())

    def add_root(self, e: T) -> Position:
        """Place element e at the root of an empty tree and return new Position.

        Raises:
            ValueError: If tree is not empty.
        """

        if self._root is not None:
            raise ValueError('Root already exists')
        else:
            self._root = self._Node(e)
            self._n = 1
            return self._make_position(self._root)

    def add_left(self, p: Tree.Position, e: T) -> Position:
        if self.left(p) is not None:
            raise ValueError('Left child already exists')
        else:
            node = self._validate(p)
            node.set_left(self._Node(e, parent=node))
            self._n += 1
            return self._make_position(node.get_left())


    def add_right(self, p: Tree.Position, e: T) -> Position:
        if self.right(p) is not None:
            raise ValueError('Right child already exists')
        else:
            node = self._validate(p)
            node.set_right(self._Node(e, parent=node))
            self._n += 1
            return self._make_position(node.get_right())

    def replace(self, p: Tree.Position, e: T) -> T:
        """Replace the element at position p with e and return old element.

        Args:
            p: A position in this tree.
            e: The new element to store.

        Returns:
            The element that was replaced.
        """
        temp = self._validate(p).get_element()
        self._validate(p).set_element(e)
        return temp

    def delete(self, p: Tree.Position) -> T:
        """Delete the node at position p and replace it with its child, if any.

        Returns:
            The element that was stored at position p.

        Raises:
            ValueError: If position p is invalid or has two children.
        """
        node = self._validate(p)
        if self.left(p) is not None and self.right(p) is not None:
            raise ValueError('Position has two children')
        
        if self.left(p) is not None:
            child = self.left(p) 
        else:
            child = self.right(p)
        
        if child is not None:
            child_node = child.get_node() 
        else:
            child_node = None
        
        if child_node is not None:
            child_node.set_parent(node.get_parent())
        
        if node.get_parent() is None:
            self._root = child_node
        else:
            parent_node = node.get_parent()
            if parent_node.get_left() is node:
                parent_node.set_left(child_node)
            else:
                parent_node.set_right(child_node)
        
        self._n -= 1
        return node.get_element()

    def attach(self, p: Tree.Position, t1: 'LinkedBinaryTree', t2: 'LinkedBinaryTree') -> None:
        """Attach trees t1 and t2 as left and right subtrees of leaf p.

        Args:
            p: A leaf position in this tree.
            t1: A LinkedBinaryTree to attach as left subtree.
            t2: A LinkedBinaryTree to attach as right subtree.

        Raises:
            ValueError: If p is not a leaf.
            TypeError: If t1 or t2 is not a LinkedBinaryTree.
        """
        if not self.is_leaf(p):
            raise ValueError('Position must be a leaf')
        if not isinstance(t1, LinkedBinaryTree) or not isinstance(t2, LinkedBinaryTree):
            raise TypeError('t1 and t2 must be LinkedBinaryTree instances')
        node = self._validate(p)
        if not t1.is_empty():
            t1._root.set_parent(node)
            node.set_left(t1._root)
            self._n += len(t1)
            t1._root = None
            t1._n = 0
        if not t2.is_empty():
            t2._root.set_parent(node)
            node.set_right(t2._root)
            self._n += len(t2)
            t2._root = None
            t2._n = 0
        
