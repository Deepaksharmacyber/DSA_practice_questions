# 20_maximum_sum_subarray_of_size_k.py

# Problem: Maximum Sum Subarray of Size K
#
# Pattern: Fixed Size Sliding Window
#
# Time Complexity: O(n)
# Space Complexity: O(1)
#
# Explanation:
# 1. Calculate the sum of the initial window of size k.
# 2. Store this sum in max_sum.
# 3. Iterate through the remaining array.
# 4. Add the new element entering the window.
# 5. Subtract the leftmost element leaving the window.
# 6. Update max_sum whenever a larger sum is found.
# 7. Return the maximum sum.

def max_sum_subarray(nums, k):

    # Calculate the sum of the initial window
    max_sum = sum(nums[:k])
    current_sum = max_sum

    # Slide the window through the array
    for right in range(k, len(nums)):

        # Add new element and remove leftmost element
        current_sum = current_sum + nums[right] - nums[right - k]

        # Update maximum sum
        if current_sum > max_sum:
            max_sum = current_sum

    return max_sum


# Example 1
nums = [2, 1, 5, 1, 3, 2]
k = 3

result = max_sum_subarray(nums, k)

print("Maximum sum:", result)

# Output: 9
# Explanation: Subarray [5, 1, 3] has maximum sum 9.


# Example 2
nums = [2, 3, 4, 1, 5]
k = 2

result = max_sum_subarray(nums, k)

print("Maximum sum:", result)

# Output: 7
# Explanation: Subarray [3, 4] has maximum sum 7.


# Example 3
nums = [-2, -1, -5, -1, -3]
k = 2

result = max_sum_subarray(nums, k)

print("Maximum sum:", result)

# Output: -3