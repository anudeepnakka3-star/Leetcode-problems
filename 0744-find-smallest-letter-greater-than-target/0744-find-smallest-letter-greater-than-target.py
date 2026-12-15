class Solution:
    def nextGreatestLetter(self, letters: list[str], target: str) -> str:
        n=len(letters)
        l=0
        r=n
        ans=letters[0]
        while l<r:
            mid=(l+r)//2
            if letters[mid]>target:
                ans=letters[mid]
                r=mid
            else:
                l=mid+1
        return ans