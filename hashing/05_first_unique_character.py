
"""
Problem: First Unique Character in a String
Personal Question Number: 5
LeetCode Number: 387
LeetCode Link: https://leetcode.com/problems/first-unique-character-in-a-string/

Difficulty: Easy
Pattern: Hashing (Dictionary + Frequency Counting)

Approach:
1. Create an empty dictionary d.
2. Traverse the string s and count the frequency of each character.
3. Traverse the original string using its index.
4. Check whether the current character has frequency 1.
5. If yes, return its index.
6. If no unique character exists, return -1.

Time Complexity: O(n)
Auxiliary Space Complexity: O(k)

Where:
n = Length of the string.
k = Number of distinct characters.
"""


class Solution:
    def firstUniqChar(self, s: str) -> int:

        d = {}

        # First loop: Count frequency of each character
        for i in s:

            if i not in d:
                d[i] = 1
            else:
                d[i] += 1

        # Second loop: Find the first unique character
        for i in range(len(s)):

            if d[s[i]] == 1:
                return i

        return -1


if __name__ == "__main__":

    solution = Solution()

    # Test Case 1
    s = "leetcode"
    print(solution.firstUniqChar(s))
    # Expected Output: 0

    # Test Case 2
    s = "loveleetcode"
    print(solution.firstUniqChar(s))
    # Expected Output: 2

    # Test Case 3
    s = "aabb"
    print(solution.firstUniqChar(s))
    # Expected Output: -1
