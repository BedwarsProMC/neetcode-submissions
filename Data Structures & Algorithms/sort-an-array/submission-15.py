import random

class Solution:
    def sortArray(self, nums: List[int]) -> List[int]:
        # Bubble sort
        # for end in range(len(nums) - 1, 0, -1):
        #     swapped = False
        #     for j in range(end):
        #         if nums[j] > nums[j + 1]:
        #             # SWAP
        #             nums[j], nums[j+1] = nums[j+1], nums[j]
        #             swapped = True
        #     if swapped == False:
        #         # no swaps so DONE
        #         break
        # return nums

        # selection sort
        # for i in range(len(nums) - 1):
        #     smallest_idx = i
        #     for j in range(i + 1, len(nums)):
        #         if nums[j] < nums[smallest_idx]:
        #             smallest_idx = j
        #     nums[i], nums[smallest_idx] = nums[smallest_idx], nums[i]
        # return nums

        # insertion sort
        # for i in range(1, len(nums)):
        #     j = i
        #     val = nums[i]
        #     while j > 0 and nums[j - 1] > val:
        #         nums[j] = nums[j - 1]
        #         j -= 1
        #     nums[j] = val
        # return nums

        # merge sort
        # def mergeSort(nums):
        #     # base case - array empty or 1 element (so is sorted)
        #     if len(nums) <= 1:
        #         return nums
        
        #     mid = len(nums) // 2
        #     left = mergeSort(nums[:mid])
        #     right = mergeSort(nums[mid:])
        #     return merge(left, right)

        # def merge(left, right):
        #     i, j = 0, 0
        #     res = []

        #     while i < len(left) and j < len(right):
        #         if left[i] <= right[j]: # IMPORTANT <= to keep algorithm stable property valid
        #             res.append(left[i])
        #             i += 1
        #         else:
        #             res.append(right[j])
        #             j += 1

        #     while i < len(left):
        #         res.append(left[i])
        #         i += 1

        #     while j < len(right):
        #         res.append(right[j])
        #         j += 1

        #     return res

        # return mergeSort(nums)

        # quick sort
        def quickSort(arr, lo, hi):
            if lo >= hi:
                return

            p = partition(arr, lo, hi)
            quickSort(arr, lo, p - 1)
            quickSort(arr, p + 1, hi)
        
        def partition(arr, lo, hi):
            r = random.randint(lo, hi)
            arr[r], arr[hi] = arr[hi], arr[r]     # random pivot moved to the end
            pivot = arr[hi]   

            i = lo
            for j in range(lo, hi):
                if arr[j] < pivot:
                    arr[i], arr[j] = arr[j], arr[i]
                    i += 1
            arr[hi], arr[i] = arr[i], arr[hi]
            return i

        quickSort(nums, 0, len(nums) - 1)
        return nums



