class Solution:
    def findMedianSortedArrays(self, nums1: list[int], nums2: list[int]) -> float:
        if len(nums1) > len(nums2):
            nums1, nums2 = nums2, nums1

        m, n = len(nums1), len(nums2)
        total = m + n
        half = (total + 1) // 2
        left, right = 0, m

        while left < right:
            i = (left + right) // 2
            j = half - i
            if nums1[i] < nums2[j - 1]:
                left = i + 1
            else:
                right = i

        i = left
        j = half - i
        cands_left = [nums1[i - 1]] if i else []
        if j:
            cands_left.append(nums2[j - 1])
        left_max = max(cands_left)

        num = total
        if num % 2 == 0:
            cands_right = [nums1[i]] if i < m else []
            if j < n:
                cands_right.append(nums2[j])
            return (left_max + min(cands_right)) / 2
        else:
            return float(left_max)
