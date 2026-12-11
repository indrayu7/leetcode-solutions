## Problem: Move Zeroes (Easy)
**Link:** https://leetcode.com/problems/move-zeroes/

### Approach
Use a slow pointer `insert_pos` to track where the next non-zero element should go. Scan the array with `i`; whenever `nums[i]` is non-zero, swap `nums[insert_pos]` and `nums[i]` and advance `insert_pos`.

### Complexity
- Time: O(n)
- Space: O(1)

### Notes
Swapping in-place preserves the relative order of all non-zero elements without needing a second pass to fill trailing zeroes.
