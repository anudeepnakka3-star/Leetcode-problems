from collections import Counter
class Solution:
    def isNStraightHand(self, hand: list[int], groupSize: int) -> bool:
        
        if len(hand)% groupSize!=0:
            return False
        else:
            count = Counter(hand)
            for card in sorted(count):
                freq=count[card]
                if freq>0:
                    for num in range(card,card+groupSize):
                        if count[num]<freq:
                            return False
                        count[num]-=freq
        return True
