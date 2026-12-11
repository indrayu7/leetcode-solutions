## Problem: Binary Search (Easy)
**Link:** https://leetcode.com/problems/binary-search/

### Approach
Maintain `left` and `right` bounds covering the search interval. On each iteration, compare the middle element `nums[mid]` with `target` and discard the half that cannot contain `target` until found or `left > right`.

### Complexity
- Time: O(log n)
- Space: O(1)

### Notes
Computing `left + (right - left) // 2` avoids integer overflow in fixed-width languages and works cleanly for single-element and empty arrays.
