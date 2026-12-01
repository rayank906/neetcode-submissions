class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        count = {}
        for num in nums:
            count[num] = 1 + count.get(num, 0)

        heap = []
        for num in count.keys():
            heap.append((count[num], num))
        heapq.heapify_max(heap)
        res = []
        for i in range(k):
            res.append(heapq.heappop_max(heap)[1])
        return res