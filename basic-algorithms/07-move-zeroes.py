from typing import List


class Solution:
    def moveZeroes(self, nums: List[int]) -> None:
        insert_pos = 0
        for i in range(len(nums)):
            if nums[i] != 0:
                nums[insert_pos], nums[i] = nums[i], nums[insert_pos]
                insert_pos += 1


if __name__ == "__main__":
    sol = Solution()

    # Test 1: Typical case
    n1 = [0, 1, 0, 3, 12]
    sol.moveZeroes(n1)
    assert n1 == [1, 3, 12, 0, 0]

    # Test 2: Edge cases (all zeroes, no zeroes, single element)
    n2 = [0, 0, 0]
    sol.moveZeroes(n2)
    assert n2 == [0, 0, 0]

    n3 = [1, 2, 3]
    sol.moveZeroes(n3)
    assert n3 == [1, 2, 3]

    print("07-move-zeroes: All tests passed.")
