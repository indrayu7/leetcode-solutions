from typing import List


class Solution:
    def reverseString(self, s: List[str]) -> None:
        left, right = 0, len(s) - 1
        while left < right:
            s[left], s[right] = s[right], s[left]
            left += 1
            right -= 1


if __name__ == "__main__":
    sol = Solution()

    # Test 1: Typical odd-length list
    s1 = ["h", "e", "l", "l", "o"]
    sol.reverseString(s1)
    assert s1 == ["o", "l", "l", "e", "h"]

    # Test 2: Edge cases (single character and empty list)
    s2 = ["a"]
    sol.reverseString(s2)
    assert s2 == ["a"]

    s3 = []
    sol.reverseString(s3)
    assert s3 == []

    print("02-reverse-string: All tests passed.")
