"""
Problem: Maximum Average Subarray I
Personal Question Number: 6
LeetCode Number: 643
LeetCode Link: https://leetcode.com/problems/maximum-average-subarray-i/

Difficulty: Easy
Pattern: Sliding Window (Fixed Size)

Approach:
1. Calculate the sum of the first k elements using sum(nums[:k]).
2. Initialize max_sum with the first window sum.
3. Start a loop from index k to the end of the array.
4. Slide the window:
   - Remove the outgoing element nums[i-k].
   - Add the incoming element nums[i].
5. Update max_sum whenever a larger window sum is found.
6. Return max_sum / k to calculate the maximum average.

Time Complexity: O(n)
Auxiliary Space Complexity: O(1)
"""

from typing import List


class Solution:
    def findMaxAverage(self, nums: List[int], k: int) -> float:

        # Step 1: Calculate the sum of the first window
        window_sum = sum(nums[:k])

        # Step 2: Initialize maximum sum
        max_sum = window_sum

        # Step 3: Slide the window
        for i in range(k, len(nums)):

            # Remove outgoing element and add incoming element
            window_sum = window_sum - nums[i-k] + nums[i]

            # Update maximum sum
            max_sum = max(max_sum, window_sum)

        # Step 4: Return maximum average
        return max_sum / k


if __name__ == "__main__":

    solution = Solution()

    # Test Case 1
    nums = [1, 12, -5, -6, 50, 3]
    k = 4

    result = solution.findMaxAverage(nums, k)

    print(result)
    # Expected: 12.75

    # Test Case 2
    nums = [5]
    k = 1

    result = solution.findMaxAverage(nums, k)

    print(result)
    # Expected: 5.0

    # Test Case 3
    nums = [0, 4, 0, 3, 2]
    k = 1

    result = solution.findMaxAverage(nums, k)

    print(result)
    # Expected: 4.0
