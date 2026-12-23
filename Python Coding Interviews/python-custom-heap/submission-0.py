import heapq
from typing import List


def get_reverse_sorted(nums: List[int]) -> List[int]:
    heap = []
    final_list = []
    for i, n in enumerate(nums):
        pair = (-nums[i], nums[i])
        heapq.heappush(heap, pair)
    while len(heap) != 0:
        pair = heapq.heappop(heap)
        orig_val = pair[1]
        final_list.append(orig_val)
    return final_list

# do not modify below this line
print(get_reverse_sorted([1, 2, 3]))
print(get_reverse_sorted([5, 6, 4, 2, 7, 3, 1]))
print(get_reverse_sorted([5, 6, -4, 2, 4, 7, -3, -1]))
