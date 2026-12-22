import heapq
from typing import List


def get_reverse_sorted(nums: List[int]) -> List[int]:
    max_heap = []
    rev_order = []
    for i in nums:
        heapq.heappush(max_heap, -i)
    while len(max_heap) != 0:
        top = -heapq.heappop(max_heap)
        rev_order.append(top)
    return rev_order







# do not modify below this line
print(get_reverse_sorted([1, 2, 3]))
print(get_reverse_sorted([5, 6, 4, 2, 7, 3, 1]))
print(get_reverse_sorted([5, 6, -4, 2, 4, 7, -3, -1]))
