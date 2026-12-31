class Solution:
    def minSumSquareDiff(self, nums1: list[int], nums2: list[int], k1: int, k2: int) -> int:
        differences = [abs(a - b) for a, b in zip(nums1, nums2)]
        k = k1 + k2
        if k >= sum(differences):
            return 0

        # Find the smallest height we can cap every difference at.
        low, high = 0, max(differences)
        while low < high:
            threshold = (low + high) // 2
            required = sum(max(0, diff - threshold) for diff in differences)
            if required <= k:
                high = threshold
            else:
                low = threshold + 1

        height = low
        used = sum(max(0, diff - height) for diff in differences)
        score = sum(min(diff, height) ** 2 for diff in differences)

        # Each leftover edit lowers a different maximum from height to height - 1.
        return score - (k - used) * (2 * height - 1)
