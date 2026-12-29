import random
import unittest

from src.heap import MinHeap


class TestMinHeap(unittest.TestCase):
    def test_empty_pop(self):
        with self.assertRaises(IndexError):
            MinHeap().pop()

    def test_random_order_with_duplicates(self):
        values = [random.randrange(100) for _ in range(1000)]
        heap = MinHeap()
        for v in values:
            heap.push(v, None)
        self.assertEqual([heap.pop()[0] for _ in values], sorted(values))
        self.assertEqual(len(heap), 0)

    def test_mixed_push_and_pop(self):
        heap, reference = MinHeap(), []
        for _ in range(2000):
            if reference and random.random() < 0.4:
                self.assertEqual(heap.pop()[0], reference.pop(reference.index(min(reference))))
            else:
                v = random.random()
                heap.push(v, "x")
                reference.append(v)


if __name__ == "__main__":
    unittest.main()
