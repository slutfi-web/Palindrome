def isPalindrome(x):
        strx=str(x)
        y=strx[::-1]
        if strx==y:
            return True
        return False