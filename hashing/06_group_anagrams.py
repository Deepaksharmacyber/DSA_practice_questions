
"""
Problem: Group Anagrams
Personal Question Number: 6
LeetCode Number: 49
LeetCode Link: https://leetcode.com/problems/group-anagrams/

Difficulty: Medium
Pattern: Hashing (Dictionary + Sorting)

Approach:
1. Create an empty dictionary to store anagram groups.
2. Traverse the input list of strings.
3. Sort each word using sorted().
4. Convert the sorted characters into a string using join().
5. Use the sorted string as the dictionary key.
6. If the key already exists:
   - Append the original word to its existing list.
7. Otherwise:
   - Create a new key with a list containing the original word.
8. Return all dictionary values as a list.

Time Complexity: O(n * k log k)
Auxiliary Space Complexity: O(n * k)

Where:
n = Number of strings in the input list.
k = Maximum length of a string.

Explanation:
- Sorting each string takes O(k log k).
- We process n strings.
- The dictionary stores the grouped original strings.
"""


from typing import List


class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:

        # Dictionary to store anagram groups
        d = {}

        for word in strs:

            # Sort the current word
            sorted_word = sorted(word)

            # Convert sorted characters into a string
            key = "".join(sorted_word)

            # Check whether the key already exists
            if key not in d:
                d[key] = [word]

            else:
                d[key].append(word)

        # Return grouped anagrams
        return list(d.values())


if __name__ == "__main__":

    solution = Solution()

    # Test Case 1
    strs = ["eat", "tea", "tan", "ate", "nat", "bat"]
    print(solution.groupAnagrams(strs))
    # Expected Output:
    # [["eat", "tea", "ate"], ["tan", "nat"], ["bat"]]

    # Test Case 2
    strs = [""]
    print(solution.groupAnagrams(strs))
    # Expected Output: [[""]]

    # Test Case 3
    strs = ["a"]
    print(solution.groupAnagrams(strs))
    # Expected Output: [["a"]]

    # Test Case 4
    strs = ["abc", "bca", "cab", "dog", "god"]
    print(solution.groupAnagrams(strs))
    # Expected Output:
    # [["abc", "bca", "cab"], ["dog", "god"]]
