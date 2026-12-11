## Problem: Longest Common Prefix (Easy)
**Link:** https://leetcode.com/problems/longest-common-prefix/

### Approach
Initialize `prefix` to the first string and iterate through the remaining strings. Whenever a string does not start with `prefix`, trim the last character from `prefix` until it matches or becomes empty.

### Complexity
- Time: O(S), where S is the sum of all characters across all strings
- Space: O(1)

### Notes
Returning `""` early as soon as `prefix` becomes empty avoids scanning any remaining strings when there is no common prefix.
