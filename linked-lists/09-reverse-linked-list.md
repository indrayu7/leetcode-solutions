## Problem: Reverse Linked List (Easy)
**Link:** https://leetcode.com/problems/reverse-linked-list/

### Approach
Iterate through the list with three pointers (`prev`, `curr`, `nxt`). At each step, save `curr.next`, point `curr.next` backward to `prev`, and advance `prev` and `curr` by one node until `curr` is `None`.

### Complexity
- Time: O(n)
- Space: O(1)

### Notes
The iterative three-pointer approach uses constant extra space, avoiding recursion stack overhead on long lists.
