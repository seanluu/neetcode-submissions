class Solution:
    def leastInterval(self, tasks: List[str], n: int) -> int:

        # to reach the minimum number of CPU cycles required to complete
        # all tasks, we have to take out the task with the max count,
        # so it doesn't pile up at the end with nothing to fill its cooldown
        # gaps
        
        # use counter to keep track of freq for each task
        # similar to keeping frequency with count = {} and for loop
        # just less lines of code, same time complexity of O(n)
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
            if not maxHeap:
                time = q[0][1] # skip ahead to when the next task is ready instead of counting each idle step
            else:
                cnt = 1 + heapq.heappop(maxHeap) # run the most frequent task, one fewer left (+1 since counts are negative)
                if cnt: # still has copies left, so it needs to cool down
                    q.append([cnt, time + n]) # goes back in the heap at time + n, runs again at time + n + 1 or later

            if q and q[0][1] == time: # front of queue is done cooling down, put it back in the heap
                heapq.heappush(maxHeap, q.popleft()[0])

        return time

        # tc: O(m), m = len(tasks), each task runs once and every idle jump is followed by a run, heap ops are log 26 = O(1)
        # sc: O(1), Counter, heap, and queue hold at most 26 task types