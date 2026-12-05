class Solution:
    def sortArray(self, nums: List[int]) -> List[int]:

        # Input: nums = [10,9,1,1,1,2,3,1]
        # Output: [1,1,1,1,2,3,9,10]

        # sort to be in ascending order

        # we can use merge sort because we can div the array into two halves
        # then recursively sort each half, then merge the sorted halves together

        # merge step combines two sorted arrays into one by repeatedly picking
        # the smallest element from the front of each array
 
        def merge(arr, L, M, R):
            # copy out the two sorted halves:
            # arr[L .. M]
            # arr[M + 1 .. R]
            left, right = arr[L:M+1], arr[M+1:R+1]

            # i = where we write next in arr
            # j = pointer into left
            # k = pointer into right
            i, j, k = L, 0, 0

            # while both halves still have elements, we want to take the smaller front one
            while j < len(left) and k < len(right):
                # we use <= so equal elements from left go first
                if left[j] <= right[k]:
                    arr[i] = left[j]
                    j += 1
                else:
                    arr[i] = right[k]
                    k += 1
                i += 1
            
            # one half ran out, so we copy whatever is left in left
            while j < len(left):
                arr[i] = left[j]
                j += 1
                i += 1

            # or we copy whatever is left in right
            while k < len(right):
                arr[i] = right[k]
                k += 1
                i += 1

        def mergeSort(arr, l, r):
            # base case: 0 or 1 element is already sorted
            if l >= r:
                return
            # find mid to split into two halves
            m = (l + r) // 2

            # recursively sort the left half
            mergeSort(arr, l, m)
            # recursively sort the right half
            mergeSort(arr, m + 1, r)

            # merge the two sorted halves together back into arr[l .. r]
            merge(arr, l, m, r)
        
        # sort the whole array in place
        mergeSort(nums, 0, len(nums) - 1)

        return nums

        # time: O(n log n)
        # space: O(n)