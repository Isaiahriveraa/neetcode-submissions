class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        
        """
        Given:
        Two str's return true if they are anagrams of each other.
        - if they are return true
        i - else return False
        
        anagram: if they contain the same char's and same freq

        s:  
        t:
        """
        # Can use an array of 0's that contains 25 indexs 0 = a z = 25ith index
        # Space is technically Constant since no matter the size of s and t the amt of space is the same
        if len(s) != len(t):
            return False

        s_count = [0] * 26 
        t_count = [0] * 26

        for c in s:
            s_count[ord(c) - ord('a')] += 1
        
        for c in t:
            t_count[ord(c) - ord('a')] += 1
            
        for i in range(26):
            if s_count[i] != t_count[i]:
                return False
        return True