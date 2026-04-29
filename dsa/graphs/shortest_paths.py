"""Shortest path algorithms."""

from dsa.graphs.base import Graph
from dsa.priority_queues.heap import Heap
from typing import TypeVar, Dict, Tuple, Optional

V = TypeVar('V')
E = TypeVar('E')


def dijkstra(graph: Graph[V, E], start: Graph.Vertex) -> Tuple[
        Dict[Graph.Vertex, float], Dict[Graph.Vertex, Graph.Edge]]:
    """Compute shortest paths from start using Dijkstra's algorithm.

    Dijkstra's algorithm finds shortest paths from a source vertex to all
    other vertices in a weighted graph with non-negative edge weights.

    Assumes edge elements are numeric weights.

    Args:
        graph: A graph with non-negative edge weights.
        start: The source vertex.

    Returns:
        A tuple (distances, parent) where:
        - distances: Dict mapping each reachable vertex to its distance from start
        - parent: Dict mapping each reachable vertex (except start) to the
                        edge on its shortest path

    Raises:
        ValueError: If any edge weight is negative.
    """
    distances = {start: 0}
    parent = {}
    visited = set()
    heap = Heap()
    heap.add(0, start)
    
    while len(heap) > 0:
        current_dist, current_vertex = heap.remove_min()
        
        if current_vertex in visited:
            continue
        
        visited.add(current_vertex)
        
        for edge in graph.incident_edges(current_vertex):
            opposite = edge.opposite(current_vertex)
            weight = edge.element()
            
            if weight < 0:
                raise ValueError("Edge weights cannot be negative")
            
            if opposite not in visited:
                new_dist = current_dist + weight
                
                if opposite not in distances or new_dist < distances[opposite]:
                    distances[opposite] = new_dist
                    parent[opposite] = edge
                    heap.add(new_dist, opposite)
    
    return distances, parent


def shortest_path(graph: Graph[V, E], start: Graph.Vertex,
                  end: Graph.Vertex) -> Tuple[float, list]:
    """Find the shortest path from start to end.

    Args:
        graph: A graph with non-negative edge weights.
        start: The source vertex.
        end: The destination vertex.

    Returns:
        A tuple (distance, path) where:
        - distance: The total distance from start to end (float('inf') if unreachable)
        - path: List of vertices from start to end (empty if unreachable)
    """
    distances, parent = dijkstra(graph, start)
    
    if end not in distances:
        return float('inf'), []
    
    # Reconstruct path from end to start using parent edges
    path = []
    current = end
    while current != start:
        path.insert(0, current)
        edge = parent[current]
        current = edge.opposite(current)
    
    path.insert(0, start)
    
    return distances[end], path


