# 21_longest_substring_without_repeating_characters.py

# LeetCode Problem: 3. Longest Substring Without Repeating Characters
# Link: https://leetcode.com/problems/longest-substring-without-repeating-characters/
#
# Approach: Variable Size Sliding Window + Dictionary
#
# Time Complexity: O(n)
# Space Complexity: O(min(n, character_set_size))
#
# Explanation:
# 1. Create a dictionary to store the last seen index of each character.
# 2. Initialize left pointer and max_length to 0.
# 3. Traverse the string using the right pointer.
# 4. Check whether the current character already exists in the dictionary.
# 5. If it exists inside the current window, move left
#    directly to the position after its previous occurrence.
# 6. Update the character's latest index in the dictionary.
# 7. Calculate the current window length.
# 8. Update max_length whenever a longer substring is found.
# 9. Return max_length.

class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:

        # Store the last seen index of each character
        last_seen = {}

        left = 0
        max_length = 0

        # Traverse the string
        for right in range(len(s)):

            char = s[right]

            # Check if character exists inside current window
            if char in last_seen and last_seen[char] >= left:

                # Move left pointer directly after previous occurrence
                left = last_seen[char] + 1

            # Update the latest index of current character
            last_seen[char] = right

            # Calculate current window length
            current_length = right - left + 1

            # Update maximum length
            max_length = max(max_length, current_length)

        return max_length


# Example 1
s = "abcabcbb"

solution = Solution()
print(solution.lengthOfLongestSubstring(s))

# Output: 3
# Explanation: Longest substring is "abc".


# Example 2
s = "bbbbb"

print(solution.lengthOfLongestSubstring(s))

# Output: 1
# Explanation: Longest substring is "b".


# Example 3
s = "pwwkew"

print(solution.lengthOfLongestSubstring(s))

# Output: 3
# Explanation: Longest substring is "wke".


# Example 4
s = "ABBA"

print(solution.lengthOfLongestSubstring(s))

# Output: 2
# Explanation: Longest substring is "AB" or "BA".