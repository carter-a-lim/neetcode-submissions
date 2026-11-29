class Solution:
    def lemonadeChange(self, bills: List[int]) -> bool:
        counts = [0,0] #5,10

        for b in bills:
            print(counts)
            if b == 5:
                counts[0] += 1
            if b == 10:
                if counts[0] == 0:
                    return False
                counts[0]-=1
                counts[1]+=1
            if b == 20:
                if counts[1] > 0 and counts[0] > 0:
                    counts[0]-=1
                    counts[1]-=1
                elif counts[0] >= 3:
                    counts[0] -= 3
                else:
                    return False

        return True