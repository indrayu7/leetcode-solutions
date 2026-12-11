from typing import List


class Solution:
    def longestCommonPrefix(self, strs: List[str]) -> str:
        if not strs:
            return ""

        prefix = strs[0]
        for word in strs[1:]:
            while not word.startswith(prefix):
                prefix = prefix[:-1]
                if not prefix:
                    return ""
        return prefix


if __name__ == "__main__":
    sol = Solution()

    # Test 1: Typical case
    assert sol.longestCommonPrefix(["flower", "flow", "flight"]) == "fl"

    # Test 2: Edge cases (no common prefix, empty string, single word)
    assert sol.longestCommonPrefix(["dog", "racecar", "car"]) == ""
    assert sol.longestCommonPrefix(["", "abc"]) == ""
    assert sol.longestCommonPrefix(["solo"]) == "solo"

    print("05-longest-common-prefix: All tests passed.")
