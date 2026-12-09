"""
Problem: Maximum Number of Vowels in a Substring of Given Length
Personal Question Number: 7
LeetCode Number: 1456
LeetCode Link: https://leetcode.com/problems/maximum-number-of-vowels-in-a-substring-of-given-length/

Difficulty: Medium
Pattern: Sliding Window (Fixed Size)

Approach:
1. Create a set containing all vowels.
2. Initialize current_vowels = 0.
3. Calculate the number of vowels in the first window of size k.
4. Initialize max_vowels with the first window's vowel count.
5. Start sliding the window from index k:
   - Check the outgoing character nums[i-k].
   - If it is a vowel, decrease current_vowels by 1.
   - Check the incoming character s[i].
   - If it is a vowel, increase current_vowels by 1.
6. Update max_vowels after every window movement.
7. Return max_vowels.

Time Complexity: O(n)
Auxiliary Space Complexity: O(1)
"""

from typing import List


class Solution:
    def maxVowels(self, s: str, k: int) -> int:

        # Step 1: Store vowels in a set
        vowels = {'a', 'e', 'i', 'o', 'u'}

        # Step 2: Calculate vowels in the first window
        current_vowels = 0

        for i in range(k):
            if s[i] in vowels:
                current_vowels += 1

        # Step 3: Initialize maximum vowel count
        max_vowels = current_vowels

        # Step 4: Slide the window
        for i in range(k, len(s)):

            # Remove outgoing character
            if s[i-k] in vowels:
                current_vowels -= 1

            # Add incoming character
            if s[i] in vowels:
                current_vowels += 1

            # Update maximum vowel count
            max_vowels = max(max_vowels, current_vowels)

        return max_vowels


if __name__ == "__main__":

    solution = Solution()

    # Test Case 1
    s = "abciiidef"
    k = 3

    result = solution.maxVowels(s, k)

    print(result)
    # Expected: 3

    # Test Case 2
    s = "aeiou"
    k = 2

    result = solution.maxVowels(s, k)

    print(result)
    # Expected: 2

    # Test Case 3
    s = "leetcode"
    k = 3

    result = solution.maxVowels(s, k)

    print(result)
    # Expected: 2

    # Test Case 4
    s = "rhythms"
    k = 4

    result = solution.maxVowels(s, k)

    print(result)
    # Expected: 0
