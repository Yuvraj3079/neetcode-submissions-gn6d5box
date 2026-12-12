class Solution:
    def characterReplacement(self, s: str, k: int) -> int:
        
        l, r = 0, 0

        maxFreq, res = 0, 0
        maxFreqList = Counter()
        for r in range(len(s)):
            maxFreqList[s[r]] += 1

            maxFreq = max(maxFreq, maxFreqList[s[r]])

            window = r - l + 1
            if window - maxFreq <= k:
                res = max(window, res)
            else:
                maxFreqList[s[l]] -= 1
                l += 1
        return res
