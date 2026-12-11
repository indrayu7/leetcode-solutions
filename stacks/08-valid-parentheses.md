## Problem: Valid Parentheses (Easy)
**Link:** https://leetcode.com/problems/valid-parentheses/

### Approach
Push opening brackets onto a stack. When a closing bracket appears, verify the stack is non-empty and its top element is the matching opening bracket, then pop it; at the end, the string is valid only if the stack is empty.

### Complexity
- Time: O(n)
- Space: O(n)

### Notes
Using a dictionary mapping closing brackets to opening brackets keeps the loop concise and handles unmatched closing brackets like `"]"` safely.
