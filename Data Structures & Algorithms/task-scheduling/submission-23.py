class Solution:
    def leastInterval(self, tasks: List[str], n: int) -> int:
        
        count = Counter(tasks)

        maxHeap = [-cnt for cnt in count.values()]

        heapq.heapify(maxHeap)

        q = deque()

        time = 0

        # while we have tasks to complete or on cooldown
        while maxHeap or q:
            time += 1
            if maxHeap: # a task is ready to run
            # +1 since that is how we decrement with max
                cnt = 1 + heapq.heappop(maxHeap)
                if cnt: # still has copies left, so start its cooldown
                    q.append([cnt, time + n]) # add to queue, ready to go back in heap at time + n
            if q and q[0][1] == time: # front of queue is done cooling down, move it back to the heap
            # [0] = cnt (count)
            # [1] = time + n (ready time) 
            # [0][1] = ready time of the first pair
                heapq.heappush(maxHeap, q.popleft()[0])

        return time