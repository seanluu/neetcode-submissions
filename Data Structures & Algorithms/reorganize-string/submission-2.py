class Solution:
    def reorganizeString(self, s: str) -> str:
        
        count = Counter(s) # keep freq of each char in s

        # use max heap for most freq char in string s
        maxHeap = [[-cnt, char] for char, cnt in count.items()]

        heapq.heapify(maxHeap)

        prev = None # char we just used sits out one turn, none yet at the start
        # necessary since we cannot have two adjacent chars be the same

        res = "" # the rearranged string we build up

        # while we have chars to walk through OR one is still waiting out its turn
        while maxHeap or prev:
            if prev and not maxHeap: # only waiting char is left, placing it would make adjacent dupes, so impossible
                return ""

            # pop the char with the highest remaining count (it's allowed since prev is held out)
            cnt, char = heapq.heappop(maxHeap)
            res += char # add char to that res since it can safely be added so that two adj chars are not the same
            cnt += 1 # one fewer of this char left, +1 since counts are negative

            # we just placed a different char, so the waiting one is allowed again
            if prev:
                heapq.heappush(maxHeap, prev) 
                prev = None # prev is back in the heap and can be used again, so clear it

            # pattern: if it still has copies left we hold it out for a while
            if cnt != 0: # still has copies left, so it sits out next turn
                prev = [cnt, char]

        return res

        # tc: O(n), each of the n chars is popped once and pushed back at most once, heap has at most 26 so log 26 = O(1) per op
        # sc: O(1), heap holds at most 26 chars (lowercase), res is the output