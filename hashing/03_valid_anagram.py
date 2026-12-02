
"""
Problem: Valid Anagram
Personal Question Number: 3
LeetCode Number: 242
LeetCode Link: https://leetcode.com/problems/valid-anagram/

Difficulty: Easy
Pattern: Hashing (Dictionary + Frequency Counting)

Approach:
1. Check whether the lengths of both strings are equal.
2. If lengths are different, return False.
3. Create two empty dictionaries: d1 and d2.
4. Traverse both strings using the same index.
5. Count the frequency of each character in d1 and d2.
6. Compare both dictionaries.
7. If both dictionaries are equal, return True.
8. Otherwise, return False.

Time Complexity: O(n) average.
Auxiliary Space Complexity: O(k).

Where:
n = Length of the strings.
k = Number of distinct characters.

Explanation:
- Each string is traversed once.
- Dictionary insertion and lookup take O(1) average time.
- Two dictionaries store character frequencies.
"""


class Solution:
    def isAnagram(self, s: str, t: str) -> bool:

        if len(s) != len(t):
            return False

        d1 = {}
        d2 = {}

        for i in range(0, len(s)):

            if s[i] not in d1:
                d1[s[i]] = 1
            else:
                d1[s[i]] += 1

            if t[i] not in d2:
                d2[t[i]] = 1
            else:
                d2[t[i]] += 1

        if d1 == d2:
            return True
        else:
            return False


if __name__ == "__main__":

    solution = Solution()

    # Test Case 1
    s = "anagram"
    t = "nagaram"
    print(solution.isAnagram(s, t))
    # Expected Output: True

    # Test Case 2
    s = "rat"
    t = "car"
    print(solution.isAnagram(s, t))
    # Expected Output: False

    # Test Case 3
    s = "a"
    t = "a"
    print(solution.isAnagram(s, t))
    # Expected Output: True

    # Test Case 4
    s = "aab"
    t = "ab"
    print(solution.isAnagram(s, t))
    # Expected Output: False
