# 19_find_all_anagrams_in_a_string.py

# LeetCode Problem: 438. Find All Anagrams in a String
# Link: https://leetcode.com/problems/find-all-anagrams-in-a-string/
#
# Approach: Fixed Size Sliding Window + HashMap (Counter)
#
# Time Complexity: O(n)
# Space Complexity: O(1)
#
# Explanation:
# 1. Calculate the length of p. This becomes our fixed window size.
# 2. Create a frequency counter for p.
# 3. Create a frequency counter for the first window of s.
# 4. Compare both frequency counters.
# 5. If frequencies match, append the starting index to result.
# 6. Slide the window by adding the next character
#    and removing the leftmost character.
# 7. Repeat the comparison for every window.
# 8. Return the list of starting indices.

from collections import Counter


class Solution:
    def findAnagrams(self, s: str, p: str) -> list[int]:

        k = len(p)

        # If p is longer than s, no anagram is possible
        if k > len(s):
            return []

        # Frequency counter for p
        p_count = Counter(p)

        # Frequency counter for the first window
        window_count = Counter(s[:k])

        # Store starting indices of matching windows
        result = []

        # Check the initial window
        if p_count == window_count:
            result.append(0)

        # Slide the window through s
        for right in range(k, len(s)):

            # Add the new character entering the window
            window_count[s[right]] += 1

            # Remove the leftmost character leaving the window
            left_char = s[right - k]

            window_count[left_char] -= 1

            # Remove characters with zero frequency
            if window_count[left_char] == 0:
                del window_count[left_char]

            # Compare character frequencies
            if p_count == window_count:

                # Calculate the starting index
                result.append(right - k + 1)

        return result


# Example 1
s = "cbaebabacd"
p = "abc"

solution = Solution()
print(solution.findAnagrams(s, p))

# Output: [0, 6]


# Example 2
s = "abab"
p = "ab"

print(solution.findAnagrams(s, p))

# Output: [0, 1, 2]