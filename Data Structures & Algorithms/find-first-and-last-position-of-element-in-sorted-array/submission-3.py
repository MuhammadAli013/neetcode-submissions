class Solution:
    def searchRange(self, nums: List[int], target: int) -> List[int]:
        if target not in set(nums): return [-1,-1]
        if len(nums) == 1:
            if target in nums:
                return [0,0]
        L = 0
        R = len(nums)-1
        some_index = -1
        while L<=R:
            mp_idx = (L+R)//2
            mp = nums[mp_idx]
            if mp == target: 
                some_index = mp_idx
                break
            elif target > mp:
                L = L + 1
            elif target < mp:
                R = R - 1
        left_idx = some_index
        right_idx = some_index

        while (nums[left_idx] == target):
            left_idx = left_idx - 1
            if left_idx<0: break
        while (nums[right_idx] == target):
            right_idx = right_idx + 1
            if right_idx > len(nums) - 1 : break


        return [left_idx + 1 , right_idx - 1]