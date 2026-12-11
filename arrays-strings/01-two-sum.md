## Problem: Two Sum (Easy)
**Link:** https://leetcode.com/problems/two-sum/

### Approach
Use a hash map to store each number's value and its index as we iterate through the array. For every element, check whether `target - num` already exists in the map; if it does, return both indices immediately. This avoids a nested loop and finds the pair in a single pass.

### Complexity
- Time: O(n)
- Space: O(n)

### Notes
Storing the index only after checking for the complement ensures the same element is never used twice (important for cases like `[3, 3]` with `target = 6`).
