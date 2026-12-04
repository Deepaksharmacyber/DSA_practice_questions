
"""
Problem: Majority Element
Personal Question Number: 4
LeetCode Number: 169
LeetCode Link: https://leetcode.com/problems/majority-element/

Difficulty: Easy
Pattern: Hashing (Dictionary + Frequency Counting)

Approach:
1. Create an empty dictionary d.
2. Traverse the input array nums.
3. Check whether the current element exists in d.
4. If it exists:
   - Increase its frequency by 1.
5. Otherwise:
   - Add the element to d with frequency 1.
6. Traverse the dictionary using its keys and values.
7. Check whether any element has a frequency greater than n // 2.
8. If found, return that element.

Time Complexity: O(n) average.
Auxiliary Space Complexity: O(n).

Where:
n = Number of elements in the input array.

Explanation:
- First loop counts the frequency of each element.
- Second loop finds the majority element.
- Dictionary operations take O(1) average time.
"""


from typing import List


class Solution:
    def majorityElement(self, nums: List[int]) -> int:

        d = {}

        # First loop: Count frequency
        for i in nums:

            if i not in d:
                d[i] = 1
            else:
                d[i] += 1

        # Second loop: Find majority element
        for key, value in d.items():

            if value > len(nums) // 2:
                return key

        return -1


if __name__ == "__main__":

    solution = Solution()

    # Test Case 1
    nums = [3, 2, 3]
    print(solution.majorityElement(nums))
    # Expected Output: 3

    # Test Case 2
    nums = [2, 2, 1, 1, 1, 2, 2]
    print(solution.majorityElement(nums))
    # Expected Output: 2

    # Test Case 3
    nums = [1, 1, 1, 2, 2, 3, 1]
    print(solution.majorityElement(nums))
    # Expected Output: 1
