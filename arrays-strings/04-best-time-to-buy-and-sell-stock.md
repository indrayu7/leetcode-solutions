## Problem: Best Time to Buy and Sell Stock (Easy)
**Link:** https://leetcode.com/problems/best-time-to-buy-and-sell-stock/

### Approach
Track the lowest stock price seen so far (`min_price`) while scanning the array left to right. At each day, compute the profit if selling at the current price and update `best_profit` whenever a higher profit is found.

### Complexity
- Time: O(n)
- Space: O(1)

### Notes
If prices only decrease, `best_profit` stays `0`, matching the requirement to return `0` when no profitable transaction exists.
