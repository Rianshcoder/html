def isPalindrome(str):
    leftpos =0
    rightpos =len(str) -1
    while rightpos >= leftpos:
        if not str[leftpos] ==str[rightpos]:
            return False
        leftpos +=1
        rightpos -=1
    return True
print(isPalindrome("mom"))