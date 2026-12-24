class Solution:
    def lastStoneWeight(self, stones: List[int]) -> int:
        
        # negate so python's min heap acts like a max heap
        stones = [-s for s in stones]

        # convert to heap
        heapq.heapify(stones)

        # continue sim until there is no more than one stone remaining
        while len(stones) > 1:
            first = heapq.heappop(stones) # 1st most heaviest (most negative)
            second = heapq.heappop(stones) # 2nd most heaviest

            if second > first: # not equal, so a smaller stone is leftover
                heapq.heappush(stones, first - second) # push back diff, still neg

        stones.append(0) # return 0 if none remain
        return abs(stones[0]) # return in absolute value since we're working with max heap here

        # tc: O(n log n), up to n - 1 smashes, each with 2 pops and maybe 1 push at O (log n)
        # sc: O(n), negated copy of stones, heap ops are in place