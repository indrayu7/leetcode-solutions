## Problem: Reverse String (Easy)
**Link:** https://leetcode.com/problems/reverse-string/

### Approach
Use two pointers starting at the beginning (`left`) and end (`right`) of the character array. Swap the characters at both pointers and move them inward until they meet, modifying the list in-place.

### Complexity
- Time: O(n)
- Space: O(1)

### Notes
In-place swapping satisfies the constant extra memory constraint without slicing or creating a new array.
