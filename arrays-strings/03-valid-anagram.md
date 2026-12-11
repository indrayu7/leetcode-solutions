## Problem: Valid Anagram (Easy)
**Link:** https://leetcode.com/problems/valid-anagram/

### Approach
First check if `s` and `t` have the same length; if not, they cannot be anagrams. Count character frequencies in `s` using a dictionary, then decrement counts while scanning `t`, returning `False` if any character is missing or exhausted.

### Complexity
- Time: O(n)
- Space: O(1) (at most 26 lowercase English letters)

### Notes
Checking length up front avoids unnecessary work and makes the frequency decrement pass sufficient without a second full pass over the dictionary.
