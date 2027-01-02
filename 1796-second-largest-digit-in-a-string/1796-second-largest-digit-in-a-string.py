class Solution:
    def secondHighest(self, s: str) -> int:
        nums = []
        for i in s:
            if i in "0123456789" and int(i) not in nums:
                nums.append(int(i))

        print(nums)
        if len(nums) < 2:
            return -1
        nums.sort()
        return nums[len(nums)-2]
