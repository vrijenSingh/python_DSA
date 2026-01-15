from typing import List
'''Substring Anangram'''
'''Given two string s and t.Return number of substring in s that is anagram of t '''
#s='caabab' 
#t='aba'
def findAnagrams(self, s: str, p: str) -> List[int]:
        if s is None or len(s) == 0 or p is None or len(p) == 0 or len(p) > len(s):
            return []
        expect_freq = []
        wind_freq = []

        left = right = 0
        for i in range(len(p)):
            expect_freq[p[i] - 'a'] += 1
        
        index = []

        while right - left != len(p):
            wind_freq[s[right] - 'a'] += 1
            right += 1
        
        if is_frequency_match(expect_freq, wind_freq):
            index.push(1)
        
        while right < len(s):
            wind_freq[s[left] - 'a'] -= 1
            left += 1
            wind_freq[s[right] - 'a'] += 1
            right += 1

            if is_frequency_match(expect_freq, wind_freq): 
                index.push(1)
            
        
        return index




    

def is_frequency_match(expect_freq:List[int], wind_freq:List[int])->bool:
    for i in range(26):
        if expect_freq[i] != wind_freq[i]:
            return False
    
    return True
          


