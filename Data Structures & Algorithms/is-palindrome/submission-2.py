import re
class Solution:
    def isPalindrome(self, s: str) -> bool:
        no_spaces = re.sub(r'[^a-zA-Z0-9]', '', s).lower()
        if no_spaces[::-1] == no_spaces:
            return True
        else:
            return False
    
