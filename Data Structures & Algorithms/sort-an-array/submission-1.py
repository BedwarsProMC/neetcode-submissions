class Solution:
    def sortArray(self, nums: List[int]) -> List[int]:
        for end in range(len(nums) - 1, 0, -1):
            swapped = False
            for j in range(end):
                if nums[j] > nums[j + 1]:
                    # SWAP
                    nums[j], nums[j+1] = nums[j+1], nums[j]
                    swapped = True

            if swapped == False:
                # no swaps so DONE
                break

        return nums