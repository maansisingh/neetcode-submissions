import heapq
from typing import List


def heapify_strings(strings: List[str]) -> List[str]:
    str_list = []
    heapq.heapify(strings)
    for i, n in enumerate(strings):
        str_list.append(n)
    return str_list



def heapify_integers(integers: List[int]) -> List[int]:
    int_list = []
    heapq.heapify(integers)
    for i, n in enumerate(integers):
        int_list.append(n)
    return int_list


def heap_sort(nums: List[int]) -> List[int]:
    heapq.heapify(nums)
    nums.sort()
    return nums


# do not modify below this line
print(heapify_strings(["b", "a", "e", "c", "d"]))
print(heapify_integers([3, 4, 5, 1, 2, 6]))
print(heap_sort([3, 4, 5, 1, 2, 6]))
