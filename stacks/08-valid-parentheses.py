class Solution:
    def isValid(self, s: str) -> bool:
        pairs = {")": "(", "]": "[", "}": "{"}
        stack = []
        for ch in s:
            if ch in pairs:
                if not stack or stack[-1] != pairs[ch]:
                    return False
                stack.pop()
            else:
                stack.append(ch)
        return len(stack) == 0


if __name__ == "__main__":
    sol = Solution()

    # Test 1: Typical valid and invalid cases
    assert sol.isValid("()[]{}") is True
    assert sol.isValid("(]") is False
    assert sol.isValid("([{}])") is True

    # Test 2: Edge cases (single closing bracket and empty string)
    assert sol.isValid("]") is False
    assert sol.isValid("(") is False
    assert sol.isValid("") is True

    print("08-valid-parentheses: All tests passed.")
