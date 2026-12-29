"""Binary min-heap. YOUR TASK: write this without using heapq."""


class MinHeap:
    def __init__(self):
        self._data = []  # (priority, item) pairs; children of i are 2i+1 and 2i+2

    def __len__(self):
        return len(self._data)

    def push(self, priority, item):
        """Add an item. Target: O(log n). Hint: append, then sift up."""
        raise NotImplementedError

    def pop(self):
        """Remove and return the (priority, item) with the smallest priority.

        Target: O(log n). Raise IndexError if empty.
        Hint: move the last entry to the root, then sift down.
        """
        raise NotImplementedError
