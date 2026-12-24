class Solution:
    def kClosest(self, points: List[List[int]], k: int) -> List[List[int]]:

        # k closest points -> heap
        
        res = [] # output is an array

        minHeap = []

        # iterate through each coord once
        for x, y in points:
            dist = (x ** 2) + (y ** 2) # dist to origin, skip sqrt since it keeps the same order
            minHeap.append([dist, x, y]) # dist first so the heap sorts by distance

        heapq.heapify(minHeap) # turn list into a min heap in O(n)
        
        while k > 0: # while we have k closest points to handle
            dist, x, y = heapq.heappop(minHeap) # closest point left
            res.append([x, y]) # only care abt returning x, y coords, not the distance
            k -= 1 # decrement the number of points we have to handle
        return res

        # tc: O(n + k log n)
        # filling minHeap with n points is O(n), heapify is O(n)
        # then k pops at O(log n) each, so k log n
        # sc: O(n), minHeap stores all n points, res is output (k points)

        # for tc:
        # heapify(list) -> O(n)
        # heappush -> O(log n)
        # heappop -> O(log n)
        # looking at heap[0] -> O(1)

        # for sc:
        # all ops are O(1) extra, but the heap itself takes O(size), n if it holds every item, k if capped at k
