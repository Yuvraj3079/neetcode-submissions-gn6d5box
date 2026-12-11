class Solution:
    def characterReplacement(self, s: str, k: int) -> int:
        l, r = 0, 0

        maxFreq, result = 0, 0
        maxFreqList = Counter()

        for r in range(len(s)):
            #print(maxFreqList)
            maxFreqList[s[r]] +=  1

            maxFreq = max(maxFreq, maxFreqList[s[r]])

            window =  (r - l + 1) 
            if window - maxFreq <= k:
                result = max(result, window)
            else:
                maxFreqList[s[l]] -= 1
                l += 1
        return result