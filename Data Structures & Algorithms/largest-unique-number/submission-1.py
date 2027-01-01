class Solution:
    def largestUniqueNumber(self, nums: List[int]) -> int:
        new_nums = sorted(nums)
        if len(nums) == 1:
            return nums[0]
        for i in range(len(nums)-1, -1, -1):
            if i == len(nums)-1 and new_nums[i]!=new_nums[i-1]:
                return new_nums[i]
                break
            if i == 0 and new_nums[i] != new_nums[i+1]:
                return new_nums[i]
                break
            if i!=(len(nums))-1 and i > 0 and new_nums[i] != new_nums[i-1] and new_nums[i] != new_nums[i+1]:
                return new_nums[i]
                break
        return -1