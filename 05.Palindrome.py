
def ispalindromr(str,L,R):
        while L<R:
                if str[L]!=str[R]:
                        return False
                L += 1
                R -= 1
        return True

str = "abcddcba"

print(ispalindromr(str,0,len(str)-1))
