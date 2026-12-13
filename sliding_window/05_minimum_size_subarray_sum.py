"""
Problem: Minimum Size Subarray Sum
LeetCode: https://leetcode.com/problems/minimum-size-subarray-sum/

Approach: Variable Size Sliding Window

Time Complexity: O(n)
Space Complexity: O(1)
"""

from typing import List


class Solution:
    def minSubArrayLen(self, target: int, nums: List[int]) -> int:

        left = 0
        window_sum = 0
        min_length = float('inf')

        for right in range(len(nums)):

            # Expand the window by adding the current element
            window_sum += nums[right]

            # Shrink the window while the condition is satisfied
            while window_sum >= target:

                # Update the minimum subarray length
                min_length = min(min_length, right - left + 1)

                # Remove the leftmost element
                window_sum -= nums[left]
                left += 1

        # Return 0 if no valid subarray is found
        return 0 if min_length == float('inf') else min_length


# Example usage
if __name__ == "__main__":

    solution = Solution()

    target = 7
    nums = [2, 3, 1, 2, 4, 3]

    result = solution.minSubArrayLen(target, nums)

    print("Minimum Subarray Length:", result)

    # Expected Output: 2
