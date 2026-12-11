class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        if len(s) != len(t):
            return False

        counts = {}
        for ch in s:
            counts[ch] = counts.get(ch, 0) + 1
        for ch in t:
            if ch not in counts or counts[ch] == 0:
                return False
            counts[ch] -= 1
        return True


if __name__ == "__main__":
    sol = Solution()

    # Test 1: Typical anagram and non-anagram
    assert sol.isAnagram("anagram", "nagaram") is True
    assert sol.isAnagram("rat", "car") is False

    # Test 2: Edge cases (different lengths and empty strings)
    assert sol.isAnagram("a", "ab") is False
    assert sol.isAnagram("", "") is True

    print("03-valid-anagram: All tests passed.")
