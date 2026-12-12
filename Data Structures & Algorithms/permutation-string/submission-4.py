class Solution:
    def checkInclusion(self, s1: str, s2: str) -> bool:
        if len(s1) > len(s2):
            return False
        if len(s1) == len(s2):
            return Counter(s1) == Counter(s2)
        window = len(s1)
        l = 0
        countS1 = Counter(s1)
        for r in range(window-1, len(s2)):
            countS2 = Counter(s2[l:r+1])
            l += 1
            #print(f'{countS1} | ({countS2})')
            if countS1 == countS2:
                return True
        return False