"""Tree traversal algorithms."""

from dsa.trees.base import Tree, BinaryTree
from typing import TypeVar, Iterator, List, Callable, Optional
from collections import deque
from dsa.stacks_queues import ArrayDeque

T = TypeVar('T')


def preorder(tree: Tree[T]) -> Iterator[T]:
    """Generate elements in preorder (root before children).

    In preorder traversal, we visit the root first, then recursively
    visit each subtree.

    Args:
        tree: The tree to traverse.

    Yields:
        Elements in preorder.
    """
    root = tree.root()
    if root is not None:
        yield from subtree_preorder(tree, root)

def subtree_preorder(tree: Tree[T], p: Tree.Position) -> Iterator[T]:
    """Generate elements in preorder for subtree rooted at p."""
    yield p.element()
    left = tree.left(p)
    if left is not None:
        yield from subtree_preorder(tree, left)
    right = tree.right(p)
    if right is not None:
        yield from subtree_preorder(tree, right)
    
    

def postorder(tree: Tree[T]) -> Iterator[T]:
    """Generate elements in postorder (children before root).

    In postorder traversal, we recursively visit each subtree first,
    then visit the root.

    Args:
        tree: The tree to traverse.

    Yields:
        Elements in postorder.
    """
    root = tree.root()
    if root is not None:
        yield from subtree_postorder(tree, root)

def subtree_postorder(tree: Tree[T], p: Tree.Position) -> Iterator[T]:
    """Generate elements in postorder for subtree rooted at p."""
    left = tree.left(p)
    if left is not None:
        yield from subtree_postorder(tree, left)
    right = tree.right(p)
    if right is not None:
        yield from subtree_postorder(tree, right)
    yield p.element()


def inorder(tree: Tree[T]) -> Iterator[T]:
    """Generate elements in inorder (left, root, right).

    In inorder traversal of a binary tree, we visit the left subtree,
    then the root, then the right subtree.

    Args:
        tree: The binary tree to traverse.

    Yields:
        Elements in inorder.
    """
    root = tree.root()
    if root is not None:
        yield from subtree_inorder(tree, root)

def subtree_inorder(tree: Tree[T], p: Tree.Position) -> Iterator[T]:
    """Generate elements in inorder for subtree rooted at p."""
    left = tree.left(p)
    if left is not None:
        yield from subtree_inorder(tree, left)
    yield p.element()
    right = tree.right(p)
    if right is not None:
        yield from subtree_inorder(tree, right)

def levelorder(tree: Tree[T]) -> Iterator[T]:
    """Generate elements in level order (breadth-first).

    In level order traversal, we visit all nodes at depth 0 (root),
    then all nodes at depth 1, then depth 2, etc.

    Args:
        tree: The tree to traverse.

    Yields:
        Elements in level order.
    """
    root = tree.root()
    queue = ArrayDeque()
    if root is not None:
        queue.add_last(root)
    while len(queue) > 0:
        p = queue.remove_first()
        yield p.element()
        left = tree.left(p)
        if left is not None:
            queue.add_last(left)
        right = tree.right(p)
        if right is not None:
            queue.add_last(right)

