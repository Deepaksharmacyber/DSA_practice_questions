# 18_permutation_in_string.py

# LeetCode Problem: 567. Permutation in String
# Link: https://leetcode.com/problems/permutation-in-string/
#
# Approach: Fixed Size Sliding Window + HashMap (Counter)
#
# Time Complexity: O(n)
# Space Complexity: O(1)
#
# Explanation:
# 1. Calculate the length of s1. This is our fixed window size.
# 2. Create a character frequency counter for s1.
# 3. Create a frequency counter for the first window of s2.
# 4. Compare both frequency counters.
# 5. Slide the window by adding the next character
#    and removing the leftmost character.
# 6. If both frequency counters match, return True.
# 7. Otherwise, return False after checking all windows.

from collections import Counter


class Solution:
    def checkInclusion(self, s1: str, s2: str) -> bool:

        # Fixed window size
        k = len(s1)

        # If s1 is longer than s2, permutation is impossible
        if k > len(s2):
            return False

        # Frequency counter for s1
        s1_count = Counter(s1)

        # Frequency counter for the first window of s2
        window_count = Counter(s2[:k])

        # Check the initial window
        if s1_count == window_count:
            return True

        # Slide the window through s2
        for right in range(k, len(s2)):

            # Add the new character entering the window
            window_count[s2[right]] += 1

            # Remove the leftmost character leaving the window
            left_char = s2[right - k]

            window_count[left_char] -= 1

            # Remove zero-frequency characters
            if window_count[left_char] == 0:
                del window_count[left_char]

            # Compare character frequencies
            if s1_count == window_count:
                return True

        return False


# Example 1
s1 = "ab"
s2 = "eidbaooo"

solution = Solution()
print(solution.checkInclusion(s1, s2))

# Output: True
# Explanation: "ba" is a permutation of "ab".


# Example 2
s1 = "ab"
s2 = "eidboaoo"

print(solution.checkInclusion(s1, s2))

# Output: False