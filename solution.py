from typing import List
class Solution:
    def findAnagrams(self, s: str, p: str) -> List[int]:
        if s is None or len(s) == 0 or p is None or len(p) == 0 or len(p) > len(s):
            return []
        expect_freq = [0]*26
        wind_freq = [0]*26

        left = right = 0
        for i in range(len(p)):
            expect_freq[(ord(p[i]) - ord('a'))] += 1
        
        index = []

        while right - left != len(p):
            wind_freq[ord(s[right]) - ord('a')] += 1
            right += 1
        
        if self.is_frequency_match(expect_freq, wind_freq):
            index.append(left)
        
        while right < len(s):
            wind_freq[ord(s[left]) - ord('a')] -= 1
            left += 1
            wind_freq[ord(s[right]) - ord('a')] += 1
            right += 1

            if self.is_frequency_match(expect_freq, wind_freq): 
                index.append(left)
            
        
        return index

    def is_frequency_match(self, expect_freq:List[int], wind_freq:List[int])->bool:
        for i in range(26):
            if expect_freq[i] != wind_freq[i]:
                return False
        
        return True

sol = Solution()
print(sol.findAnagrams("cbaebabacd", "abc"))