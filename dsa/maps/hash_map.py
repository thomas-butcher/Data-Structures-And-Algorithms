"""Hash table implementation of a map."""

from dsa.maps.base import Map
from typing import TypeVar, Iterator
import ctypes
from dsa.lists.linked_list import LinkedList

K = TypeVar('K')
V = TypeVar('V')


class HashMap(Map[K, V]):
    """Map implementation using a hash table with separate chaining.

    Uses an array of buckets where each bucket holds entries that hash
    to the same index. Collisions are resolved by chaining entries in
    a list within each bucket.

    Load factor is maintained below a threshold by resizing the table
    when necessary.
    """

    DEFAULT_CAPACITY = 11
    LOAD_FACTOR_THRESHOLD = 0.75

    def __init__(self, capacity: int = DEFAULT_CAPACITY):
        """Create an empty hash map.

        Args:
            capacity: Initial number of buckets. Defaults to 11.
        """
        self._capacity = capacity
        self._hm = self._make_array(capacity)
        self._n = 0

    def _make_array(self, c):
        arr = (ctypes.py_object * c)()
        for i in range(c):
            arr[i] = None
        return arr

    def __len__(self) -> int:
        return self._n

    def __getitem__(self, key: K) -> V:
        bucket_index = self._hash(key)
        bucket = self._hm[bucket_index]
        if bucket is not None:
            for k, v in bucket:
                if k == key:
                    return v
        raise KeyError("key not found")
        

    def __setitem__(self, key: K, value: V) -> None:
        bucket_index = self._hash(key)
        bucket = self._hm[bucket_index]
        if bucket is None:
            bucket = LinkedList()
            self._hm[bucket_index] = bucket
        else:
            for i, (k, _) in enumerate(bucket):
                if k == key:
                    bucket[i] = [key, value]
                    return
        bucket.append([key, value])
        self._n += 1
        if self._n / self._capacity > self.LOAD_FACTOR_THRESHOLD:
            self._resize(2 * self._capacity - 1)

    def __delitem__(self, key: K) -> None:
        bucket_index = self._hash(key)
        bucket = self._hm[bucket_index]
        if bucket is not None:
            for i, (k, _) in enumerate(bucket):
                if k == key:
                    del bucket[i]
                    self._n -= 1
                    return
        raise KeyError("key not found")

    def __contains__(self, key: K) -> bool:
        bucket_index = self._hash(key)
        bucket = self._hm[bucket_index]
        if bucket is not None:
            for k, _ in bucket:
                if k == key:
                    return True
        return False

    def __iter__(self) -> Iterator[K]:
        for bucket in self._hm:
            if bucket is not None:
                for k, _ in bucket:
                    yield k

    def _hash(self, key: K) -> int:
        """Compute the bucket index for the given key."""
        return hash(key) % self._capacity

    def _resize(self, new_capacity: int) -> None:
        """Resize the hash table to the given capacity."""
        old_hm = self._hm
        self._hm = self._make_array(new_capacity)
        self._capacity = new_capacity
        self._n = 0
        for bucket in old_hm:
            if bucket is not None:
                for k, v in bucket:
                    bucket_index = self._hash(k)
                    if self._hm[bucket_index] is None:
                        self._hm[bucket_index] = LinkedList()
                    self._hm[bucket_index].append([k, v])
                    self._n += 1
                    