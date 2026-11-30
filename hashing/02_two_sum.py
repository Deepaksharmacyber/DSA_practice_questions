
"""
Problem: Two Sum
Personal Question Number: 2
LeetCode Number: 1
LeetCode Link: https://leetcode.com/problems/two-sum/

Difficulty: Easy
Pattern: Hashing (Dictionary / HashMap)

Approach:
1. Create an empty dictionary d.
2. Traverse the array using its indices.
3. Calculate the required number:
      required = target - nums[i]
4. Check whether the required number exists in d.
5. If it exists:
   - Return its stored index and the current index.
6. Otherwise:
   - Store the current number as the dictionary key
     and its index as the value.

Time Complexity: O(n) average.
Auxiliary Space Complexity: O(n).

Where:
n = Number of elements in the input array.

Explanation:
- Dictionary lookup takes O(1) average time.
- Each array element is traversed once.
- The dictionary can store up to n elements.
"""


from typing import List


class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:

        d = {}

        for i in range(0, len(nums)):

            if (target - nums[i]) in d:
                return [d[target - nums[i]], i]

            else:
                d[nums[i]] = i

        return []


if __name__ == "__main__":

    solution = Solution()

    # Test Case 1
    nums = [2, 7, 11, 15]
    target = 9
    print(solution.twoSum(nums, target))
    # Expected Output: [0, 1]

    # Test Case 2
    nums = [3, 2, 4]
    target = 6
    print(solution.twoSum(nums, target))
    # Expected Output: [1, 2]

    # Test Case 3
    nums = [3, 3]
    target = 6
    print(solution.twoSum(nums, target))
    # Expected Output: [0, 1]
