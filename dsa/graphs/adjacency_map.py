"""Adjacency map implementation of a graph."""

from dsa.graphs.base import Graph
from typing import TypeVar, Iterator, Optional, Tuple

V = TypeVar('V')
E = TypeVar('E')


class AdjacencyMapGraph(Graph[V, E]):
    """Graph implementation using an adjacency map.

    Each vertex maintains a dictionary mapping adjacent vertices to
    the edges connecting them. This provides O(1) edge lookup between
    any two vertices.

    Supports both directed and undirected graphs.
    """

    class _Vertex(Graph.Vertex):
        """Vertex implementation for AdjacencyMapGraph."""
        __slots__ = '_element'

        def __init__(self, element: V):
            self._element = element

        def element(self) -> V:
            return self._element

        def __eq__(self, other: object) -> bool:
            if not isinstance(other, AdjacencyMapGraph._Vertex):
                return False
            return self._element == other._element

        def __hash__(self) -> int:
            return hash(self._element)
        
    class _Edge(Graph.Edge):
        """Edge implementation for AdjacencyMapGraph."""
        __slots__ = '_element', '_origin', '_destination'

        def __init__(self, origin: 'AdjacencyMapGraph._Vertex',
                     destination: 'AdjacencyMapGraph._Vertex',
                     element: E):
            self._element = element
            self._origin = origin
            self._destination = destination

        def element(self) -> E:
            return self._element

        def endpoints(self) -> Tuple[Graph.Vertex, Graph.Vertex]:
            return (self._origin, self._destination)

        def opposite(self, v: Graph.Vertex) -> Graph.Vertex:
            if v == self._origin:
                return self._destination
            elif v == self._destination:
                return self._origin
            else:
                raise ValueError("v is not incident to this edge")

        def __eq__(self, other: object) -> bool:
            if not isinstance(other, AdjacencyMapGraph._Edge):
                return False
            return (self._origin == other._origin and
                    self._destination == other._destination and
                    self._element == other._element)

        def __hash__(self) -> int:
            return hash((self._origin, self._destination, self._element))

    def __init__(self, directed: bool = False):
        """Create an empty graph.

        Args:
            directed: True for a directed graph, False for undirected.
        """
        self._outgoing = {}
        self._incoming = {} if directed else self._outgoing

    def is_directed(self) -> bool:
        return self._incoming is not self._outgoing

    def vertex_count(self) -> int:
        return len(self._outgoing)

    def edge_count(self) -> int:
        total = sum(len(self._outgoing[v]) for v in self._outgoing)
        return total if self.is_directed() else total // 2

    def vertices(self) -> Iterator[Graph.Vertex]:
        yield from self._outgoing.keys()
    
    def edges(self) -> Iterator[Graph.Edge]:
        for v in self._outgoing:
            for edge in self.incident_edges(v):
                yield edge

    def get_edge(self, u: Graph.Vertex, v: Graph.Vertex) -> Optional[Graph.Edge]:
        if v in self._outgoing[u]:
            return self._outgoing[u][v]
        return None

    def degree(self, v: Graph.Vertex, outgoing: bool = True) -> int:
        adj = self._outgoing if outgoing else self._incoming
        return len(adj[v])

    def incident_edges(self, v: Graph.Vertex, outgoing: bool = True) -> Iterator[Graph.Edge]:
        adj = self._outgoing if outgoing else self._incoming
        yield from adj[v].values()

    def insert_vertex(self, x: V = None) -> Graph.Vertex:
        v = self._Vertex(x)
        self._outgoing[v] = {}
        if self.is_directed():
            self._incoming[v] = {}
        return v

    def insert_edge(self, u: Graph.Vertex, v: Graph.Vertex, x: E = None) -> Graph.Edge:
        if self.get_edge(u, v) is not None:
            raise ValueError("Edge from u to v already exists")
        edge = self._Edge(u, v, x)
        self._outgoing[u][v] = edge
        self._incoming[v][u] = edge
        return edge

    def remove_vertex(self, v: Graph.Vertex) -> V:
        for u in self._outgoing[v]:
            del self._incoming[u][v]
        if self.is_directed():
            for u in self._incoming[v]:
                del self._outgoing[u][v]
            del self._incoming[v]
        del self._outgoing[v]
        return v.element()

    def remove_edge(self, e: Graph.Edge) -> E:
        u, v = e.endpoints()
        del self._outgoing[u][v]
        del self._incoming[v][u]
        return e.element()
