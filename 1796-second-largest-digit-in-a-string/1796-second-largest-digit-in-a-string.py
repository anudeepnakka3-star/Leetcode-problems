class Solution:
    def secondHighest(self, s: str) -> int:
        numbers="0123456789"
        nums=set()
        for ch in s:
            if ch in numbers:
                nums.add(int(ch))
        if len(nums)<2:
            return -1
        sorted_nums=sorted(list(nums),reverse=True)
        return sorted_nums[1]