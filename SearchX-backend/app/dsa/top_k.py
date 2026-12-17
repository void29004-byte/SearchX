import heapq

def select_top_k(items, k):
    """
    Heap-based top-K selection.
    The upstream search provider's order is treated as its relevance ranking.
    """
    heap = []
    for index, item in enumerate(items):
        # Earlier provider positions receive a higher score.
        score = -index
        entry = (score, index, item)
        if len(heap) < k:
            heapq.heappush(heap, entry)
        elif entry > heap[0]:
            heapq.heapreplace(heap, entry)
    return [entry[2] for entry in sorted(heap, key=lambda x: x[1])]
