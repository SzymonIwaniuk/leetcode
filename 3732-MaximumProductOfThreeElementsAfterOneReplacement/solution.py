class Solution:
    def maxProduct(self, nums: List[int]) -> int:
        # we want use 10**5 or -10**5
        CONST = 10**5
        max1 = max2 = 0

        for x in nums:
            ax = abs(x)
            if ax > max1:
                max2, max1 = max1, ax
            elif ax > max2:
                max2 = ax

        return max1 * max2 * CONST
