class Solution:
    def leastInterval(self, tasks: List[str], n: int) -> int:

        # to reach the minimum number of CPU cycles required to complete
        # all tasks, we have to take out the task with the max count,
        # so it doesn't pile up at the end with nothing to fill its cooldown
        # gaps
        
        # use counter to keep track of freq for each task
        # similar to keeping frequency with count = {} and for loop
        # just less lines of code, same time complexity of O(m)
        count = Counter(tasks)

        # negate counts so it acts like a max heap, always run the task with the most left
        # remaining counts of the tasks that are ready to run
        maxHeap = [-cnt for cnt in count.values()]

        heapq.heapify(maxHeap) 

        time = 0

        q = deque() # tasks cooling down: [count left, time it's ready to go back in heap]

        # keep going while tasks are ready (maxHeap), or still cooling down (q)
        # basically, we still have tasks to process
        while maxHeap or q:
            time += 1 # one CPU interval passes
            if maxHeap:
                cnt = 1 + heapq.heappop(maxHeap)
                if cnt:
                    q.append([cnt, time + n]) # goes back in the heap at time + n, runs again at time + n + 1 or later

            if q and q[0][1] == time: # front of queue is done cooling down, put it back in the heap
                heapq.heappush(maxHeap, q.popleft()[0])

        return time

        # tc: O(m * n) worst case, loop runs once per CPU interval including idles, up to (m - 1)(n + 1) + 1, heap ops are O(1) since at most 26 types
        # sc: O(1), Counter, heap, and queue hold at most 26 task types