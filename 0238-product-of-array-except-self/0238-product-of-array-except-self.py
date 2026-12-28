class Solution:
    def productExceptSelf(self, nums: list[int]) -> list[int]:
        n = len(nums)
        total = [1] * n

        l = 1
        for i in range(n):
            total[i] = l
            l *= nums[i]

        r = 1
        for i in range(n - 1, -1, -1):
            total[i] *= r
            r *= nums[i]

        return total
