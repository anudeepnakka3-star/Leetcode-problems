class Solution:
    def secondHighest(self, s: str) -> int:
        numbers="0123456789"
        largest=-1
        second=-1
        for ch in s:
            if ch in numbers:
                num=int(ch)
                if num>largest:
                    second=largest
                    largest=num
                elif largest>num>second:
                    second=num
        return second